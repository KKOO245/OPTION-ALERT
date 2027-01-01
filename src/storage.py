# -*- coding: utf-8 -*-
"""
存储层（v3）
------------
1. data/history/{ticker}.csv   最近一次全量快照（覆盖式），用于 OI 日环比检测
2. data/analytics/{ticker}.csv 每日紧凑指标（追加式、长期保留），
   用于 IV Rank / IV 历史对比等；一年 6-8 个标的也只有几 MB
"""

import datetime
import json
import os
from zoneinfo import ZoneInfo

import pandas as pd

TORONTO_TZ = ZoneInfo("America/Toronto")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HISTORY_DIR = os.path.join(BASE_DIR, "data", "history")
ANALYTICS_DIR = os.path.join(BASE_DIR, "data", "analytics")
IV_HIST_DIR = os.path.join(BASE_DIR, "data", "iv_history")
CLOSES_DIR = os.path.join(BASE_DIR, "data", "closes")
CHAIN_HISTORY_DIR = os.path.join(BASE_DIR, "data", "chain_history")

ANALYTICS_COLUMNS = [
    "date", "session", "source", "price",
    "pcr_vol_near", "pcr_oi_near", "pcr_vol_all", "pcr_oi_all",
    "max_pain_near", "max_pain_monthly",
    "atm_iv_near", "atm_iv_monthly", "term_ratio", "iv_skew_25",
    "expected_move_pct", "net_delta_oi", "net_gamma_oi",
    "oi_concentration", "top_unusual", "top_surge",
]


def _today():
    """多伦多“今天”（交易日口径）。

    GitHub Actions runner 是 UTC：晚间 21:00 ET 运行时已是次日 02:00 UTC，
    直接用 date.today() 会把晚报行记成次日日期，与快照 created_at（ET）错位一天，
    导致 snapshot_builder 选错“上一场”做环比。统一改用 America/Toronto。
    """
    return datetime.datetime.now(TORONTO_TZ).date().isoformat()


# ---------- 最近快照（OI 日环比） ----------
def load_prev_snapshot(ticker):
    path = os.path.join(HISTORY_DIR, f"{ticker}.csv")
    if not os.path.exists(path):
        return None
    try:
        return pd.read_csv(path)
    except Exception as e:
        print(f"[警告] 读取 {ticker} 历史快照失败: {e}")
        return None


def _snapshot_meta_path(ticker):
    return os.path.join(HISTORY_DIR, f"{ticker}.meta.json")


def _snapshot_date(as_of_date=None):
    """基线日期：交易口径（调用方传报告日期），缺省回退本地日期。"""
    return str(as_of_date)[:10] if as_of_date else _today()


def _baseline_readonly():
    """基线只读模式：简报等"刷新快照"流程用，只刷新报告数据，不动 OI 环比基线。"""
    return os.environ.get("BASELINE_READONLY", "false").lower() == "true"


def _log_baseline_write(ticker, action, date, data_source, doc_ts, reason=""):
    """基线写入留痕（state/baseline_writes.jsonl），用于事后归因"谁在哪一刻写了基线"。"""
    try:
        path = os.path.join(BASE_DIR, "state", "baseline_writes.jsonl")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        rec = {
            "ts": datetime.datetime.now().isoformat(timespec="seconds"),
            "ticker": ticker,
            "action": action,
            "date": date,
            "data_source": str(data_source or "").lower(),
            "doc_ts": doc_ts,
            "reason": reason,
            "pid_session": os.environ.get("FORCE_SESSION") or "",
        }
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception:  # noqa: BLE001
        pass


def save_snapshot(ticker, contracts, data_source=None, doc_ts=None,
                  as_of_date=None, force=False):
    """写入 OI 日环比基线。

    规则（2026-12-08 修正）：
      - **同一交易日只允许第一次写入生效**，之后的运行不覆盖（覆盖会让当天后续
        运行的 ΔOI 变成"自己减自己"，全链恒为 0）；
      - BASELINE_READONLY=true 时完全不写（简报刷新快照用）；
      - force=True 仅用于人工重建基线（默认不走）。
    返回 True=已写入，False=跳过。
    """
    date = _snapshot_date(as_of_date)
    if _baseline_readonly() and not force:
        _log_baseline_write(ticker, "skipped_readonly", date, data_source, doc_ts,
                            "BASELINE_READONLY=true")
        print(f"[基线] {ticker} 只读模式，跳过基线写入（{date}）")
        return False

    meta = load_snapshot_meta(ticker)
    prev_date = str(meta.get("date"))[:10] if meta.get("date") else ""
    if prev_date == date and not force:
        _log_baseline_write(ticker, "skipped_same_day", date, data_source, doc_ts,
                            f"当日基线已存在（来源 {meta.get('data_source')}）")
        print(f"[基线] {ticker} {date} 基线已存在（来源 {meta.get('data_source')}），不覆盖")
        return False

    os.makedirs(HISTORY_DIR, exist_ok=True)
    path = os.path.join(HISTORY_DIR, f"{ticker}.csv")
    src = str(data_source or "cboe").lower()
    rows = [{
        "contractSymbol": c["contract_symbol"],
        "openInterest": c.get("open_interest") or 0,
        "volume": c.get("volume") or 0,
        "snapshot_date": date,
        "data_source": src,
    } for c in contracts]
    pd.DataFrame(rows).to_csv(path, index=False)
    try:
        with open(_snapshot_meta_path(ticker), "w", encoding="utf-8") as f:
            json.dump({
                "date": date,
                "data_source": src,
                "doc_ts": doc_ts,
                "written_at": datetime.datetime.now().isoformat(timespec="seconds"),
                "previous_date": prev_date or None,
            }, f, ensure_ascii=False, indent=1)
    except Exception as e:  # noqa: BLE001
        print(f"[警告] {ticker} 快照元信息写入失败: {e}")
    _log_baseline_write(ticker, "written", date, data_source, doc_ts,
                        f"覆盖 {prev_date}" if prev_date else "首次写入")
    return True


def load_snapshot_meta(ticker):
    """读取基线元信息：{date, data_source, doc_ts, written_at}；缺失返回 {}。"""
    path = _snapshot_meta_path(ticker)
    if not os.path.exists(path):
        # 兼容老数据：没有 meta 时用 CSV 里的 snapshot_date 兜底
        df = load_prev_snapshot(ticker)
        if df is not None and hasattr(df, "columns") and "snapshot_date" in df.columns:
            vals = df["snapshot_date"].dropna().unique()
            if len(vals):
                src = "cboe"
                if "data_source" in df.columns:
                    sv = df["data_source"].dropna().unique()
                    if len(sv):
                        src = str(sv[0])
                return {"date": str(vals[0])[:10], "data_source": src, "doc_ts": None}
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            meta = json.load(f)
        return meta if isinstance(meta, dict) else {}
    except Exception:
        return {}


def _latest_chain_history_before(ticker, before_date):
    """找 {ticker} 在 before_date 之前最近一天的链存档（用于同一交易日重跑时取回上一日基线）。"""
    import glob

    d = os.path.join(CHAIN_HISTORY_DIR, ticker)
    if not os.path.isdir(d):
        return None
    best = None
    for f in sorted(glob.glob(os.path.join(d, "*.csv.gz"))):
        date = os.path.basename(f)[:10]
        if date < before_date:
            best = (date, f)
    return best


def load_delta_baseline(ticker, today):
    """取"用于计算 ΔOI 的基线"，返回 (df, meta)。

    为什么需要它：
      基线的写入发生在当天收盘后。一旦当天写过，同一天内再跑一次（重试/晚报重复触发）
      就会拿到"今天"的基线，ΔOI 变成自己减自己。此时正确的对比对象是**上一交易日的链**，
      而不是今天的基线 —— 所以这里回退到链存档里最近一天（< today）的快照。
    """
    meta = load_snapshot_meta(ticker)
    date = str(meta.get("date"))[:10] if meta.get("date") else ""
    if date and date >= str(today)[:10]:
        hit = _latest_chain_history_before(ticker, str(today)[:10])
        if hit:
            date0, path0 = hit
            try:
                df = pd.read_csv(path0)
                src = "cboe"
                if "data_source" in df.columns:
                    vals = df["data_source"].dropna().unique()
                    if len(vals):
                        src = str(vals[0])
                return df, {
                    "date": date0,
                    "data_source": src,
                    "doc_ts": None,
                    "source_note": "chain_history",
                }
            except Exception as e:  # noqa: BLE001
                print(f"[警告] {ticker} 读取链存档基线失败（回落当日基线）: {e}")
    return load_prev_snapshot(ticker), meta


# 全字段链存档列（键：输出列名 → 合约 dict 键；缺省值兜底）
CHAIN_FULL_FIELDS = [
    ("contractSymbol", "contract_symbol", None),
    ("strike", "strike", None),
    ("expiration", "expiration", None),
    ("right", "type", None),
    ("openInterest", "open_interest", 0),
    ("volume", "volume", 0),
    ("bid", "bid", None),
    ("ask", "ask", None),
    ("last", "last", None),
    ("mid", "mid", None),
    ("iv", "iv", None),
    ("delta", "delta", None),
    ("gamma", "gamma", None),
    ("theta", "theta", None),
    ("vega", "vega", None),
    ("rho", "rho", None),
    ("dte", "dte", None),
]


_SESSION_ALIASES = {"morning": "morning", "evening": "evening", "早报": "morning", "晚报": "evening"}


def append_chain_history(ticker, contracts, date=None, data_source=None, session=None):
    """把当天全量合约快照【全字段】永久存档（data/chain_history/{ticker}/{date}.csv.gz）。

    - 主文件 {date}.csv.gz 保持“同一日期最后一次写入为准”（兼容所有现有读取方）。
    - 2026-12-30 起：若传入 session（morning/evening），另存一份到
      data/chain_history/{ticker}/sessions/{date}_{session}.csv.gz，
      早报与晚报全链不再互相覆盖（sessions 子目录不被现有 glob 读取方误读）。
    - 2026-12-31 起：每行附加 captured_at（精确抓取时间，含时区）与 session，
      用于区分报价时点/陈旧程度，避免再用日期猜测抓取时间。
    - 字段：contractSymbol, strike, expiration, right, openInterest, volume,
      bid, ask, last, mid, iv, delta, gamma, theta, vega, rho, dte, snapshot_date,
      captured_at, session。
    """
    d = date or _today()
    captured_at = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    tdir = os.path.join(CHAIN_HISTORY_DIR, ticker)
    os.makedirs(tdir, exist_ok=True)
    path = os.path.join(tdir, f"{d}.csv.gz")
    sess = _SESSION_ALIASES.get(str(session).strip()) if session else None
    rows = []
    for c in contracts:
        row = {"snapshot_date": d, "captured_at": captured_at, "session": sess}
        if data_source:
            row["data_source"] = str(data_source).lower()
        for out_k, src_k, default in CHAIN_FULL_FIELDS:
            v = c.get(src_k)
            if v is None:
                v = default
            row[out_k] = v
        rows.append(row)
    df = pd.DataFrame(rows)
    df.to_csv(path, index=False, compression="gzip")
    if sess:
        sdir = os.path.join(tdir, "sessions")
        os.makedirs(sdir, exist_ok=True)
        df.to_csv(os.path.join(sdir, f"{d}_{sess}.csv.gz"), index=False, compression="gzip")


# ---------- 每日紧凑指标（长期积累） ----------
def append_analytics(ticker, session, source, metrics, date=None):
    """追加当日紧凑指标。date 应传交易时段所属的 ET 日期（如调用方的 today_str）；
    不传则退回多伦多“今天”。"""
    d = str(date)[:10] if date else _today()
    os.makedirs(ANALYTICS_DIR, exist_ok=True)
    path = os.path.join(ANALYTICS_DIR, f"{ticker}.csv")
    # 同一天同一个时段只追加一次，防止重试/重复测试产生重复行
    if os.path.exists(path) and os.path.getsize(path) > 0:
        try:
            existing = pd.read_csv(path)
            if ((existing["date"] == d) & (existing["session"] == session)).any():
                print(f"[跳过] {ticker} {d} {session} 指标已存在，不重复追加。")
                return
        except Exception:
            pass
    row = {k: metrics.get(k) for k in ANALYTICS_COLUMNS}
    row["date"] = d
    row["session"] = session
    row["source"] = source
    for k in ("oi_concentration", "top_unusual", "top_surge"):
        v = row.get(k)
        if isinstance(v, (list, dict)):
            row[k] = json.dumps(v, ensure_ascii=False)
    df = pd.DataFrame([row])[ANALYTICS_COLUMNS]
    if os.path.exists(path) and os.path.getsize(path) > 0:
        df.to_csv(path, mode="a", header=False, index=False)
    else:
        df.to_csv(path, index=False)


def load_analytics(ticker):
    path = os.path.join(ANALYTICS_DIR, f"{ticker}.csv")
    if not os.path.exists(path):
        return pd.DataFrame()
    try:
        return pd.read_csv(path)
    except Exception:
        return pd.DataFrame()


def load_iv_history(ticker, min_obs=20):
    """每个交易日取最后一次的 ATM IV 序列，用于 IV Rank。
    已接线：data/iv_history（历史回填，ThetaData EOD 口径）优先，
    data/analytics（每日指标，CBOE 实时口径）补充回填截止日之后的新日期。"""
    _dates, ivs = load_iv_series(ticker)
    return ivs if len(ivs) >= min_obs else []


def load_iv_series(ticker):
    """合并后的每日 ATM IV 序列：
    1) data/iv_history/{ticker}.csv —— ThetaData EOD 历史回填（2023-06 起），同日期优先
    2) data/analytics/{ticker}.csv —— 每日指标，补回填截止日之后的新日期
    返回 (dates, ivs) 两个按日期升序的列表；同一日期只保留一个值。
    """
    daily: dict = {}
    p = os.path.join(IV_HIST_DIR, f"{ticker}.csv")
    if os.path.exists(p) and os.path.getsize(p) > 0:
        try:
            df = pd.read_csv(p)
            if "date" in df.columns and "atm_iv_near" in df.columns:
                sub = df.dropna(subset=["atm_iv_near"])
                for _, r in sub.iterrows():
                    try:
                        daily[str(r["date"])] = float(r["atm_iv_near"])
                    except (TypeError, ValueError):
                        continue
        except Exception as e:
            print(f"[警告] 读取 {ticker} iv_history 失败: {e}")
    a = load_analytics(ticker)
    if not a.empty and "atm_iv_near" in a.columns:
        a = a.dropna(subset=["atm_iv_near"])
        if "date" in a.columns and "session" in a.columns:
            a = a.sort_values(["date", "session"])
            for d, grp in a.groupby("date"):
                ds = str(d)
                if ds not in daily:  # iv_history 优先，同源长历史
                    try:
                        wd = pd.to_datetime(ds).weekday()
                    except Exception:
                        wd = 0  # 解析失败不拦截（保守保留）
                    if wd >= 5:
                        continue  # 周末行（手工/测试跑出来的）不进 IV 历史
                    try:
                        daily[ds] = float(grp["atm_iv_near"].iloc[-1])
                    except (TypeError, ValueError):
                        continue
    items = sorted(daily.items())
    dates = [d for d, _ in items]
    ivs = [v for _, v in items]
    return dates, ivs


def load_rv_series(ticker, lookback=20):
    """从 data/closes 全历史计算每日已实现波动率（对数收益滚动 std × √252）。
    返回 {date: rv}；窗口内收益不足 lookback 的天数不返回（不猜测）。
    """
    import math

    path = os.path.join(CLOSES_DIR, f"{ticker}.csv")
    if not os.path.exists(path):
        return {}
    try:
        df = pd.read_csv(path)
    except Exception:
        return {}
    if not {"date", "close"}.issubset(df.columns):
        return {}
    df = df.dropna(subset=["close"]).sort_values("date")
    df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")
    # 对数收益（与回放引擎/学术口径一致）；简单收益在日频上差异为二阶小量，但口径统一更严谨
    close = pd.Series(df["close"], dtype=float)
    ret = (close / close.shift(1)).apply(math.log)
    rv = ret.rolling(lookback).std() * math.sqrt(252)
    out = {}
    for d, v in zip(df["date"], rv):
        if v is not None and v == v and v > 0:
            out[str(d)] = float(v)
    return out


def load_rv_iv_aligned(ticker, lookback=20):
    """合并 IV 历史与 RV 历史（按日期对齐），返回 (dates, ivs, rvs)。
    pricing_proxy 的 iv_series/rv_series 必须逐日对应，故只取两者都有的日期。
    """
    dates, ivs = load_iv_series(ticker)
    rv_map = load_rv_series(ticker, lookback)
    out_d, out_i, out_r = [], [], []
    for d, iv in zip(dates, ivs):
        rv = rv_map.get(d)
        if rv is not None:
            out_d.append(d)
            out_i.append(iv)
            out_r.append(rv)
    return out_d, out_i, out_r


def load_session_value(ticker, session, field, date=None):
    """取某一天某个时段的某个指标值（如今天早报的 ATM IV）"""
    df = load_analytics(ticker)
    if df.empty or field not in df.columns:
        return None
    d = date or _today()
    rows = df[(df["date"] == d) & (df["session"] == session)]
    if rows.empty:
        return None
    val = rows.iloc[-1][field]
    try:
        return float(val)
    except (TypeError, ValueError):
        return None
