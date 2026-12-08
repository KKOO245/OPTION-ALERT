# -*- coding: utf-8 -*-
"""
数据获取层（v3）
----------------
主源：CBOE 官方延迟期权接口（全链 + IV + 全部希腊字母，免费、无需 key）
兜底：yfinance（现价 + 期权链；yfinance 没有希腊字母，用 vollib 按 Black-Scholes 补算）

CBOE 抓取与 OCC 合约解析借鉴 global-stock-data
(Apache-2.0, https://github.com/simonlin1212/global-stock-data)。
CBOE 数据仅供个人研究；商用或再分发前需取得 Cboe 授权。
"""

import datetime
import math
import re
import threading
import time

import requests

CBOE_BASE = "https://cdn.cboe.com/api/global/delayed_quotes"
USER_AGENT = "Mozilla/5.0 (option-alert-report/3.0)"

RISK_FREE_RATE = 0.05  # 参考无风险利率，用于 vollib 希腊字母估算


class DataNotAvailable(Exception):
    """该标的确没有数据（无期权 / 不在 CBOE 覆盖范围）"""


class DataSourceError(Exception):
    """网络 / 限流 / 接口变更等真错误，需要冒泡给上层"""


class DataStale(Exception):
    """数据源返回的文档已停止更新（冻结），不能当当前数据使用"""


# ---------- OCC 合约代码解析 ----------
# 标的 + YYMMDD + C/P + 8 位行权价（千分之一美元）；root 允许含数字（拆股调整合约如 NVDA1）
_OSI = re.compile(
    r"^(?P<root>[A-Z][A-Z0-9]*)(?P<y>\d{2})(?P<m>\d{2})(?P<d>\d{2})"
    r"(?P<cp>[CP])(?P<strike>\d{8})$"
)


def parse_osi(symbol):
    m = _OSI.match(symbol or "")
    if not m:
        return {}
    g = m.groupdict()
    return {
        "expiration": f"20{g['y']}-{g['m']}-{g['d']}",
        "type": "call" if g["cp"] == "C" else "put",
        "strike": int(g["strike"]) / 1000.0,
    }


# ---------- CBOE 请求封装（限速 + 错误分类） ----------
_lock = threading.Lock()
_last_request = 0.0
_MAX_PER_SEC = 4.0


def _throttle():
    global _last_request
    with _lock:
        gap = 1.0 / _MAX_PER_SEC - (time.monotonic() - _last_request)
        if gap > 0:
            time.sleep(gap)
        _last_request = time.monotonic()


def official_get(url, as_json=False, timeout=30):
    _throttle()
    try:
        r = requests.get(url, headers={"User-Agent": USER_AGENT,
                                       "Referer": "https://www.cboe.com/"}, timeout=timeout)
        r.raise_for_status()
    except requests.HTTPError as e:
        code = e.response.status_code
        if code == 404:
            raise DataNotAvailable(
                f"HTTP 404 {url[:80]} — 资源不存在（该标的可能无期权或不在 CBOE 覆盖范围）"
            ) from e
        hint = {403: "被拒绝：限流、封禁或权限问题", 429: "请求过快"}.get(code, "")
        raise DataSourceError(f"HTTP {code} {url[:80]} — {hint}") from e
    except requests.RequestException as e:
        raise DataSourceError(
            f"请求失败 {url[:80]} — {type(e).__name__}: {e}"
        ) from e
    return r.json() if as_json else r.text


def fetch_chain_cboe(ticker):
    """CBOE 官方延时期权全链（仅美股），一次请求返回全部到期日"""
    raw = official_get(f"{CBOE_BASE}/options/{ticker}.json", as_json=True)
    data = raw.get("data") or {}
    contracts = []
    for o in data.get("options") or []:
        meta = parse_osi(o.get("option", ""))
        if not meta:
            continue
        contracts.append({
            "contract_symbol": o["option"],
            "expiration": meta["expiration"],
            "type": meta["type"],
            "strike": meta["strike"],
            "last": o.get("last_trade_price"),
            "bid": o.get("bid"),
            "ask": o.get("ask"),
            "volume": o.get("volume") or 0,
            "open_interest": o.get("open_interest") or 0,
            "iv": o.get("iv"),
            "delta": o.get("delta"),
            "gamma": o.get("gamma"),
            "theta": o.get("theta"),
            "vega": o.get("vega"),
            "rho": o.get("rho"),
        })
    if not contracts:
        raise DataNotAvailable(
            f"{ticker} 未返回任何期权合约（可能无期权或不在 CBOE 覆盖范围）"
        )
    return {
        "contracts": contracts,
        "spot": data.get("current_price"),
        "timestamp": raw.get("timestamp"),
        "source": "cboe",
    }


def fetch_spot_cboe(ticker):
    """CBOE 个股快照现价（可与期权链配合定 ATM）"""
    try:
        d = official_get(f"{CBOE_BASE}/quotes/{ticker}.json", as_json=True).get("data") or {}
        return d.get("current_price")
    except Exception:
        return None


# ---------- yfinance 兜底 ----------
def _days_to_exp(exp_str):
    exp = datetime.datetime.strptime(exp_str, "%Y-%m-%d").date()
    return (exp - datetime.date.today()).days


def _vollib_greeks(flag, spot, strike, dte, sigma):
    """用 vollib（Black-Scholes）估算希腊字母；ETF 期权实际为美式，这里仅作参考级估算"""
    if sigma is None or sigma <= 0 or spot is None or strike is None or strike <= 0:
        return None, None, None, None, None
    try:
        from vollib.black_scholes.greeks import analytical as g

        t = max(dte, 1) / 365.0
        delta = g.delta(flag, spot, strike, t, RISK_FREE_RATE, sigma)
        gamma = g.gamma(flag, spot, strike, t, RISK_FREE_RATE, sigma)
        theta = g.theta(flag, spot, strike, t, RISK_FREE_RATE, sigma)
        vega = g.vega(flag, spot, strike, t, RISK_FREE_RATE, sigma)
        rho = g.rho(flag, spot, strike, t, RISK_FREE_RATE, sigma)
        return delta, gamma, theta, vega, rho
    except Exception:
        return None, None, None, None, None


def fetch_spot_yfinance(ticker):
    """yfinance 现价，返回 (现价, 前收盘价)"""
    import yfinance as yf

    tk = yf.Ticker(ticker)
    price, prev_close = None, None
    try:
        fi = tk.fast_info
        price = fi.get("last_price") if hasattr(fi, "get") else getattr(fi, "last_price", None)
        prev_close = fi.get("previous_close") if hasattr(fi, "get") else getattr(fi, "previous_close", None)
    except Exception as e:
        print(f"[警告] fast_info 获取 {ticker} 现价失败: {e}")
    if price is None:
        try:
            hist = tk.history(period="5d")
            if not hist.empty:
                price = float(hist["Close"].iloc[-1])
                if len(hist) > 1:
                    prev_close = float(hist["Close"].iloc[-2])
        except Exception as e:
            print(f"[警告] history 获取 {ticker} 现价失败: {e}")
    return price, prev_close


def fetch_ohlc_yfinance(ticker):
    """yfinance 当日 OHLC bar，返回 (day_high, day_low, day_open, day_close)；失败返回 (None,)*4，不猜测。

    晨报取到的是截至抓取时刻的盘中高/低；晚报取到的是当日完整高/低。
    day_close 是常规时段（4:00pm ET）收盘价——晚报用它与现价区分，避免抓取到盘后价。
    时间口径随快照 created_at 保存，报告据此展示。
    """
    import yfinance as yf

    try:
        hist = yf.Ticker(ticker).history(period="1d", interval="1d")
        if hist is None or hist.empty:
            return None, None, None, None
        row = hist.iloc[-1]
        high = float(row["High"])
        low = float(row["Low"])
        opn = float(row["Open"])
        close = float(row["Close"])
        if not all(math.isfinite(v) for v in (high, low, opn, close)):
            print(f"[警告] 获取 {ticker} 当日 OHLC 含非有限值（NaN/Inf），忽略")
            return None, None, None, None
        return high, low, opn, close
    except Exception as e:
        print(f"[警告] 获取 {ticker} 当日 OHLC 失败: {e}")
        return None, None, None, None


def fetch_option_volumes_yfinance(ticker, expirations):
    """按到期日批量抓 yfinance 期权链，返回 {contract_symbol: {"volume": int, "last": float}}。

    仅用于 CBOE 延迟源缺量价时的补量（B 方案，只补量/最新价，不碰 OI/IV/delta）。
    失败或缺数据返回空 dict，保持原 N/A，不猜测。
    """
    import yfinance as yf

    out = {}
    if not expirations:
        return out
    try:
        tk = yf.Ticker(ticker)
        for exp in expirations:
            try:
                chain = tk.option_chain(str(exp))
            except Exception:
                continue
            rows = []
            try:
                rows += chain.calls.to_dict("records")
            except Exception:
                pass
            try:
                rows += chain.puts.to_dict("records")
            except Exception:
                pass
            for row in rows:
                sym = row.get("contractSymbol")
                if not sym:
                    continue
                vol = row.get("volume")
                last = row.get("lastPrice")
                # NaN 防御：yfinance 常对无成交合约返回 NaN；NaN 不是 None，
                # 直接 int(nan) 会抛 ValueError 拖垮整个补量
                try:
                    vol_f = float(vol)
                    vol_i = int(vol_f) if math.isfinite(vol_f) else 0
                except (TypeError, ValueError):
                    vol_i = 0
                try:
                    last_f = float(last)
                    last_f = last_f if math.isfinite(last_f) else None
                except (TypeError, ValueError):
                    last_f = None
                out[str(sym)] = {
                    "volume": vol_i,
                    "last": last_f,
                }
    except Exception as e:
        print(f"[警告] yfinance 补量失败（保持 N/A）: {e}")
        return {}
    return out


def fetch_chain_yfinance(ticker, spot=None, max_days=40):
    """yfinance 期权链（max_days 天内），IV 有、希腊字母用 vollib 补算"""
    import yfinance as yf

    tk = yf.Ticker(ticker)
    today = datetime.date.today()
    try:
        expirations = tk.options
    except Exception as e:
        raise DataSourceError(f"yfinance 无法获取 {ticker} 的到期日列表: {e}") from e

    contracts = []
    for exp_str in expirations:
        exp_date = datetime.datetime.strptime(exp_str, "%Y-%m-%d").date()
        if not (0 <= (exp_date - today).days <= max_days):
            continue
        try:
            chain = tk.option_chain(exp_str)
        except Exception as e:
            print(f"[警告] yfinance 跳过 {ticker} {exp_str}: {e}")
            continue
        for side, flag in (("calls", "c"), ("puts", "p")):
            for row in getattr(chain, side).to_dict("records"):
                iv = row.get("impliedVolatility")
                dte = (exp_date - today).days
                delta, gamma, theta, vega, rho = _vollib_greeks(
                    flag, spot, row.get("strike"), dte, iv
                )
                contracts.append({
                    "contract_symbol": row.get("contractSymbol"),
                    "expiration": exp_str,
                    "type": side[:-1],
                    "strike": row.get("strike"),
                    "last": row.get("lastPrice"),
                    "bid": row.get("bid"),
                    "ask": row.get("ask"),
                    "volume": row.get("volume") or 0,
                    "open_interest": row.get("openInterest") or 0,
                    "iv": iv,
                    "delta": delta,
                    "gamma": gamma,
                    "theta": theta,
                    "vega": vega,
                    "rho": rho,
                })
    if not contracts:
        raise DataNotAvailable(f"{ticker} 在 {max_days} 天内没有抓到任何期权合约")
    return {
        "contracts": contracts,
        "spot": spot,
        "timestamp": datetime.datetime.now().isoformat(timespec="seconds"),
        "source": "yfinance",
    }


def normalize_contracts(contracts, spot):
    """补全 dte / mid / premium / vol_oi_ratio / moneyness 字段"""
    for c in contracts:
        c["dte"] = _days_to_exp(c["expiration"])
        bid, ask, last = c.get("bid"), c.get("ask"), c.get("last")
        mid = None
        if bid is not None and ask is not None:
            mid = (bid + ask) / 2.0
        elif last is not None:
            mid = last
        c["mid"] = mid
        vol = c.get("volume") or 0
        oi = c.get("open_interest") or 0
        c["premium"] = mid * vol if mid else 0.0
        c["vol_oi_ratio"] = (vol / oi) if oi > 0 else (None if vol == 0 else float("inf"))
        c["moneyness"] = (c["strike"] / spot - 1.0) if spot else None
    return contracts


def fetch_spot(ticker):
    """现价：CBOE 优先，yfinance 兜底"""
    price = fetch_spot_cboe(ticker)
    prev_close = None
    if price is None:
        try:
            price, prev_close = fetch_spot_yfinance(ticker)
        except Exception as e:
            print(f"[警告] {ticker} 现价获取失败: {e}")
    return price, prev_close


def fetch_chain(ticker, max_days=40):
    """主入口：CBOE 优先，失败/冻结自动降级 yfinance；返回 (contracts, spot, source)"""
    contracts, spot, meta = fetch_chain_meta(ticker, max_days=max_days)
    return contracts, spot, meta.get("source")


def fetch_quotes_timestamp(ticker):
    """行情文档时间戳（同标的、同 CDN）：用作期权链新鲜度的参照系。

    为什么用相对参照而不是绝对时间：休市/假日期间期权链和行情会一起变旧，
    用"期权链落后行情多少小时"判定，天然免疫交易日历与节假日。
    """
    try:
        raw = official_get(f"{CBOE_BASE}/quotes/{ticker}.json", as_json=True) or {}
        return _parse_doc_ts(raw.get("timestamp"))
    except Exception:
        return None


def _parse_doc_ts(v):
    """CBOE 文档时间戳（UTC，形如 2026-12-08 17:18:33）→ datetime；失败 None。"""
    if not v:
        return None
    s = str(v).strip().replace("T", " ")
    for fmt, width in (("%Y-%m-%d %H:%M:%S", 19), ("%Y-%m-%d %H:%M", 16), ("%Y-%m-%d", 10)):
        try:
            return datetime.datetime.strptime(s[:width], fmt)
        except ValueError:
            continue
    return None


def judge_freshness(ticker, doc_ts, max_lag_hours=12.0, max_age_hours=72.0):
    """判定 CBOE 期权链文档是否还在推进。

    判据（优先相对、其次绝对）：
      1) 期权链时间戳落后同标的行情时间戳 > max_lag_hours → 冻结；
      2) 拿不到行情时间戳时，退化为"文档年龄 > max_age_hours"；
      3) 无时间戳 → 视为不可信（冻结），宁可降级。
    """
    now = datetime.datetime.utcnow()
    out = {
        "doc_ts": doc_ts.isoformat(sep=" ") if doc_ts else None,
        "age_hours": None,
        "lag_hours": None,
        "stale": False,
        "reason": "",
    }
    if doc_ts is None:
        out["stale"] = True
        out["reason"] = "CBOE 期权链文档无时间戳"
        return out
    out["age_hours"] = round((now - doc_ts).total_seconds() / 3600.0, 1)
    q_ts = fetch_quotes_timestamp(ticker)
    if q_ts is not None:
        lag = (q_ts - doc_ts).total_seconds() / 3600.0
        out["lag_hours"] = round(lag, 1)
        if lag > max_lag_hours:
            out["stale"] = True
            out["reason"] = f"CBOE 期权链文档落后行情 {lag:.0f} 小时（文档 {doc_ts:%Y-%m-%d %H:%M}）"
        return out
    if out["age_hours"] > max_age_hours:
        out["stale"] = True
        out["reason"] = f"CBOE 期权链文档已 {out['age_hours']:.0f} 小时未更新"
    return out


def fetch_chain_meta(ticker, max_days=40, max_lag_hours=12.0, max_age_hours=72.0):
    """抓取期权链并返回来源元信息。

    返回 (contracts, spot, meta)；meta 含：
      source(cboe/yfinance) / doc_ts / age_hours / lag_hours / stale / stale_reason / fallback_reason
    冻结或失败时降级 yfinance —— 绝不把冻结数据当今天的链使用。
    """
    meta = {
        "ticker": ticker,
        "source": "cboe",
        "doc_ts": None,
        "age_hours": None,
        "lag_hours": None,
        "stale": False,
        "stale_reason": "",
        "fallback_reason": "",
    }
    result = None
    try:
        result = fetch_chain_cboe(ticker)
        fr = judge_freshness(
            ticker, _parse_doc_ts(result.get("timestamp")),
            max_lag_hours=max_lag_hours, max_age_hours=max_age_hours,
        )
        meta.update({
            "doc_ts": fr["doc_ts"],
            "age_hours": fr["age_hours"],
            "lag_hours": fr["lag_hours"],
            "stale": fr["stale"],
            "stale_reason": fr["reason"],
        })
        if fr["stale"]:
            raise DataStale(fr["reason"])
    except DataStale as e:
        result = None
        meta["stale"] = True
        meta["stale_reason"] = str(e)
    except (DataNotAvailable, DataSourceError) as e:
        result = None
        meta["fail_reason"] = str(e)
    except Exception as e:  # noqa: BLE001
        result = None
        meta["fail_reason"] = f"{type(e).__name__}: {e}"

    if result is None:
        reason = meta.get("stale_reason") or meta.get("fail_reason") or "CBOE 不可用"
        print(f"[降级] {ticker} 改用 yfinance: {reason}")
        spot, _ = fetch_spot(ticker)
        result = fetch_chain_yfinance(ticker, spot=spot, max_days=max_days)
        meta["source"] = result.get("source") or "yfinance"
        if not meta.get("stale_reason"):
            meta["stale_reason"] = ""
        meta["fallback_reason"] = reason

    contracts = normalize_contracts(result["contracts"], result.get("spot"))
    contracts = [c for c in contracts if 0 <= c["dte"] <= max_days]
    if not contracts:
        raise DataNotAvailable(f"{ticker} 在 {max_days} 天内没有有效合约")
    return contracts, result.get("spot"), meta
