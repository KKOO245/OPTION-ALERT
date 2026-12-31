# -*- coding: utf-8 -*-
"""盘中链快照（本地保存，不进 Git）。

- 标的范围：config/tickers.txt 当前全部标的（只读，不缩减、不修改该文件）。
- 输出位置：仓库外的本地目录（默认 D:\\git\\EXTERNAL DATA\\OPTION-ALERT-INTRADAY），
  不写 data/chain_history，不触发任何 git 提交。
- 每条记录带精确 captured_at（含时区）、session_label、数据源、合约数与标的现价；
  同时写当天 meta.json 记录成功/失败情况。
- 只做原始数据采集；OB/IV/Volume 口径仍按数据源原始值保存，不做“下午 ΔOI”之类推断。

用法：
  python scripts/intraday_snapshot.py
  python scripts/intraday_snapshot.py --tickers SPY QQQ
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))
if str(BASE_DIR / "src") not in sys.path:
    sys.path.insert(0, str(BASE_DIR / "src"))

from src import storage  # noqa: E402

DEFAULT_OUT = r"D:\git\EXTERNAL DATA\OPTION-ALERT-INTRADAY"
LOG_PATH = BASE_DIR / "scripts" / "intraday_snapshot.log"


def _log(msg: str) -> None:
    line = f"[intraday] {msg}"
    print(line, flush=True)
    try:
        with LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(f"{datetime.datetime.now().isoformat(timespec='seconds')} {line}\n")
    except Exception:  # noqa: BLE001
        pass


def load_tickers(config_root: Path | None = None) -> List[str]:
    p = (config_root or (BASE_DIR / "config")) / "tickers.txt"
    out: List[str] = []
    for line in p.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s and not s.startswith("#"):
            out.append(s.upper())
    return out


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_snapshot(
    out_root: str | os.PathLike,
    ticker: str,
    contracts: List[Dict[str, Any]],
    spot: float | None,
    source: str | None,
    captured_at: str | None = None,
    session_label: str = "intraday",
) -> Path:
    """把一只标的的盘中链写到本地目录（原子替换 + 更新当天 meta.json）。"""
    ticker = ticker.upper()
    captured_at = captured_at or datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    try:
        day = datetime.datetime.fromisoformat(captured_at).date().isoformat()
    except ValueError:
        day = captured_at[:10]
    out_dir = Path(out_root) / "chain_intraday" / day
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{ticker}.csv.gz"

    rows = []
    for c in contracts:
        row: Dict[str, Any] = {
            "snapshot_date": day,
            "captured_at": captured_at,
            "session_label": session_label,
        }
        if source:
            row["data_source"] = str(source).lower()
        for out_k, src_k, default in storage.CHAIN_FULL_FIELDS:
            v = c.get(src_k)
            if v is None:
                v = default
            row[out_k] = v
        rows.append(row)
    df = pd.DataFrame(rows)
    tmp = out_dir / f".{ticker}.csv.gz.tmp"
    df.to_csv(tmp, index=False, compression="gzip")
    os.replace(tmp, path)

    meta_path = out_dir / "meta.json"
    meta: Dict[str, Any] = {"date": day, "updated_at": captured_at, "tickers": {}}
    if meta_path.exists():
        try:
            old = json.loads(meta_path.read_text(encoding="utf-8"))
            if isinstance(old, dict) and isinstance(old.get("tickers"), dict):
                meta = {**old, "date": day, "updated_at": captured_at}
        except Exception:  # noqa: BLE001
            pass
    meta["tickers"][ticker] = {
        "file": path.name,
        "captured_at": captured_at,
        "session_label": session_label,
        "data_source": source,
        "n_contracts": len(contracts),
        "spot": spot,
        "size_bytes": path.stat().st_size,
        "sha256": _sha256(path),
    }
    tmp_meta = out_dir / ".meta.json.tmp"
    tmp_meta.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp_meta, meta_path)
    return path


def main() -> int:
    p = argparse.ArgumentParser(description="OPTION-ALERT 盘中链快照（仅本地保存）")
    p.add_argument("--out-dir", default=os.environ.get("OPTION_ALERT_INTRADAY_DIR") or DEFAULT_OUT)
    p.add_argument("--tickers", nargs="*", help="覆盖标的列表；默认读取 config/tickers.txt")
    p.add_argument("--config-root", default=str(BASE_DIR / "config"))
    p.add_argument("--session-label", default="intraday")
    p.add_argument("--captured-at", default=None, help="ISO 时间戳；默认当前时间")
    args = p.parse_args()

    tickers = [t.upper() for t in (args.tickers or load_tickers(Path(args.config_root)))]
    captured_at = args.captured_at or datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    _log(f"开始 | 标的({len(tickers)}) | captured_at={captured_at} | out={args.out_dir}")

    try:
        import data_fetcher as fetcher
    except Exception as e:  # noqa: BLE001
        _log(f"导入 data_fetcher 失败: {type(e).__name__}: {e}")
        return 1

    ok = 0
    errors: List[str] = []
    for t in tickers:
        try:
            contracts, spot, source = fetcher.fetch_chain(t)
            if not contracts:
                raise ValueError("空链")
            path = write_snapshot(
                args.out_dir, t, contracts, spot, source,
                captured_at=captured_at, session_label=args.session_label,
            )
            ok += 1
            _log(f"{t} 合约={len(contracts)} spot={spot} source={source} -> {path}")
        except Exception as e:  # noqa: BLE001
            errors.append(f"{t}: {type(e).__name__}: {e}")
            _log(f"{t} 失败: {type(e).__name__}: {e}")
    if errors:
        # 把失败信息写入当天 meta，便于后续审计（不覆盖成功记录）
        try:
            day = datetime.datetime.fromisoformat(captured_at).date().isoformat()
            out_dir = Path(args.out_dir) / "chain_intraday" / day
            out_dir.mkdir(parents=True, exist_ok=True)
            meta_path = out_dir / "meta.json"
            meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {"date": day, "tickers": {}}
            meta["errors"] = errors
            meta["updated_at"] = captured_at
            meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    _log(f"完成 | 成功 {ok}/{len(tickers)} | 失败 {len(errors)}")
    return 0 if ok > 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
