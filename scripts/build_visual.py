# -*- coding: utf-8 -*-
"""生成可视化报告（单标的 HTML，自包含）。

用法（仓库根目录执行）：
  python scripts/build_visual.py --date 2026-12-30 --session morning
  python scripts/build_visual.py --date 2026-12-28 --session both --tickers SPY,QQQ --out outputs/visual

数据源：analytics/daily/<date>/<TICKER>_<session>.json（与简报同源）。
Setup 机械检查：engine.radar_status（与简报共用同一分析函数）。
标的名单默认读取 config/brief_tickers.txt（只读，绝不写入）。
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from report.visual import render_overview, render_visual  # noqa: E402
from engine.radar_status import radar_statuses  # noqa: E402


def _utf8() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass


def _load_tickers(data_root: Path, override: Optional[str]) -> List[str]:
    """标的名单：--tickers 覆盖 > config/brief_tickers.txt > 默认 QQQ。只读。"""
    if override:
        return [t.strip().upper() for t in override.split(",") if t.strip()]
    cfg = Path(data_root) / "config" / "brief_tickers.txt"
    out: List[str] = []
    if cfg.exists():
        for line in cfg.read_text(encoding="utf-8").splitlines():
            line = line.split("#", 1)[0].strip()
            if line:
                out.append(line.upper())
    return out or ["QQQ"]


def _dt_key(created: Any) -> float:
    try:
        return datetime.fromisoformat(str(created)).timestamp()
    except Exception:  # noqa: BLE001
        return 0.0


def _is_trading_day(day: str):
    try:
        src_dir = ROOT / "src"
        if str(src_dir) not in sys.path:
            sys.path.insert(0, str(src_dir))
        from market_calendar import is_trading_day
        return bool(is_trading_day(day))
    except Exception:  # noqa: BLE001
        return True


def _load_history(
    data_root: Path,
    ticker: str,
    current: Dict[str, Any],
    limit: int = 6,
) -> List[Dict[str, Any]]:
    """取当前快照之前、同一标的最多 limit 场历史快照（按时间升序，不含当前）。"""
    base = Path(data_root) / "analytics" / "daily"
    cur_day = str(current.get("created_at") or "")[:10]
    cur_key = _dt_key(current.get("created_at"))
    found: List[Dict[str, Any]] = []
    if not base.exists():
        return []
    for day_dir in sorted(base.iterdir()):
        if not day_dir.is_dir():
            continue
        day = day_dir.name
        if day > cur_day or not _is_trading_day(day):
            continue
        for sess in ("morning", "evening"):
            p = day_dir / f"{ticker.upper()}_{sess}.json"
            if not p.exists():
                continue
            try:
                snap = json.loads(p.read_text(encoding="utf-8"))
            except Exception:  # noqa: BLE001
                continue
            if _dt_key(snap.get("created_at")) < cur_key:
                found.append(snap)
    found.sort(key=lambda s: _dt_key(s.get("created_at")))
    return found[-limit:] if limit > 0 else []


def _load_context_history(
    data_root: Path, as_of: str, limit: int = 60
) -> Dict[str, List[tuple]]:
    """读取 data/context_history 的日线缓存（只取 <= as_of），用于环境指标迷你走势。"""
    names = ("VIX", "VIX9D", "VIX3M", "VIX6M", "VVIX", "SKEW", "DXY", "TNX", "FVX", "IRX")
    base = Path(data_root) / "data" / "context_history"
    out: Dict[str, List[tuple]] = {}
    for n in names:
        p = base / f"{n}.csv"
        if not p.exists():
            continue
        rows: List[tuple] = []
        try:
            with p.open(encoding="utf-8-sig", newline="") as f:
                for row in csv.DictReader(f):
                    d = str(row.get("date") or "")[:10]
                    if not d or (as_of and d > as_of):
                        continue
                    try:
                        v = float(row.get("close"))
                    except (TypeError, ValueError):
                        continue
                    if v is not None:
                        rows.append((d, v))
        except Exception:  # noqa: BLE001
            continue
        if rows:
            out[n] = rows[-limit:] if limit > 0 else rows
    return out


def _load_chain_lineage(data_root: Path, ticker: str, day: str) -> Optional[Dict[str, Any]]:
    """读取链快照的 captured_at/session 列（旧文件无该列时返回 N/A 标记）。"""
    p = Path(data_root) / "data" / "chain_history" / ticker.upper() / f"{day}.csv.gz"
    if not p.exists():
        return None
    try:
        with gzip.open(p, "rt", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            fields = reader.fieldnames or []
            if "captured_at" not in fields and "session" not in fields:
                return {"chain_captured_at": None, "chain_session": None}
            last = None
            for row in reader:
                last = row
            if last:
                return {
                    "chain_captured_at": last.get("captured_at"),
                    "chain_session": last.get("session"),
                }
            return {"chain_captured_at": None, "chain_session": None}
    except Exception:  # noqa: BLE001
        return None


def _load_chain_stats(data_root: Path, ticker: str, day: str, session: str = "") -> Optional[Dict[str, Any]]:
    """从当日链快照读取每个行权价的成交量与最新权利金（按行权价聚合 + 按到期合约）。

    优先 sessions/{day}_{session}.csv.gz（若存在），否则 data/chain_history/{T}/{day}.csv.gz。
    """
    base = Path(data_root) / "data" / "chain_history" / str(ticker).upper()
    cands = []
    if session:
        cands.append(base / "sessions" / f"{day}_{session}.csv.gz")
    cands.append(base / f"{day}.csv.gz")
    path = next((p for p in cands if p.exists()), None)
    if path is None:
        return None
    contracts: Dict[str, Dict[str, Any]] = {}
    strikes: Dict[str, Dict[str, Any]] = {}
    gex_contracts: List[Dict[str, Any]] = []
    try:
        with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                try:
                    strike = float(row.get("strike"))
                except (TypeError, ValueError):
                    continue
                exp = str(row.get("expiration") or "")[:10]
                right = str(row.get("right") or "").lower()
                if right not in ("call", "put") or not exp:
                    continue
                try:
                    oi = float(row.get("openInterest") or 0)
                    vol = float(row.get("volume") or 0)
                    mid = float(row.get("mid") or 0)
                except (TypeError, ValueError):
                    continue
                if mid <= 0:
                    try:
                        bid = float(row.get("bid") or 0)
                        ask = float(row.get("ask") or 0)
                        mid = (bid + ask) / 2.0 if (bid or ask) else 0.0
                    except (TypeError, ValueError):
                        mid = 0.0
                try:
                    iv = float(row.get("iv") or 0)
                except (TypeError, ValueError):
                    iv = 0.0
                try:
                    gamma = float(row.get("gamma") or 0)
                except (TypeError, ValueError):
                    gamma = 0.0
                try:
                    dte_val = int(float(row.get("dte"))) if row.get("dte") not in (None, "") else None
                except (TypeError, ValueError):
                    dte_val = None
                # GEX 用原始行：与快照 p3 一致（不去重、不合并 OI；IV 无效的行跳过）
                gex_contracts.append({
                    "exp": exp, "strike": strike, "right": right,
                    "oi": oi, "iv": iv, "dte": dte_val,
                })
                ckey = f"{exp}|{strike:.4f}|{right}"
                c = contracts.setdefault(ckey, {
                    "oi": 0.0, "vol": 0.0, "mid": 0.0, "exp": exp, "strike": strike,
                    "right": right, "iv": 0.0, "gamma": 0.0, "dte": None,
                })
                c["oi"] += oi
                c["vol"] += vol
                c["mid"] = mid
                if iv > 0:
                    c["iv"] = iv
                if gamma > 0:
                    c["gamma"] = gamma
                if dte_val is not None:
                    c["dte"] = dte_val
                skey = f"{strike:.4f}|{right}"
                s = strikes.setdefault(skey, {"oi": 0.0, "vol": 0.0, "wsum": 0.0, "exps": {}})
                s["oi"] += oi
                s["vol"] += vol
                s["wsum"] += oi * mid
                e = s["exps"].setdefault(exp, {"oi": 0.0, "vol": 0.0, "mid": mid})
                e["oi"] += oi
                e["vol"] += vol
                e["mid"] = mid
    except Exception:  # noqa: BLE001
        return None
    for s in strikes.values():
        s["wmid"] = (s["wsum"] / s["oi"]) if s["oi"] else None
        exp_list = sorted(s["exps"].items(), key=lambda kv: kv[0])
        s["exps_list"] = [(exp, v["oi"], v["vol"], v["mid"]) for exp, v in exp_list]
        nz = [(exp, v["oi"], v["vol"], v["mid"]) for exp, v in exp_list if v["oi"] > 0]
        s["near"] = nz[0] if nz else None
        s["top_exp"] = max(exp_list, key=lambda kv: kv[1]["oi"]) if exp_list else None
        del s["exps"]
        del s["wsum"]
    return {"path": str(path), "contracts": contracts, "strikes": strikes, "gex_contracts": gex_contracts}


def _prev_close_for(data_root: Path, ticker: str, day: str) -> Optional[float]:
    """前一交易日收盘价：data/closes/{TICKER}.csv 中日期 < 快照日的最后一行 close。"""
    p = Path(data_root) / "data" / "closes" / f"{str(ticker).upper()}.csv"
    if not p.exists():
        return None
    best_date, best_close = "", None
    try:
        with p.open(encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                d = str(row.get("date") or "")[:10]
                if not d or d >= day:
                    continue
                try:
                    c = float(row.get("close"))
                except (TypeError, ValueError):
                    continue
                if d >= best_date:
                    best_date, best_close = d, c
    except Exception:  # noqa: BLE001
        return None
    return best_close


def _latest_day(data_root: Path) -> Optional[str]:
    base = Path(data_root) / "analytics" / "daily"
    if not base.exists():
        return None
    days = sorted(d.name for d in base.iterdir() if d.is_dir())
    return days[-1] if days else None


def main() -> int:
    _utf8()
    ap = argparse.ArgumentParser(description="生成期权可视化报告（单标的 HTML）")
    ap.add_argument("--date", default=None, help="YYYY-MM-DD；默认取最新快照日期")
    ap.add_argument("--session", choices=["morning", "evening", "both"], default="both")
    ap.add_argument("--tickers", default=None, help="逗号分隔；默认读 config/brief_tickers.txt")
    ap.add_argument("--out", default=None, help="输出根目录（默认 outputs/visual）")
    ap.add_argument("--site-dir", default=None,
                    help="可选：站点输出目录（生成 index.html + tickers/*.html，用于 GitHub Pages）")
    ap.add_argument("--limit-history", type=int, default=6, help="时间对比最多取几场历史快照")
    ap.add_argument("--data-root", default=None, help="数据根目录（默认仓库根）")
    args = ap.parse_args()

    data_root = Path(args.data_root) if args.data_root else ROOT
    out_root = Path(args.out) if args.out else (ROOT / "outputs" / "visual")
    site_dir = Path(args.site_dir) if args.site_dir else None
    day = args.date or _latest_day(data_root)
    if not day:
        print("无任何快照日期")
        return 1

    tickers = _load_tickers(data_root, args.tickers)
    sessions = ["morning", "evening"] if args.session == "both" else [args.session]
    base = Path(data_root) / "analytics" / "daily" / day
    site_entries: Dict[str, Dict[str, Any]] = {}

    total = 0
    for session in sessions:
        loaded: List[tuple] = []
        skipped: List[str] = []
        for t in tickers:
            p = base / f"{t}_{session}.json"
            if not p.exists():
                skipped.append(t)
                continue
            try:
                snap = json.loads(p.read_text(encoding="utf-8"))
            except Exception as e:  # noqa: BLE001
                print(f"[跳过] {t} {session} 快照读取失败：{e}")
                skipped.append(t)
                continue
            snap_day = str(snap.get("created_at") or "")[:10]
            if snap_day != day:
                skipped.append(t)
                continue
            loaded.append((t, snap))
        if not loaded:
            if skipped:
                print(f"[{day} {session}] 无快照标的（跳过 {len(skipped)} 个）")
            continue

        radar = radar_statuses(data_root, loaded)
        ctx_hist = _load_context_history(data_root, day)
        out_dir = out_root / day / session
        out_dir.mkdir(parents=True, exist_ok=True)
        for t, snap in loaded:
            hist = _load_history(data_root, t, snap, limit=args.limit_history)
            trail = (hist + [snap]) if hist else [snap]
            lineage = _load_chain_lineage(data_root, t, day)
            prev_close = _prev_close_for(data_root, t, day)
            chain_stats = _load_chain_stats(data_root, t, day, session)
            try:
                doc = render_visual(
                    snap, ticker=t, history=trail, radar=radar.get(t.upper()),
                    context_history=ctx_hist, lineage=lineage, prev_close=prev_close,
                    chain_stats=chain_stats,
                )
            except Exception as e:  # noqa: BLE001
                print(f"[失败] {t} {session}：{e}")
                continue
            out_path = out_dir / f"{t}.html"
            out_path.write_text(doc, encoding="utf-8")
            if site_dir is not None:
                sp = site_dir / "tickers" / f"{t}.html"
                sp.parent.mkdir(parents=True, exist_ok=True)
                sp.write_text(doc, encoding="utf-8")
                site_entries[t.upper()] = {
                    "ticker": t.upper(), "snap": snap,
                    "radar": radar.get(t.upper()),
                    "chain_stats": chain_stats,
                    "href": f"tickers/{t.upper()}.html",
                }
            total += 1
            print(f"[生成] {out_path}（历史 {len(hist)} 场）")
        if skipped:
            print(f"[{day} {session}] 跳过无快照：{', '.join(skipped)}")
    if site_dir is not None and site_entries:
        site_dir.mkdir(parents=True, exist_ok=True)
        idx = render_overview(list(site_entries.values()), date_label=f"{day} · 最新可用快照")
        (site_dir / "index.html").write_text(idx, encoding="utf-8")
        (site_dir / ".nojekyll").write_text("", encoding="utf-8")
        print(f"[站点] {site_dir / 'index.html'}（{len(site_entries)} 个标的）")
    if total == 0:
        print("未生成任何报告")
        return 1
    print(f"完成：{total} 份 → {out_root / day}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
