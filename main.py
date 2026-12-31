#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OPTION-ALERT P0.1 事件引擎 CLI。

用法示例：
  python main.py store-snapshot snapshot.json
  python main.py detect                          # 处理最近一次快照
  python main.py detect --date 2026-08-21 --all  # 处理某天全部快照
  python main.py evaluate --prices p.csv --rv r.csv --calendar cal.txt --as-of 2026-08-28
  python main.py invalidate SOXX_20260821_A_001 --reason "规则Bug，作废"
  python main.py episodes --calendar cal.txt
  python main.py validate --prices p.csv --calendar cal.txt
  python main.py report --session morning
  python main.py audit

默认数据根目录为仓库根目录；生产环境用 --data-root 指向本地数据目录
（如 D:\\option-alert\\data），并设置 OPTION_ALERT_DATA_ROOT 环境变量。
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime
from pathlib import Path

from engine.edges import direction_components, mechanism_confidence, pricing_proxy, volatility_components
from engine.episode import EpisodeClusterer
from engine.gate import gate_pipeline, qualification
from engine.outcome import OutcomeEngine
from engine.schema import parse_horizon
from engine.eval_data import closes_for_ticker, rv_rows_from_closes, trading_calendar_from_closes
from engine.price_series import closes_from_analytics
from engine.regime_map import regime_map
from engine.setup_detector import SetupDetector
from engine.snapshot_builder import build_snapshot, load_analytics_rows
from engine.snapshot import SnapshotStore
from engine.thesis_logger import EventStore
from engine import yaml_mini
from report.evening import render_evening
from report.evening import ticker_evening
from report.morning import calendar_block, market_block, render_morning, ticker_morning
from src.reminders import evening_reminder_lines, morning_reminder_lines
from src.storage import load_rv_iv_aligned
from validation.base_rate import conditional_setup_rate, freeze_partition, unconditional_base_rate
from validation.setup_eval import daily_hit_rows, group_breakdown, matched_base_rate, summarize_outcomes, weekly_cluster_ci, setup_validation_card
from validation.oos_replay import setup_a_replay_oos, setup_a_repriced_oos
from validation.confidence import format_rate
from validation.data_sufficiency import label_for_episodes
from validation.lift import lift_pp

DISCORD_USER_AGENT = "Mozilla/5.0 (option-alert-report/3.0)"


def _ensure_utf8() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass


def _load_csv(path: str, numeric: tuple = ()) -> list:
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for raw in csv.DictReader(f):
            row = {k.strip(): v.strip() for k, v in raw.items()}
            for col in numeric:
                if col in row and row[col] != "":
                    row[col] = float(row[col])
                elif col in row:
                    row[col] = None
            rows.append(row)
    return rows


def _load_calendar(path: str) -> list:
    days = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            days.append(line[:10])
    return sorted(days)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="OPTION-ALERT P0.1 事件引擎")
    p.add_argument("--data-root", default=None, help="数据根目录（默认 env 或仓库根）")
    p.add_argument("--config-root", default="config", help="配置目录")
    sub = p.add_subparsers(dest="command", required=True)

    sp = sub.add_parser("store-snapshot", help="校验并存储快照")
    sp.add_argument("file")

    sp = sub.add_parser("build-snapshot", help="由 analytics 历史行回溯生成快照（回填模式）")
    sp.add_argument("--ticker", required=True)
    sp.add_argument("--session", choices=["morning", "evening", "早报", "晚报"], default="morning")
    sp.add_argument("--date", help="YYYY-MM-DD；缺省用该时段最近一行")
    sp.add_argument("--created-at", help="ISO 时间戳；缺省由日期+时段合成")
    sp.add_argument("--source", default="analytics-backfill")
    sp.add_argument("--analytics-dir", help="旧 analytics CSV 目录；缺省自动探测")

    sp = sub.add_parser("detect", help="机械检测并记录事件")
    sp.add_argument("--date", help="YYYY-MM-DD；缺省用最近快照")
    sp.add_argument("--all", action="store_true", help="处理该日全部标的")

    sp = sub.add_parser("evaluate", help="回填 Outcome（确定性引擎）")
    sp.add_argument("--prices")
    sp.add_argument("--rv")
    sp.add_argument("--path")
    sp.add_argument("--calendar")
    sp.add_argument("--as-of", help="ISO 时间戳；缺省用今天")
    sp.add_argument("--event-id")
    sp.add_argument("--ticker", help="只评价该标的；缺省按事件自动分组")
    sp.add_argument("--reevaluate", action="store_true",
                    help="重评已闭合事件：用 data/closes 真实收盘+交易日历重新评价，只在新结果不同/原为 EXPIRED 时追加修订")

    sp = sub.add_parser("invalidate", help="作废事件（规则Bug/数据污染）")
    sp.add_argument("event_id")
    sp.add_argument("--reason", required=True)
    sp.add_argument("--as-of")

    sp = sub.add_parser("episodes", help="重算 Episode 聚类并写盘")
    sp.add_argument("--calendar")

    sp = sub.add_parser("validate", help="验证摘要（Base Rate/Lift/CI/数据状态/环境拆分）")
    sp.add_argument("--prices")
    sp.add_argument("--calendar")
    sp.add_argument("--replay", help="replay_episodes_v1.jsonl 路径：附带 Setup A 长历史回放（OOS）")
    sp.add_argument("--repriced-replay", help="replay_repriced_v1.jsonl 路径：实盘同口径重定价长历史（含 below_flip）")
    sp.add_argument("--out", help="把验证报告写成 Markdown 文件（可选）")

    sp = sub.add_parser("report", help="渲染晨报/晚报")
    sp.add_argument("--session", choices=["morning", "evening"], default="morning")
    sp.add_argument("--date", help="YYYY-MM-DD；缺省用最新快照")
    sp.add_argument("--ticker", help="缺省用最新快照")
    sp.add_argument("--out")

    sp = sub.add_parser("render-morning", help="按 P0.3 规格渲染晨报")
    sp.add_argument("--date")
    sp.add_argument("--ticker", required=True)
    sp.add_argument("--out")

    sp = sub.add_parser("render-evening", help="按 P0.3 规格渲染晚报")
    sp.add_argument("--date")
    sp.add_argument("--ticker", required=True)
    sp.add_argument("--out")

    sp = sub.add_parser("gate-summary", help="各 Setup 资格/决策摘要")

    sp = sub.add_parser("regime-map", help="全链重定价（模型隐含 GEX 过零点）")
    sp.add_argument("--contracts", required=True, help="合约 JSON 列表文件")
    sp.add_argument("--spot", type=float, required=True)
    sp.add_argument("--as-of", help="YYYY-MM-DD，用于 dte 计算")

    sp = sub.add_parser("replay", help="历史回放引擎（P3-1）：批量构造 episode→outcome 样本")
    sp.add_argument("--tickers", nargs="*", help="默认读 config/tickers.txt")
    sp.add_argument("--start", help="YYYY-MM-DD")
    sp.add_argument("--end", help="YYYY-MM-DD")
    sp.add_argument("--layers", nargs="*", choices=["iv", "gamma", "oi"], help="默认 iv+gamma；oi=OI 结构层（SPY/QQQ/IWM）")
    sp.add_argument("--out", help="输出 JSONL 路径（默认 thesis/replay_episodes_v1.jsonl）")
    sp.add_argument("--oi-history", action="store_true",
                    help="同时导出逐日 OI 结构序列 data/oi_history/{TICKER}.csv（SPY/QQQ/IWM）")

    sp = sub.add_parser("analog", help="P2 历史相似状态引擎：分层匹配 + OOS 验证（研究层，不进日报）")
    sp.add_argument("--tickers", nargs="*", help="默认 SPY QQQ（有 oi 层 episode 的标的）")
    sp.add_argument("--freeze", default="2023-06-01", help="OOS 冻结日期 YYYY-MM-DD")
    sp.add_argument("--horizons", nargs="*", type=int, default=[1, 3, 5])
    sp.add_argument("--out", help="输出 JSONL（默认 thesis/analog_validation.jsonl）")

    sp = sub.add_parser("send-report", help="渲染新格式报告并发送 Discord")
    sp.add_argument("--session", choices=["morning", "evening"], required=True)
    sp.add_argument("--ticker", required=True)
    sp.add_argument("--date")
    sp.add_argument("--webhook-url", default="")
    sp.add_argument("--dry-run", action="store_true", help="只打印不发送")
    sp.add_argument("--verify", action="store_true", help="只验证 webhook 有效性并打印目标频道")

    sp = sub.add_parser("send-report-all", help="合并所有 ticker 为一份报告发送（市场/日历只出现一次）")
    sp.add_argument("--session", choices=["morning", "evening"], required=True)
    sp.add_argument("--date")
    sp.add_argument("--webhook-url", default="")
    sp.add_argument("--dry-run", action="store_true")
    sp.add_argument("--verify", action="store_true")

    sp = sub.add_parser("audit", help="哈希链完整性 + 每日触发审计")
    return p


def _data_root(args) -> Path:
    import os

    return Path(args.data_root or os.environ.get("OPTION_ALERT_DATA_ROOT") or Path(__file__).resolve().parent)


def cmd_store_snapshot(args) -> int:
    snap = json.loads(Path(args.file).read_text(encoding="utf-8"))
    stored = SnapshotStore(_data_root(args)).store(snap)
    print(f"快照已存储: {stored['ticker']} {stored['session']} "
          f"{stored['created_at'][:10]} hash={stored['snapshot_hash'][:12]}...")
    return 0


def cmd_build_snapshot(args) -> int:
    data_root = _data_root(args)
    repo_root = Path(__file__).resolve().parent
    if args.analytics_dir:
        paths = [Path(args.analytics_dir) / f"{args.ticker.upper()}.csv"]
    else:
        # 兼容：新 analytics/ 与旧 data/analytics/ 与仓库默认位置
        paths = [
            data_root / "analytics" / f"{args.ticker.upper()}.csv",
            data_root / "data" / "analytics" / f"{args.ticker.upper()}.csv",
            repo_root / "data" / "analytics" / f"{args.ticker.upper()}.csv",
        ]
    rows = next((load_analytics_rows(str(p)) for p in paths if p.exists()), [])
    if not rows:
        print(f"没有可用 analytics 历史: {args.ticker.upper()}")
        return 1
    sess = {"早报": "morning", "晚报": "evening"}.get(args.session, args.session)
    if args.date:
        day_rows = [r for r in rows if r.get("date") == args.date and r.get("session") == sess]
    else:
        day_rows = [r for r in rows if r.get("session") == sess]
    if not day_rows:
        print(f"找不到 {args.ticker.upper()} {args.date or ''} {sess} 的记录")
        return 1
    row = day_rows[-1]
    date = row["date"]
    created_at = args.created_at or (
        f"{date}T10:00:00-04:00" if sess == "morning" else f"{date}T20:00:00-04:00"
    )
    thresholds = yaml_mini.load(Path(args.config_root) / "thresholds.yaml")
    snap = build_snapshot(
        args.ticker.upper(), sess, row, row.get("price"), created_at,
        analytics_rows=rows, thresholds=thresholds, source=args.source,
    )
    stored = SnapshotStore(_data_root(args)).store(snap)
    missing = sum(1 for v in stored["data_sufficiency"].values() if v in ("INSUFFICIENT_DATA", "N/A"))
    print(
        f"快照已存储: {stored['ticker']} {stored['session']} {stored['created_at']} "
        f"hash={stored['snapshot_hash'][:12]}... 待积累/缺失字段={missing}"
    )
    return 0


def cmd_detect(args) -> int:
    store = EventStore(_data_root(args))
    snaps = SnapshotStore(_data_root(args))
    if args.date:
        snap_list = snaps.load_day(args.date)
    elif args.all:
        snap_list = []
        for day in snaps.list_days():
            snap_list.extend(snaps.load_day(day))
    else:
        latest = snaps.load_latest()
        snap_list = [latest] if latest else []
    if not snap_list:
        print("没有可用快照")
        return 1

    detector = SetupDetector(args.config_root)
    existing = store.read_model(verify=False)["events"]
    seen = {(e["snapshot_hash"], e["setup_id"]) for e in existing}
    new_events = 0
    for snap in snap_list:
        events, audits = detector.detect(snap)
        for a in audits:
            store.audit(a)
        for ev in events:
            key = (ev["snapshot_hash"], ev["setup_id"])
            if key in seen:
                print(f"跳过（已存在）: {ev['ticker']} {ev['setup_id']} @ {ev['created_at'][:16]}")
                continue
            stored = store.append_event(ev)
            seen.add(key)
            new_events += 1
            print(f"事件已记录: {stored['event_id']} (setup={stored['setup_id']}, "
                  f"hash={stored['event_hash'][:12]}...)")
    print(f"新增事件 {new_events} 条，审计 {len(snap_list)} 份快照")
    return 0


def _analytics_rows(data_root: Path, ticker: str) -> list:
    for p in (
        data_root / "analytics" / f"{ticker}.csv",
        data_root / "data" / "analytics" / f"{ticker}.csv",
    ):
        if p.exists():
            return load_analytics_rows(str(p))
    return []


def _same_outcome(old: dict, new: dict) -> bool:
    """判断新旧 revision 结果是否实质相同（result / evaluation_status / metric_value）。"""
    if old.get("result") != new.get("result"):
        return False
    if old.get("evaluation_status") != new.get("evaluation_status"):
        return False
    a, b = old.get("metric_value"), new.get("metric_value")
    if a is None or b is None:
        return a is None and b is None
    try:
        return abs(float(a) - float(b)) <= 1e-9 * max(1.0, abs(float(b)))
    except (TypeError, ValueError):
        return False


def cmd_evaluate(args) -> int:
    data_root = _data_root(args)
    store = EventStore(data_root)
    model = store.read_model()
    if model["errors"]:
        print("警告：事件库存在完整性错误，先运行 audit：")
        for e in model["errors"]:
            print("  -", e)
        return 1
    events = model["events"]
    if args.event_id:
        events = [e for e in events if e["event_id"] == args.event_id]
    if args.ticker:
        events = [e for e in events if e["ticker"] == args.ticker]
    if args.reevaluate:
        target_events = events
    else:
        # OPEN 事件 + 因数据不足（INSUFFICIENT_DATA）EXPIRED 的可重试事件
        target_events = [
            e for e in events
            if e.get("lifecycle") != "CLOSED"
            or (
                (e.get("latest_revision") or {}).get("result") == "EXPIRED"
                and (e.get("latest_revision") or {}).get("evaluation_status") == "INSUFFICIENT_DATA"
            )
        ]
    if not target_events:
        print("没有待评价的 OPEN 事件")
        return 0
    rv_all = _load_csv(args.rv, ("rv5d", "rv20d")) if args.rv else None
    path_all = _load_csv(args.path, ("close",)) if args.path else None
    cal = _load_calendar(args.calendar) if args.calendar else trading_calendar_from_closes(data_root)
    tickers = sorted({e["ticker"] for e in target_events})
    prices_by_ticker = {}
    rv_by_ticker = {}
    path_by_ticker = {}
    if args.prices:
        prices_all = _load_csv(args.prices, ("close",))
        for t in tickers:
            prices_by_ticker[t] = prices_all
    # 价格/路径：优先 data/closes 的真实日收盘（与交易日历同源）；缺失时退回 analytics 序列
    for t in tickers:
        if t in prices_by_ticker:
            continue
        closes = closes_for_ticker(data_root, t)
        if closes:
            prices_by_ticker[t] = closes
            if not args.path and not args.prices:
                path_by_ticker[t] = closes
        else:
            prices_by_ticker[t] = closes_from_analytics(_analytics_rows(data_root, t))
    if not args.rv:
        for t in tickers:
            closes = closes_for_ticker(data_root, t)
            if closes:
                rv_by_ticker[t] = rv_rows_from_closes(closes)
    engine = OutcomeEngine(store)
    # 统一走「预览 → 批量追加」：
    #   - 结果与最新 revision 相同 → 跳过（幂等）
    #   - 结果不同（含从 EXPIRED 变为可评价）→ 追加新 revision 并 supersedes 旧的一条
    rev_counts: Dict[str, int] = {}
    for r in model["revisions"]:
        rev_counts[r["event_id"]] = rev_counts.get(r["event_id"], 0) + 1
    to_write = []
    skipped = pending = 0
    for ev in target_events:
        prices = prices_by_ticker.get(ev["ticker"], [])
        if not prices:
            pending += 1
            continue
        rv_t = rv_all if args.rv else rv_by_ticker.get(ev["ticker"])
        if args.path:
            path_t = path_all
        elif args.prices:
            path_t = None
        else:
            path_t = path_by_ticker.get(ev["ticker"])
        prev = ev.get("latest_revision")
        rev = engine.evaluate(
            ev, prices, rv=rv_t, path=path_t, trading_days=cal, now=args.as_of, write=False,
        )
        if rev is None:
            pending += 1
            continue
        if prev is not None and _same_outcome(prev, rev):
            skipped += 1
            continue
        rev["revision_id"] = f"REV_{ev['event_id']}_{rev_counts.get(ev['event_id'], 0) + 1}"
        rev_counts[ev["event_id"]] = rev_counts.get(ev["event_id"], 0) + 1
        if prev is not None:
            rev["supersedes_revision_id"] = prev.get("revision_id")
        to_write.append(rev)
    stored = store.append_revisions(to_write)
    ev_setup = {e["event_id"]: e["setup_id"] for e in model["events"]}
    if args.reevaluate:
        by_setup: Dict[str, Dict[str, int]] = {}
        for r in stored:
            sid = ev_setup.get(r["event_id"], "?")
            d = by_setup.setdefault(sid, {})
            d[r["result"]] = d.get(r["result"], 0) + 1
        print(f"重评完成：写入 revision {len(stored)} 条，结果不变跳过 {skipped} 条，保持 PENDING {pending} 条")
        for sid in sorted(by_setup):
            print(f"  Setup {sid}: {by_setup[sid]}")
    else:
        for r in stored:
            print(f"{r['event_id']}: -> {r['result']} "
                  f"(metric_value={r.get('metric_value')}, reason={r.get('reason')})")
        print(f"写入 revision {len(stored)} 条（跳过不变 {skipped} 条，PENDING {pending} 条）")
    return 0


def cmd_invalidate(args) -> int:
    store = EventStore(_data_root(args))
    model = store.read_model()
    match = [e for e in model["events"] if e["event_id"] == args.event_id]
    if not match:
        print(f"事件不存在: {args.event_id}")
        return 1
    rev = OutcomeEngine(store).invalidate(match[0], args.reason, as_of=args.as_of)
    if rev is None:
        print("已存在同锚点 revision，跳过")
    else:
        print(f"已作废: {args.event_id} -> {rev['revision_id']}")
    return 0


def cmd_episodes(args) -> int:
    data_root = _data_root(args)
    store = EventStore(data_root)
    model = store.read_model()
    cal = _load_calendar(args.calendar) if args.calendar else (trading_calendar_from_closes(data_root) or None)
    eps = EpisodeClusterer(store).cluster(model["events"], trading_days=cal)
    store.write_episodes(eps)
    print(f"Episode 聚类完成: {len(eps)} 条（rule=episode_v1）")
    for ep in eps:
        print(f"  {ep['episode_id']}: {ep['setup_id']}/{ep['ticker']} "
              f"events={ep['n_events']} outcome={ep['representative_outcome']}")
    return 0


def _fmt_ci_span(s: dict) -> str:
    if s.get("rate") is None or not s.get("n"):
        return "N/A (n=0)"
    ci = s.get("ci") or (None, None)
    if ci[0] is None:
        return f"{s['rate']*100:.1f}% (n={s['n']})"
    return f"{s['rate']*100:.1f}% (n={s['n']}, 95% CI: {ci[0]*100:.1f}%-{ci[1]*100:.1f}%)"


def _fmt_pp(rate, base) -> str:
    if rate is None or base is None:
        return "N/A"
    return f"{(rate - base) * 100:+.1f}pp"


def _fmt_pct(rate) -> str:
    if rate is None:
        return "N/A"
    return f"{rate * 100:.1f}%"


def _vix_bucket(ev: dict) -> str:
    v = (ev.get("context") or {}).get("vix")
    try:
        v = float(v)
    except (TypeError, ValueError):
        return "UNKNOWN"
    if v < 15:
        return "<15"
    if v < 20:
        return "15-20"
    if v < 25:
        return "20-25"
    return ">=25"


def _session_of(ev: dict) -> str:
    h = str(ev.get("created_at") or "")[11:13]
    try:
        return "morning" if int(h) < 14 else "evening"
    except ValueError:
        return "UNKNOWN"


_REGIME_KEYS = [
    ("iv_level", lambda r: (r["event"].get("regime") or {}).get("iv_level")),
    ("price_location", lambda r: (r["event"].get("location") or {}).get("price_location")),
    ("vix_bucket", lambda r: _vix_bucket(r["event"])),
    ("vix_term_structure", lambda r: (r["event"].get("context") or {}).get("vix_term_structure")),
    ("sector_relative", lambda r: (r["event"].get("context") or {}).get("sector_relative")),
    ("session", lambda r: _session_of(r["event"])),
    ("regime_trend", lambda r: (r["event"].get("regime") or {}).get("trend")),
    ("regime_gamma", lambda r: (r["event"].get("regime") or {}).get("gamma")),
    ("month", lambda r: str(r.get("anchor") or "")[:7]),
]


def _load_event_context_features(data_root: Path) -> dict:
    """读取历史事件上下文特征（派生文件）；缺失字段不猜数。"""
    p = data_root / "thesis" / "event_context_features.jsonl"
    out: dict = {}
    if not p.exists():
        return out
    try:
        with p.open(encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                except Exception:  # noqa: BLE001
                    continue
                eid = r.get("event_id")
                if eid:
                    out[eid] = r
    except Exception:  # noqa: BLE001
        return out
    return out


def cmd_validate(args) -> int:
    data_root = _data_root(args)
    store = EventStore(data_root)
    model = store.read_model()
    thresholds = yaml_mini.load(Path(args.config_root) / "thresholds.yaml")
    setups_cfg = yaml_mini.load(Path(args.config_root) / "setups.yaml")
    setups = setups_cfg["setups"]
    freeze_date = setups_cfg.get("rule_freeze_date", "2026-08-22")
    cal = _load_calendar(args.calendar) if args.calendar else (trading_calendar_from_closes(data_root) or None)
    eps = EpisodeClusterer(store).cluster(model["events"], trading_days=cal)
    events_by_id = {e["event_id"]: e for e in model["events"]}
    ctx_feat = _load_event_context_features(Path(data_root))

    def _with_event_context(ev: dict) -> dict:
        extra = ctx_feat.get(ev.get("event_id"))
        if not extra:
            return ev
        extra_ctx = {
            k: v for k, v in extra.items()
            if k not in ("event_id", "ticker", "setup_id", "created_at", "as_of")
        }
        return {**ev, "context": {**(ev.get("context") or {}), **extra_ctx}}
    tickers = sorted({e["ticker"] for e in model["events"]})
    closes = {}
    rv = {}
    for t in tickers:
        c = closes_for_ticker(data_root, t)
        if c:
            closes[t] = c
            rv[t] = rv_rows_from_closes(c)
    as_of = max((r["date"] for c in closes.values() for r in c), default="N/A")
    md_lines = [
        "# OPTION-ALERT Setup 验证摘要",
        "",
        f"- 生成时间：{datetime.now().astimezone().isoformat(timespec='seconds')}",
        f"- 价格口径：data/closes 真实日收盘 + 交易日历；价格数据截至 {as_of}",
        "- 基率说明：匹配基率 = 同标的、同当期窗口逐日基率按事件/Episode 标的组成加权；全历史基率仅作背景参照",
        "",
    ]
    report = {"as_of": as_of, "freeze_date": freeze_date, "setups": {}, "oos_a": None}

    def log(line: str = "") -> None:
        print(line)
        md_lines.append(line)

    hit_cache = {}
    for s in setups:
        sid = s["setup_id"]
        pt = s["primary_target"]
        metric = pt["metric"]
        direction = pt["direction"]
        threshold = float(pt["threshold"])
        horizon = int(str(pt["horizon"]).rstrip("DHdh"))
        s_eps = [e for e in eps if e["setup_id"] == sid]
        pre, post = freeze_partition(s_eps, freeze_date)
        ep_rows = []
        for ep in s_eps:
            ev = events_by_id.get(ep.get("representative_event_id"), {})
            if ev:
                ev = _with_event_context(ev)
            ep_rows.append({
                "outcome": ep.get("representative_outcome", "PENDING"),
                "ticker": ep["ticker"],
                "anchor": str(ep.get("start_ts") or "")[:10],
                "event": ev,
            })
        ev_rows = [
            {"outcome": e.get("outcome", "PENDING"), "ticker": e["ticker"],
             "anchor": e["created_at"][:10], "event": _with_event_context(e)}
            for e in model["events"] if e["setup_id"] == sid
        ]
        ep_summ = summarize_outcomes(ep_rows)
        ev_summ = summarize_outcomes(ev_rows)

        def _hits(t: str):
            # 缓存键必须包含 Setup 的指标/方向/阈值/期限；只按 ticker 会串用第一个 Setup 的基率
            key = (t, metric, direction, threshold, horizon)
            if key not in hit_cache:
                hit_cache[key] = daily_hit_rows(
                    closes[t], metric, direction, threshold, horizon, rv.get(t)
                )
            return hit_cache[key]

        hits_by_t = {t: _hits(t) for t in closes}
        eval_eps = [r for r in ep_rows if r["outcome"] in ("CONFIRMED", "REJECTED")]
        anchors = [(r["ticker"], r["anchor"]) for r in eval_eps]
        base = matched_base_rate(anchors, hits_by_t)
        base_month = matched_base_rate(anchors, hits_by_t, by_month=True)
        base_long = matched_base_rate(anchors, hits_by_t, full_history=True)
        cluster = weekly_cluster_ci(eval_eps)
        label = label_for_episodes(len(post), thresholds)
        log(f"## Setup {sid} — {s.get('name', '')}")
        log(f"- 规则冻结：{freeze_date}；Primary Target：{metric} {direction} {pt['threshold']} ({pt['horizon']})")
        log(f"- 独立 Episode 条件率：{_fmt_ci_span(ep_summ)}")
        if cluster.get("ci"):
            ci = cluster["ci"]
            log(f"- 按周聚类稳健 95% CI：{ci[0]*100:.1f}%-{ci[1]*100:.1f}%（聚类周数={cluster['clusters']}，修正同周/重叠窗口相关）")
        log(f"- 事件级条件率（非独立，仅参考）：{_fmt_ci_span(ev_summ)}")
        log(f"- 匹配基率（同标的、同期间加权）：{_fmt_ci_span({'rate': base['rate'], 'n': base['n_samples'], 'ci': None})}"
            f" ｜ 标的数={len(base['per_ticker'])} ｜ 锚点事件={base['n_events']}")
        log(f"- 匹配基率（同标的 × 同月加权）：{_fmt_ci_span({'rate': base_month['rate'], 'n': base_month['n_samples'], 'ci': None})}")
        log(f"- 全历史匹配基率（背景参照）：{_fmt_ci_span({'rate': base_long['rate'], 'n': base_long['n_samples'], 'ci': None})}")
        log(f"- Lift（Episode 条件率 − 匹配基率）：{_fmt_pp(ep_summ['rate'], base['rate'])}"
            f" ｜ Lift（− 标的×月基率）：{_fmt_pp(ep_summ['rate'], base_month['rate'])} ｜ 样本量等级：{label}（仅按 Episode 数，不代表验证通过）")
        excl = ep_summ["excluded"]
        print(f"  非样本（Episode）：{excl}")
        md_lines.append(f"- 非样本（Episode）：{excl}")
        breakdown_json = {}
        log("- 分层拆分（探索性假设生成；多组比较未做多重检验校正，不能作为验证结论）：")
        for key_name, key_fn in _REGIME_KEYS:
            groups = group_breakdown(ep_rows, key_fn)
            if not groups:
                continue
            log(f"- 环境拆分 / {key_name}（探索性）：")
            breakdown_json[key_name] = []
            for g in groups:
                g_rows = [
                    r for r in eval_eps
                    if (key_fn(r) or "UNKNOWN") == g["group"]
                ]
                g_anchors = [(r["ticker"], r["anchor"]) for r in g_rows]
                g_base = matched_base_rate(g_anchors, hits_by_t, by_month=True)
                g_cluster = weekly_cluster_ci(g_rows)
                g_cluster_ci = g_cluster.get("ci")
                g_lift = _fmt_pp(g["rate"], g_base["rate"])
                cluster_txt = (
                    f" ｜ 周聚类CI {g_cluster_ci[0]*100:.1f}%-{g_cluster_ci[1]*100:.1f}%"
                    if g_cluster_ci else ""
                )
                log(f"  - {g['group']}: {_fmt_ci_span(g)}{cluster_txt} ｜ 匹配基率(标的×月) {_fmt_ci_span({'rate': g_base['rate'], 'n': g_base['n_samples'], 'ci': None})}"
                    f" ｜ Lift {g_lift}")
                breakdown_json[key_name].append({
                    "group": g["group"], "confirmed": g["confirmed"], "rejected": g["rejected"],
                    "n": g["n"], "rate": g["rate"], "ci": g["ci"],
                    "cluster_ci": g_cluster_ci, "cluster_weeks": g_cluster.get("clusters"),
                    "matched_base_rate": g_base["rate"], "lift_pp": (g["rate"] - g_base["rate"]) * 100.0
                    if (g["rate"] is not None and g_base["rate"] is not None) else None,
                    "exploratory": True,
                })
        log("")
        report["setups"][sid] = {
            "metric": metric, "direction": direction, "threshold": threshold, "horizon": horizon,
            "episode": ep_summ, "event_level": ev_summ,
            "matched_base_rate": base["rate"], "matched_base_samples": base["n_samples"],
            "matched_base_rate_by_month": base_month["rate"],
            "cluster_weekly_ci": cluster.get("ci"), "cluster_weeks": cluster.get("clusters"),
            "longrun_base_rate": base_long["rate"],
            "lift_pp": (ep_summ["rate"] - base["rate"]) * 100.0
            if (ep_summ["rate"] is not None and base["rate"] is not None) else None,
            "data_status": label,
            "breakdown": breakdown_json,
        }

    if args.replay:
        oos = setup_a_replay_oos(args.replay)
        report["oos_a"] = oos
        log("## Setup A — 长历史回放（SPY/QQQ 2008–2025，gamma 层代理；研究级假设生成，非实盘统计）")
        log(f"- 样本：{oos['source_rows']} 行；区间 {oos['date_range'][0]} ~ {oos['date_range'][1]}；{oos['note']}")
        log("- 注意：3 日窗口存在重叠、包含多个规则变体和分期比较，未做多重检验/交易成本校正；不能据此升级为实盘信号。")
        for key, v in oos["variants"].items():
            sm = v["summary"]
            ci_txt = ""
            if sm["ci"]:
                ci_txt = f" 95% CI {sm['ci'][0]*100:.1f}%-{sm['ci'][1]*100:.1f}%"
            log(f"- {v['label']}: {_fmt_pct(sm['rate'])} (n={sm['n']}){ci_txt}"
                f" ｜ 同层匹配基率 {_fmt_pct(v['matched_base_rate'])} ｜ Lift {_fmt_pp(sm['rate'], v['matched_base_rate'])}")
        log("  - 分期（A 代理）：")
        for name, v in oos["a_proxy_by_period"].items():
            sm = v["summary"]
            log(f"    - {name}: {_fmt_pct(sm['rate'])} (n={sm['n']}) ｜ 基率 {_fmt_pct(v['matched_base_rate'])}"
                f" ｜ Lift {_fmt_pp(sm['rate'], v['matched_base_rate'])}")
        log("  - 早/晚期拆分（A 代理）：")
        for name, v in oos["a_proxy_split"].items():
            sm = v["summary"]
            log(f"    - {name}: {_fmt_pct(sm['rate'])} (n={sm['n']}) ｜ 基率 {_fmt_pct(v['matched_base_rate'])}"
                f" ｜ Lift {_fmt_pp(sm['rate'], v['matched_base_rate'])}")
        log("")

    if getattr(args, "repriced_replay", None):
        rp = setup_a_repriced_oos(args.repriced_replay)
        report["oos_a_repriced"] = rp
        log("## Setup A — 重定价长历史回放（SPY/QQQ，实盘同口径 primary flip，含 below_flip；研究级假设生成）")
        log(f"- 样本：{rp['source_rows']} 行；区间 {rp['date_range'][0]} ~ {rp['date_range'][1]}；{rp['note']}")
        log("- 注意：3 日窗口重叠、多规则变体/分期比较未做多重检验与成本校正；代理规则不等同现场 A，不能据此升级为实盘信号。")
        log(f"- 位置分布：{rp.get('location_counts')}")
        for key, v in rp["variants"].items():
            sm = v["summary"]
            ci_txt = ""
            if sm["ci"]:
                ci_txt = f" 95% CI {sm['ci'][0]*100:.1f}%-{sm['ci'][1]*100:.1f}%"
            log(f"- {v['label']}: {_fmt_pct(sm['rate'])} (n={sm['n']}){ci_txt}"
                f" ｜ 同层匹配基率 {_fmt_pct(v['matched_base_rate'])} ｜ Lift {_fmt_pp(sm['rate'], v['matched_base_rate'])}")
        log("  - 分期（A 全规则代理）：")
        for name, v in rp["a_proxy_by_period"].items():
            sm = v["summary"]
            log(f"    - {name}: {_fmt_pct(sm['rate'])} (n={sm['n']}) ｜ 基率 {_fmt_pct(v['matched_base_rate'])}"
                f" ｜ Lift {_fmt_pp(sm['rate'], v['matched_base_rate'])}")
        log("  - 早/晚期拆分（A 全规则代理）：")
        for name, v in rp["a_proxy_split"].items():
            sm = v["summary"]
            log(f"    - {name}: {_fmt_pct(sm['rate'])} (n={sm['n']}) ｜ 基率 {_fmt_pct(v['matched_base_rate'])}"
                f" ｜ Lift {_fmt_pp(sm['rate'], v['matched_base_rate'])}")
        log("")

    if args.out:
        Path(args.out).write_text("\n".join(md_lines) + "\n", encoding="utf-8")
        print(f"报告已写入 {args.out}")
    return 0


def cmd_report(args) -> int:
    store = EventStore(_data_root(args))
    model = store.read_model()
    snaps = SnapshotStore(_data_root(args))
    snap = None
    if args.date and args.ticker:
        try:
            snap = snaps.load(args.date, args.ticker.upper(), args.session)
        except FileNotFoundError:
            snap = None
    if snap is None:
        snap = snaps.load_latest()
    if snap is None:
        print("没有可用快照，请先运行 store-snapshot / build-snapshot / pipeline_snapshot")
        return 1
    if args.session == "morning":
        text = render_morning(snap, market=_market_context("morning"), calendar=_calendar_lines())
    else:
        text = render_evening(snap, market=_market_context("evening"), calendar=_calendar_lines())
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"报告已写入: {args.out}")
    else:
        print(text)
    return 0


def _activity_from_analytics(data_root: Path, ticker: str, session: str) -> list:
    rows = _analytics_rows(data_root, ticker)
    sess = "evening" if session == "evening" else "morning"  # load_analytics_rows 已归一化
    row = next((r for r in reversed(rows) if r.get("session") == sess), None)
    if row is None:
        return None
    surge = (row or {}).get("top_surge") or []
    out = []
    for s in surge:
        out.append({
            "expiration": s.get("expiration"),
            "strike": s.get("strike"),
            "type": s.get("type"),
            "volume": s.get("volume"),
            "volume_prev": s.get("volume_prev"),
            "oi_prev": s.get("oi_prev"),
            "open_interest": s.get("oi") or s.get("open_interest"),
            "last_price": s.get("last_price"),
            "volume_source": s.get("volume_source"),
        })
    return out


def _market_context(session: str | None = None, data_root: str | None = None) -> dict:
    out = {"spy": None, "qqq": None, "vix": None, "fg_score": None, "fg_rating": None, "vol_environment": None}
    try:
        from src import data_fetcher as fetcher

        if session == "evening":
            # 晚报市场背景 SPY 用常规时段收盘价，避免盘后价（与 ticker 口径一致）
            ohlc = fetcher.fetch_ohlc_yfinance("SPY")
            spy = ohlc[3] if (ohlc and ohlc[3] is not None) else None
            if spy is None:
                spy, _ = fetcher.fetch_spot("SPY")
        else:
            spy, _ = fetcher.fetch_spot("SPY")
        out["spy"] = spy
    except Exception:
        pass
    try:
        from src import data_fetcher as fetcher

        qqq, _ = fetcher.fetch_spot_yfinance("QQQ")
        out["qqq"] = qqq
    except Exception:
        pass
    try:
        from src import data_fetcher as fetcher

        vix, _ = fetcher.fetch_spot_yfinance("^VIX")
        out["vix"] = vix
    except Exception:
        pass
    try:
        from src.fear_greed import fetch_fear_greed

        fg = fetch_fear_greed()
        if fg:
            out["fg_score"] = fg.get("score")
            out["fg_rating"] = fg.get("rating")
    except Exception:
        pass
    try:
        from src.market_context import build_market_context

        root = data_root or os.environ.get("OPTION_ALERT_DATA_ROOT") or str(Path(__file__).resolve().parent)
        ctx = build_market_context(
            "SPY", root, as_of=datetime.now().astimezone().date().isoformat(), allow_network=True
        )
        for k in (
            "spy_return", "qqq_return", "vix_term_structure", "vix_term_ratio_3m",
            "vix_term_percentile_1y", "vix9d", "vix3m", "vix6m", "vvix",
            "vvix_percentile_1y", "skew_index", "skew_percentile_1y", "us10y",
            "dxy", "dxy_return_1d",
        ):
            if ctx.get(k) is not None:
                out[k] = ctx[k]
    except Exception:
        pass
    return out


def _calendar_lines():
    try:
        from datetime import datetime
        from zoneinfo import ZoneInfo

        from src.calendars import build_macro_lines

        return build_macro_lines(datetime.now(ZoneInfo("America/New_York")))
    except Exception:
        return None


def _macro_event_dates():
    """本周剩余【高】美国事件的结构化日期（供事件差分；失败返回 None，差分自动沉默）。"""
    try:
        from datetime import datetime
        from zoneinfo import ZoneInfo

        from src.calendars import macro_event_dates

        return macro_event_dates(datetime.now(ZoneInfo("America/New_York")))
    except Exception:
        return None


def _load_tickers() -> list:
    path = Path(__file__).resolve().parent / "config" / "tickers.txt"
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            out.append(line.upper())
    return out


def _load_snapshot_or_latest(snaps: SnapshotStore, date_str: str, ticker: str, session: str):
    try:
        return snaps.load(date_str, ticker, session), date_str
    except FileNotFoundError:
        for d in reversed(snaps.list_days()):
            try:
                return snaps.load(d, ticker, session), d
            except FileNotFoundError:
                continue
        return None, None


def _prev_evening_snapshot(snaps: SnapshotStore, date_str: str, ticker: str):
    for d in reversed([x for x in snaps.list_days() if x < date_str]):
        try:
            return snaps.load(d, ticker, "evening")
        except FileNotFoundError:
            continue
    return None


def _setup_status(snapshot: dict, store: EventStore, config_root: Path, thresholds: dict) -> dict:
    detector = SetupDetector(str(config_root))
    events, _ = detector.detect(snapshot)
    model = store.read_model(verify=False)
    cal = trading_calendar_from_closes(store.root) or None
    eps = EpisodeClusterer(store).cluster(model["events"], trading_days=cal)
    if not events:
        return {"triggered": False, "display": "今日无 Setup 触发（机械检查全部 Setup）"}
    ev = events[0]
    sid = ev["setup_id"]
    s_eps = [e for e in eps if e["setup_id"] == sid]
    n = sum(1 for e in s_eps if e.get("representative_outcome") in ("CONFIRMED", "REJECTED"))
    qual = qualification(n_episodes=n, n_regimes=0, oos_lift_pp=None, ci_lower=None,
                         oos_available=False, thresholds=thresholds)
    # 日报验证卡：独立 Episode 命中率 / 同标的×月基率 / Lift / CI / 证据标签
    card = None
    try:
        pt = ev.get("primary_target") or {}
        metric = pt.get("metric")
        if metric:
            card = setup_validation_card(
                eps, store.root, sid, metric, pt.get("direction"),
                float(pt.get("threshold")), parse_horizon(pt.get("horizon", "3D")),
            )
    except Exception:  # noqa: BLE001  验证卡失败不影响报告主体
        card = None
    conf = ev.get("confirmation_status", [])
    satisfied = sum(1 for c in conf if c.get("met") is True)
    rejected_c = sum(1 for c in conf if c.get("met") is False)
    unknown = sum(1 for c in conf if c.get("met") is None)
    unknown_fields = [c.get("name") for c in conf if c.get("met") is None]
    direction = direction_components(snapshot)
    vol = volatility_components(snapshot)
    # RV 接入：历史已实现波动率（data/closes）+ 历史 IV（data/iv_history）
    # 按日期对齐后交给 pricing_proxy，IV−RV spread 百分位从此走真实计算而非退化路径。
    _p_dates, _p_ivs, _p_rvs = load_rv_iv_aligned(snapshot.get("ticker") or "")
    pricing = pricing_proxy(
        snapshot.get("momentum", {}).get("atm_iv"),
        rv_series=_p_rvs,
        iv_series=_p_ivs,
    )
    mech = mechanism_confidence(snapshot)
    gate = gate_pipeline(
        setup_trigger_met=True,
        qual=qual,
        direction=direction,
        volatility=vol,
        pricing=pricing,
        mechanism=mech,
        confirmation={"satisfied": satisfied, "required": len(conf)},
        data_ok=True,
    )
    status_text = gate["display"]
    core_n = thresholds.get("sample_gates", {}).get("core_n", 20)
    if (not qual["eligible"] and gate.get("reason_code") == "SAMPLE_INSUFFICIENT"
            and n >= core_n and qual.get("reasons")):
        status_text = f"实验中，未达验证资格（N={n}）：" + "；".join(qual["reasons"])
    regime = snapshot.get("regime") or {}
    location = snapshot.get("location") or {}
    pt = ev.get("primary_target") or {}
    return {
        "triggered": True,
        "setup_id": sid,
        "version": ev.get("setup_version", "v1"),
        "core": {
            "trend": f"{regime.get('trend', '?')}",
            "location": location.get("price_location") or "?",
            "gamma": f"{regime.get('gamma', '?')}（模型层）",
        },
        "confirmation": {
            "satisfied": satisfied,
            "rejected": rejected_c,
            "unknown": unknown,
            "unknown_fields": unknown_fields,
        },
        "qualification": {
            "n_episodes": qual["n_episodes"],
            "oos_lift_pp": qual.get("oos_lift_pp"),
            "ci_lower": qual.get("ci_lower"),
            "level": qual["level"],
        },
        "primary_target": pt,
        "status": status_text,
        "validation_card": card,
    }


def _render_status_arg(setup_status: dict) -> dict:
    if not setup_status.get("triggered"):
        return None
    return setup_status


def cmd_render_morning(args) -> int:
    data_root = _data_root(args)
    snaps = SnapshotStore(data_root)
    store = EventStore(data_root)
    ticker = args.ticker.upper()
    date_str = args.date or (snaps.load_latest() or {}).get("created_at", "")[:10]
    snap = snaps.load(date_str, ticker, "morning")
    prev = _prev_evening_snapshot(snaps, date_str, ticker)
    thresholds = yaml_mini.load(Path(args.config_root) / "thresholds.yaml")
    status = _setup_status(snap, store, Path(args.config_root), thresholds)
    text = render_morning(
        snap,
        prev_snapshot=prev,
        activity=_activity_from_analytics(data_root, ticker, "morning"),
        setup_status=_render_status_arg(status),
        reminders=morning_reminder_lines(
            datetime.fromisoformat(f"{date_str}T09:00:00-04:00")
        )
        if date_str
        else [],
        market=_market_context("morning"),
        calendar=_calendar_lines(),
        event_dates=_macro_event_dates(),
    )
    _write_report(args.out, text)
    return 0


def cmd_render_evening(args) -> int:
    data_root = _data_root(args)
    snaps = SnapshotStore(data_root)
    store = EventStore(data_root)
    ticker = args.ticker.upper()
    date_str = args.date or (snaps.load_latest() or {}).get("created_at", "")[:10]
    snap = snaps.load(date_str, ticker, "evening")
    morning = None
    try:
        morning = snaps.load(date_str, ticker, "morning")
    except FileNotFoundError:
        morning = None
    prev_evening = _prev_evening_snapshot(snaps, date_str, ticker)
    thresholds = yaml_mini.load(Path(args.config_root) / "thresholds.yaml")
    status = _setup_status(snap, store, Path(args.config_root), thresholds)
    text = render_evening(
        snap,
        morning=morning,
        activity=_activity_from_analytics(data_root, ticker, "evening"),
        setup_status=_render_status_arg(status),
        reminders=evening_reminder_lines(datetime.fromisoformat(f"{date_str}T17:00:00-04:00")) if date_str else [],
        market=_market_context("evening"),
        calendar=_calendar_lines(),
        event_dates=_macro_event_dates(),
        prev_close=(prev_evening or {}).get("spot"),
    )
    _write_report(args.out, text)
    return 0


def _write_report(out: str | None, text: str) -> None:
    if out:
        p = Path(out)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        print(f"报告已写入: {out}")
    else:
        print(text)


def cmd_gate_summary(args) -> int:
    data_root = _data_root(args)
    snaps = SnapshotStore(data_root)
    store = EventStore(data_root)
    thresholds = yaml_mini.load(Path(args.config_root) / "thresholds.yaml")
    print("== Gate 摘要（按最新快照） ==")
    for day in reversed(snaps.list_days()):
        for snap in snaps.load_day(day):
            status = _setup_status(snap, store, Path(args.config_root), thresholds)
            if status.get("triggered"):
                q = status.get("qualification", {})
                print(
                    f"{snap['created_at'][:10]} {snap['ticker']} {snap['session']} | Setup {status['setup_id']} | "
                    f"资格 {q.get('level')} (N={q.get('n_episodes')}) | {status['status']}"
                )
        break
    return 0


def cmd_regime_map(args) -> int:
    contracts = json.loads(Path(args.contracts).read_text(encoding="utf-8"))
    as_of = date.fromisoformat(args.as_of) if args.as_of else None
    result = regime_map(contracts, args.spot, as_of=as_of)
    if result is None:
        print("无法计算（无有效合约或 spot 无效）")
        return 1
    print(
        f"模型隐含 GEX 过零点: {result['flip_levels'] or '无（单边）'} | "
        f"当前区: {result['spot_zone']} | 用合约 {result['n_contracts_used']} 个，跳过 {result['n_contracts_skipped']}"
    )
    print(f"模式: {result['vol_surface_mode']} | 假设: {'; '.join(result['assumptions'])}")
    return 0


def _chunk_text(text: str, limit: int = 1900) -> list:
    """按行切分；单行超限时硬切，保证每条 ≤ limit。"""
    chunks = []
    current = []
    size = 0
    for line in text.split("\n"):
        if len(line) > limit:
            if current:
                chunks.append("\n".join(current))
                current, size = [], 0
            for i in range(0, len(line), limit):
                chunks.append(line[i:i + limit])
            continue
        if size + len(line) + 1 > limit and current:
            chunks.append("\n".join(current))
            current, size = [], 0
        current.append(line)
        size += len(line) + 1
    if current:
        chunks.append("\n".join(current))
    return chunks


def _post_webhook(webhook: str, body: dict) -> None:
    """发送单条消息到 Discord webhook：429 按 Retry-After 退避、5xx 短退避，最多 3 次。"""
    payload = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(
        webhook,
        data=payload,
        headers={"Content-Type": "application/json", "User-Agent": DISCORD_USER_AGENT},
    )
    for attempt in (1, 2, 3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                if resp.status >= 300:
                    raise RuntimeError(f"Discord webhook HTTP {resp.status}")
            return
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                wait = 3.0
                if e.code == 429:
                    try:
                        ra = float(e.headers.get("Retry-After", 2.0))
                        wait = min(max(ra, 1.0), 30.0)
                    except (TypeError, ValueError):
                        wait = 3.0
                print(f"Discord HTTP {e.code}，等待 {wait:.1f}s 后重试（第 {attempt}/3 次）")
                time.sleep(wait)
                continue
            raise


def _discord_send(webhook: str, text: str) -> None:
    """发送到 Discord webhook：切分 + 重试（纯文本，无彩色卡片）。"""
    webhook = (webhook or "").strip()
    if not webhook:
        raise RuntimeError("webhook URL 为空")
    if not text or not text.strip():
        raise RuntimeError("消息内容为空，拒绝发送")
    try:
        webhook_id = webhook.rstrip("/").rsplit("/", 2)[-2]
    except IndexError:
        webhook_id = "?"
    print(f"webhook id: {webhook_id}")
    chunks = _chunk_text(text)
    for i, chunk in enumerate(chunks):
        _post_webhook(webhook, {"content": chunk})
        # 限流护栏：Discord webhook 30 条/分钟。长报告切块连发会在第 31 条起吃 429，
        # 曾导致"消息已发出但命令报错 → 未写已发送标记 → 下一轮整份重发"（重复早报）。
        # 每条间隔 ≥2.1s（约 28 条/分钟），给整份发送留出余量。
        if i < len(chunks) - 1:
            time.sleep(2.1)


def _sent_log_path(data_root) -> Path:
    return Path(data_root) / "data" / "history" / "_sent_log.json"


def _session_zh(session: str) -> str:
    return {"morning": "早报", "evening": "晚报"}.get(session, session)


def _already_sent_today(data_root, session: str, today_str: str) -> bool:
    """幂等检查：当天该会话是否已成功发送（写入了 _sent_log.json）。"""
    path = _sent_log_path(data_root)
    if not path.exists():
        return False
    try:
        log = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return False
    return log.get("date") == today_str and _session_zh(session) in log.get("sessions", [])


def _mark_sent_today(data_root, session: str, today_str: str) -> None:
    """发送成功后写入发送记录（与 options_report.mark_sent 同格式，供看门狗/幂等共用）。"""
    path = _sent_log_path(data_root)
    path.parent.mkdir(parents=True, exist_ok=True)
    log = {"date": today_str, "sessions": []}
    if path.exists():
        try:
            existing = json.loads(path.read_text(encoding="utf-8"))
            if existing.get("date") == today_str:
                log = existing
        except Exception:
            pass
    name = _session_zh(session)
    if name not in log["sessions"]:
        log["sessions"].append(name)
    path.write_text(json.dumps(log, ensure_ascii=False), encoding="utf-8")


def cmd_send_report(args) -> int:
    data_root = _data_root(args)
    snaps = SnapshotStore(data_root)
    store = EventStore(data_root)
    thresholds = yaml_mini.load(Path(args.config_root) / "thresholds.yaml")
    ticker = args.ticker.upper()
    date_str = args.date or (snaps.load_latest() or {}).get("created_at", "")[:10]

    if args.verify:
        webhook = (args.webhook_url or "").strip()
        if not webhook:
            print("webhook URL 为空（secret 未设置？）")
            return 1
        try:
            req = urllib.request.Request(webhook, headers={"User-Agent": DISCORD_USER_AGENT})
            with urllib.request.urlopen(req, timeout=30) as resp:
                info = json.loads(resp.read().decode("utf-8"))
            print(
                f"webhook 有效: id={info.get('id')} name={info.get('name')!r} "
                f"channel_id={info.get('channel_id')}"
            )
            return 0
        except Exception as e:
            print(f"webhook 验证失败: {type(e).__name__}: {e}")
            return 1

    event_dates = _macro_event_dates()
    if args.session == "morning":
        snap, used_date = _load_snapshot_or_latest(snaps, date_str, ticker, "morning")
        if snap is None:
            print(f"无 morning 快照，跳过（当日晨报未生成）")
            return 0
        date_str = used_date
        prev = _prev_evening_snapshot(snaps, date_str, ticker)
        status = _setup_status(snap, store, Path(args.config_root), thresholds)
        text = render_morning(
            snap,
            prev_snapshot=prev,
            activity=_activity_from_analytics(data_root, ticker, "morning"),
            setup_status=_render_status_arg(status),
            reminders=morning_reminder_lines(
                datetime.fromisoformat(f"{date_str}T09:00:00-04:00")
            )
            if date_str
            else [],
            market=_market_context("morning"),
            calendar=_calendar_lines(),
            event_dates=event_dates,
        )
    else:
        snap, used_date = _load_snapshot_or_latest(snaps, date_str, ticker, "evening")
        if snap is None:
            print(f"无 evening 快照，跳过（当日晚报未生成）")
            return 0
        date_str = used_date
        morning = None
        try:
            morning = snaps.load(date_str, ticker, "morning")
        except FileNotFoundError:
            morning = None
        status = _setup_status(snap, store, Path(args.config_root), thresholds)
        text = render_evening(
            snap,
            morning=morning,
            activity=_activity_from_analytics(data_root, ticker, "evening"),
            setup_status=_render_status_arg(status),
            reminders=evening_reminder_lines(datetime.fromisoformat(f"{date_str}T17:00:00-04:00")) if date_str else [],
            market=_market_context("evening"),
            calendar=_calendar_lines(),
            event_dates=event_dates,
        )

    if args.dry_run:
        print(text)
        return 0
    if not args.webhook_url:
        print("未提供 --webhook-url，本次只打印不发送")
        print(text)
        return 1
    _discord_send(args.webhook_url, text)
    print(f"已发送 {args.session} {ticker} {date_str} 到 Discord")
    return 0


def cmd_send_report_all(args) -> int:
    data_root = _data_root(args)
    snaps = SnapshotStore(data_root)
    store = EventStore(data_root)
    thresholds = yaml_mini.load(Path(args.config_root) / "thresholds.yaml")
    tickers = _load_tickers()
    date_str = args.date or (snaps.load_latest() or {}).get("created_at", "")[:10]

    if args.verify:
        webhook = (args.webhook_url or "").strip()
        if not webhook:
            print("webhook URL 为空（secret 未设置？）")
            return 1
        try:
            req = urllib.request.Request(webhook, headers={"User-Agent": DISCORD_USER_AGENT})
            with urllib.request.urlopen(req, timeout=30) as resp:
                info = json.loads(resp.read().decode("utf-8"))
            print(
                f"webhook 有效: id={info.get('id')} name={info.get('name')!r} "
                f"channel_id={info.get('channel_id')}"
            )
            return 0
        except Exception as e:
            print(f"webhook 验证失败: {type(e).__name__}: {e}")
            return 1

    session_zh = "晨报" if args.session == "morning" else "晚报"
    market = _market_context(args.session)
    cal = _calendar_lines()
    event_dates = _macro_event_dates()
    body = []
    ticker_hl = {}
    used_dates = []
    latest_ts = ""
    render_failed = 0
    market_ve = None
    for t in tickers:
        snap, used_date = _load_snapshot_or_latest(snaps, date_str, t, args.session)
        if snap is None:
            print(f"无 {args.session} 快照，跳过 {t}")
            continue
        ts = snap.get("created_at") or ""
        if ts > latest_ts:
            latest_ts = ts
        if market_ve is None:
            snap_ve = (snap.get("context") or {}).get("vol_environment")
            if isinstance(snap_ve, dict):
                market_ve = snap_ve
        used_dates.append(used_date)
        try:
            status = _setup_status(snap, store, Path(args.config_root), thresholds)
            activity = _activity_from_analytics(data_root, t, args.session)
            if args.session == "morning":
                prev = _prev_evening_snapshot(snaps, used_date, t)
                text = ticker_morning(
                    snap,
                    prev_snapshot=prev,
                    activity=activity,
                    setup_status=_render_status_arg(status),
                    event_dates=event_dates,
                )
            else:
                morning = None
                try:
                    morning = snaps.load(used_date, t, "morning")
                except FileNotFoundError:
                    morning = None
                prev_evening = _prev_evening_snapshot(snaps, used_date, t)
                text = ticker_evening(
                    snap,
                    morning=morning,
                    activity=activity,
                    setup_status=_render_status_arg(status),
                    event_dates=event_dates,
                    prev_close=(prev_evening or {}).get("spot"),
                )
            prev_ref = prev if args.session == "morning" else (morning if args.session == "evening" else None)
            from report.highlight import build_highlights

            ticker_hl[t] = build_highlights(snap, activity=activity, prev=prev_ref, event_dates=event_dates)
        except Exception as e:
            render_failed += 1
            text = f"⚠️ {t} 区块渲染失败（已跳过）：{type(e).__name__}: {e}"
            print(text)
        body.append(text)

    if not body:
        print(f"无 {args.session} 快照，本次跳过（正常情况，例如周末/标的未抓取）")
        return 0
    if market_ve:
        market = {**market, "vol_environment": market_ve}
    final_date = max(used_dates)
    if date_str and final_date != date_str and not any(d == date_str for d in used_dates):
        # 整个时段都没有目标日期快照（全部回退到旧日期）：
        # 手动 FORCE 测试时不要把旧日期报告混进当天推送，直接跳过并说明原因。
        import os

        force = os.environ.get("FORCE", "").lower() == "true"
        if force:
            print(
                f"[FORCE] {date_str} 无任何 {args.session} 快照（最近为 {final_date}），"
                "为避免把旧日期报告混入本次推送，跳过发送"
            )
            return 0
    hm = latest_ts[11:16]
    lines = [f"# 📊 期权{session_zh} {final_date}" + (f"（快照 {hm} ET）" if hm else ""), ""]
    mixed = len(set(used_dates)) > 1
    if date_str and (final_date != date_str or mixed):
        if final_date != date_str:
            lines.append(
                f"⚠️ 数据时点说明：{date_str} 该时段快照未生成，本报告使用最近快照（{final_date}），"
                "内容为补发/回退数据"
            )
        elif mixed:
            lines.append(
                f"⚠️ 数据时点说明：部分标的缺少 {date_str} 快照，本报告混用最近可用快照"
                f"（最早 {min(used_dates)}，最新 {final_date}），请以各标的区块数据为准"
            )
        lines.append("")
    lines += market_block(market)
    lines += calendar_block(cal)
    from report.highlight import aggregate_highlights, highlights_section

    agg_items, truncated = aggregate_highlights(ticker_hl)
    hl_note = None
    no_hl = [t for t in tickers if not ticker_hl.get(t)]
    notes = []
    if truncated:
        notes.append("…（其余重点已截断，详见各标的区块）")
    if no_hl and agg_items:
        notes.append(f"其余 {len(no_hl)} 个标的今日无重点项（机械检查 highlight_v1）")
    if notes:
        hl_note = "\n".join(notes)
    lines += highlights_section(agg_items, note=hl_note)
    if args.session == "evening" and final_date:
        reminders = evening_reminder_lines(datetime.fromisoformat(f"{final_date}T17:00:00-04:00"))
        if reminders:
            lines += reminders + [""]
    lines += body
    full = "\n".join(lines)
    if args.dry_run:
        print(full)
        return 0
    if not args.webhook_url:
        print("未提供 --webhook-url")
        return 1
    if _already_sent_today(data_root, args.session, final_date):
        print(f"[幂等] {final_date} {session_zh} 已发送过（_sent_log），跳过本次发送")
        return 0
    _discord_send(args.webhook_url, full)
    _mark_sent_today(data_root, args.session, final_date)
    print(f"已发送合并{session_zh}（{len(body)} 个标的）到 Discord")
    return 1 if render_failed else 0


def cmd_audit(args) -> int:
    store = EventStore(_data_root(args))
    ok, errors = store.verify()
    print("== 完整性 ==")
    if ok:
        print("哈希链 OK（内容哈希 + prev_hash 链）")
    else:
        for e in errors:
            print("  [ERROR]", e)

    print("== 每日触发审计 ==")
    snaps = SnapshotStore(_data_root(args))
    audits = store.load_audits()
    audit_keys = {(a["date"], a["ticker"], a["session"], a["setup_id"]) for a in audits if a.get("checked")}
    setups = yaml_mini.load(Path(args.config_root) / "setups.yaml")["setups"]
    setup_ids = [s["setup_id"] for s in setups]
    missing = 0
    for day in snaps.list_days():
        for snap in snaps.load_day(day):
            for sid in setup_ids:
                if (day, snap["ticker"], snap["session"], sid) not in audit_keys:
                    missing += 1
                    print(f"  缺失检查: {day} {snap['ticker']} {snap['session']} setup={sid}")
    if missing == 0:
        print("所有 (日期, 标的, 时段, Setup) 均已机械检查")
    else:
        print(f"缺失 {missing} 项检查")
    return 0 if ok and missing == 0 else 1


def cmd_replay(args) -> int:
    from engine.replay import run_replay

    tickers = args.tickers or _load_tickers()
    stats = run_replay(
        tickers,
        start=args.start,
        end=args.end,
        layers=args.layers or None,
        out=Path(args.out) if args.out else None,
    )
    for t, n in stats.items():
        print(f"{t}: {n}")
    if args.oi_history:
        from engine.replay import write_oi_history

        hist = write_oi_history(tickers, start=args.start, end=args.end)
        print("--- OI 历史序列 ---")
        for t, n in hist.items():
            print(f"{t}: {n} 天 -> data/oi_history/{t}.csv")
    return 0


def cmd_analog(args) -> int:
    from engine.analog import run_analog

    tickers = [t.upper() for t in args.tickers] if args.tickers else ["SPY", "QQQ"]
    repo = Path(__file__).resolve().parent
    stats = run_analog(
        repo / "thesis" / "replay_episodes_v1.jsonl",
        repo,
        tickers,
        args.freeze,
        args.horizons,
        Path(args.out) if args.out else repo / "thesis" / "analog_validation.jsonl",
    )
    print(f"analog: {stats}")
    return 0


def main() -> int:
    _ensure_utf8()
    args = build_parser().parse_args()
    return {
        "store-snapshot": cmd_store_snapshot,
        "build-snapshot": cmd_build_snapshot,
        "detect": cmd_detect,
        "evaluate": cmd_evaluate,
        "invalidate": cmd_invalidate,
        "episodes": cmd_episodes,
        "validate": cmd_validate,
        "report": cmd_report,
        "render-morning": cmd_render_morning,
        "render-evening": cmd_render_evening,
        "gate-summary": cmd_gate_summary,
        "regime-map": cmd_regime_map,
        "send-report": cmd_send_report,
        "send-report-all": cmd_send_report_all,
        "audit": cmd_audit,
        "replay": cmd_replay,
        "analog": cmd_analog,
    }[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
