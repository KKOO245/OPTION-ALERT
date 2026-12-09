# Forward ΔOI 补算（backfill） — 2026-12-08

- 生成时间：2026-12-08T17:22:38
- 标记：**backfill（事后补算）** —— 与当日实时输出不是同一性质，不得混入回测样本
- 依据：`data/chain_history/<ticker>/<上一交易日>.csv.gz`（基线） → `data/chain_history/<ticker>/2026-12-08.csv.gz`（当日链）
- 口径说明：OI 一天只发布一次（美东约 21:05）。补算得到的是「上一次已发布 OI → 当日可见的最新已发布 OI」的完整交易日变化，不是日内资金流。

| 标的 | 基线日 | 来源 | 口径 | 置信度 |
|---|---|---|---|---|
| AAPL | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| AMD | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| AMZN | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| AVGO | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| BE | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| COIN | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| DIS | 2026-12-07 | CBOE → YAHOO | 跨源衔接（LOW，仅参考） | LOW |
| GDX | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| GOOGL | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| INTC | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| ISRG | 2026-12-07 | CBOE → YAHOO | 跨源衔接（LOW，仅参考） | LOW |
| IWM | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| META | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| MP | 2026-12-07 | CBOE → YAHOO | 跨源衔接（LOW，仅参考） | LOW |
| MSFT | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| MSTR | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| MU | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| NBIS | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| NFLX | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| NNE | 2026-12-07 | CBOE → YAHOO | 跨源衔接（LOW，仅参考） | LOW |
| NVDA | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| PLTR | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| QCOM | 2026-12-07 | CBOE → YAHOO | 跨源衔接（LOW，仅参考） | LOW |
| QQQ | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| SLV | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| SNDK | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| SOXX | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| SPCX | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| SPY | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| TSLA | 2026-12-07 | CBOE → CBOE | 同源日环比（HIGH） | HIGH |
| USAR | 2026-12-07 | CBOE → YAHOO | 跨源衔接（LOW，仅参考） | LOW |
| XBI | 2026-12-07 | CBOE → YAHOO | 跨源衔接（LOW，仅参考） | LOW |

## AAPL---CBOE  （同源日环比（HIGH））
12-09  C +11.4k / P +17.2k ｜ Activity HIGH ｜ 1D
12-11  C +19.9k / P +8.4k ｜ Activity HIGH ｜ 3D
12-14  C +1.4k / P +1.7k ｜ Activity HIGH ｜ 6D
12-16  C +0.5k / P +0.3k ｜ Activity HIGH ｜ 8D

## AMD---CBOE  （同源日环比（HIGH））
12-09  C +8.3k / P +6.9k ｜ Activity HIGH ｜ 1D
12-11  C +7.7k / P +5.9k ｜ Activity HIGH ｜ 3D
12-14  C +1.5k / P +0.5k ｜ Activity HIGH ｜ 6D
12-16  C +3.0k / P +0.7k ｜ Activity HIGH ｜ 8D

## AMZN---CBOE  （同源日环比（HIGH））
12-09  C +10.5k / P +9.0k ｜ Activity HIGH ｜ 1D
12-11  C +18.9k / P +7.7k ｜ Activity HIGH ｜ 3D
12-14  C +1.2k / P +0.8k ｜ Activity HIGH ｜ 6D
12-16  C +0.5k / P +0.2k ｜ Activity HIGH ｜ 8D

## AVGO---CBOE  （同源日环比（HIGH））
12-11  C +10.1k / P +6.3k ｜ Activity HIGH ｜ 3D
12-14  C +1.4k / P +1.2k ｜ Activity HIGH ｜ 6D
12-16  C +0.3k / P +0.3k ｜ Activity HIGH ｜ 8D
12-18  C +4.2k / P -0.8k ｜ Activity HIGH ｜ 10D

## BE---CBOE  （同源日环比（HIGH））
12-11  C +4.4k / P +4.2k ｜ Activity HIGH ｜ 3D
12-18  C +2.0k / P -2.8k ｜ Activity HIGH ｜ 10D
12-24  C +0.2k / P -0.7k ｜ Activity HIGH ｜ 16D
12-31  C -40 / P +0.5k ｜ Activity HIGH ｜ 23D

## COIN---CBOE  （同源日环比（HIGH））
12-11  C +5.0k / P +2.0k ｜ Activity HIGH ｜ 3D
12-18  C -4.8k / P -2.7k ｜ Activity HIGH ｜ 10D
12-24  C +0.3k / P +0.1k ｜ Activity MEDIUM ｜ 16D
12-31  C +0.4k / P +0.4k ｜ Activity HIGH ｜ 23D

## DIS---YAHOO  （跨源衔接（LOW，仅参考））
※ 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考
12-11  C +2.8k / P +5.8k ｜ Activity HIGH ｜ 3D
12-18  C -0.6k / P +4.9k ｜ Activity MEDIUM ｜ 10D
12-24  C +0.8k / P +0.3k ｜ Activity HIGH ｜ 16D
12-31  C +0.6k / P +1.2k ｜ Activity HIGH ｜ 23D

## GDX---CBOE  （同源日环比（HIGH））
12-09  C +5.5k / P +4.6k ｜ Activity HIGH ｜ 1D
12-11  C +1.6k / P +1.6k ｜ Activity HIGH ｜ 3D
12-14  C +0.4k / P +0.1k ｜ Activity HIGH ｜ 6D
12-16  C -10 / P +38 ｜ Activity MEDIUM ｜ 8D

## GOOGL---CBOE  （同源日环比（HIGH））
12-09  C +5.9k / P +4.2k ｜ Activity HIGH ｜ 1D
12-11  C +7.4k / P +0.9k ｜ Activity HIGH ｜ 3D
12-14  C +1.3k / P +1.4k ｜ Activity HIGH ｜ 6D
12-16  C +0.1k / P +0.1k ｜ Activity HIGH ｜ 8D

## INTC---CBOE  （同源日环比（HIGH））
12-11  C +10.1k / P +11.2k ｜ Activity HIGH ｜ 3D
12-18  C +1.3k / P -6.4k ｜ Activity MEDIUM ｜ 10D
12-24  C +6.0k / P +0.4k ｜ Activity HIGH ｜ 16D
12-31  C +0.3k / P +0.8k ｜ Activity HIGH ｜ 23D

## ISRG---YAHOO  （跨源衔接（LOW，仅参考））
※ 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考
12-11  C +0.8k / P +0.8k ｜ Activity HIGH ｜ 3D
12-18  C +0.7k / P +0.3k ｜ Activity MEDIUM ｜ 10D
12-24  C +0.4k / P +0.4k ｜ Activity MEDIUM ｜ 16D
12-31  C +0.4k / P +0.7k ｜ Activity HIGH ｜ 23D

## IWM---CBOE  （同源日环比（HIGH））
12-09  C +4.9k / P +10.7k ｜ Activity HIGH ｜ 1D
12-10  C +6.5k / P +4.3k ｜ Activity HIGH ｜ 2D
12-11  C +16.9k / P +24.6k ｜ Activity HIGH ｜ 3D
12-14  C +2.6k / P +3.1k ｜ Activity HIGH ｜ 6D

## META---CBOE  （同源日环比（HIGH））
12-09  C +8.3k / P +6.0k ｜ Activity HIGH ｜ 1D
12-11  C +19.6k / P +4.2k ｜ Activity HIGH ｜ 3D
12-14  C +1.7k / P +1.0k ｜ Activity HIGH ｜ 6D
12-16  C +1.5k / P +1.0k ｜ Activity HIGH ｜ 8D

## MP---YAHOO  （跨源衔接（LOW，仅参考））
※ 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考
12-11  C +6.1k / P +2.3k ｜ Activity HIGH ｜ 3D
12-18  C -0.4k / P +0.7k ｜ Activity MEDIUM ｜ 10D
12-24  C +1.2k / P +2.6k ｜ Activity HIGH ｜ 16D
12-31  C +1.5k / P +0.4k ｜ Activity HIGH ｜ 23D

## MSFT---CBOE  （同源日环比（HIGH））
12-09  C +6.6k / P +3.3k ｜ Activity HIGH ｜ 1D
12-11  C +5.2k / P +4.8k ｜ Activity HIGH ｜ 3D
12-14  C +1.1k / P +0.2k ｜ Activity HIGH ｜ 6D
12-16  C +0.2k / P +14 ｜ Activity MEDIUM ｜ 8D

## MSTR---CBOE  （同源日环比（HIGH））
12-11  C +16.3k / P +8.9k ｜ Activity HIGH ｜ 3D
12-18  C +3.4k / P +4.5k ｜ Activity MEDIUM ｜ 10D
12-24  C +5.0k / P +3.5k ｜ Activity HIGH ｜ 16D
12-31  C +1.1k / P +0.2k ｜ Activity HIGH ｜ 23D

## MU---CBOE  （同源日环比（HIGH））
12-09  C +13.6k / P +18.1k ｜ Activity HIGH ｜ 1D
12-11  C +16.6k / P +7.8k ｜ Activity HIGH ｜ 3D
12-14  C +2.9k / P +0.8k ｜ Activity HIGH ｜ 6D
12-16  C +3.9k / P +0.9k ｜ Activity HIGH ｜ 8D

## NBIS---CBOE  （同源日环比（HIGH））
12-11  C +10.5k / P +2.6k ｜ Activity HIGH ｜ 3D
12-18  C +2.5k / P -1.6k ｜ Activity MEDIUM ｜ 10D
12-24  C +0.2k / P +0.3k ｜ Activity MEDIUM ｜ 16D
12-31  C +0.3k / P +0.4k ｜ Activity HIGH ｜ 23D

## NFLX---CBOE  （同源日环比（HIGH））
12-11  C +13.9k / P +3.0k ｜ Activity HIGH ｜ 3D
12-18  C +7.8k / P -6.8k ｜ Activity HIGH ｜ 10D
12-24  C +0.9k / P +0.7k ｜ Activity HIGH ｜ 16D
12-31  C +1.0k / P +0.1k ｜ Activity HIGH ｜ 23D

## NNE---YAHOO  （跨源衔接（LOW，仅参考））
※ 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考
12-11  C +1.5k / P +0.5k ｜ Activity HIGH ｜ 3D
12-18  C +0.9k / P +0.4k ｜ Activity HIGH ｜ 10D
12-24  C +0.2k / P +67 ｜ Activity MEDIUM ｜ 16D
12-31  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 23D

## NVDA---CBOE  （同源日环比（HIGH））
12-09  C +119.7k / P +57.7k ｜ Activity HIGH ｜ 1D
12-11  C +90.4k / P +39.0k ｜ Activity HIGH ｜ 3D
12-14  C +15.5k / P +11.1k ｜ Activity HIGH ｜ 6D
12-16  C +5.1k / P +3.3k ｜ Activity HIGH ｜ 8D

## PLTR---CBOE  （同源日环比（HIGH））
12-11  C +22.0k / P +6.4k ｜ Activity HIGH ｜ 3D
12-18  C -4.8k / P +2.8k ｜ Activity HIGH ｜ 10D
12-24  C +0.3k / P +0.6k ｜ Activity HIGH ｜ 16D
12-31  C +0.4k / P +99 ｜ Activity MEDIUM ｜ 23D

## QCOM---YAHOO  （跨源衔接（LOW，仅参考））
※ 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考
12-11  C +10.9k / P +6.2k ｜ Activity HIGH ｜ 3D
12-18  C +5.0k / P -2.4k ｜ Activity MEDIUM ｜ 10D
12-24  C +0.6k / P +1.1k ｜ Activity HIGH ｜ 16D
12-31  C +2.3k / P +2.2k ｜ Activity HIGH ｜ 23D

## QQQ---CBOE  （同源日环比（HIGH））
12-09  C +37.8k / P +37.8k ｜ Activity HIGH ｜ 1D
12-10  C +18.7k / P +8.6k ｜ Activity HIGH ｜ 2D
12-11  C +18.9k / P +47.0k ｜ Activity HIGH ｜ 3D
12-14  C +8.3k / P +10.0k ｜ Activity HIGH ｜ 6D

## SLV---CBOE  （同源日环比（HIGH））
12-09  C +11.7k / P +5.5k ｜ Activity HIGH ｜ 1D
12-11  C +9.0k / P +2.8k ｜ Activity HIGH ｜ 3D
12-14  C +2.4k / P +1.9k ｜ Activity HIGH ｜ 6D
12-16  C +0.5k / P +1.2k ｜ Activity HIGH ｜ 8D

## SNDK---CBOE  （同源日环比（HIGH））
12-11  C +13.6k / P +12.6k ｜ Activity HIGH ｜ 3D
12-18  C +1.8k / P -3.2k ｜ Activity MEDIUM ｜ 10D
12-24  C +1.3k / P +10 ｜ Activity HIGH ｜ 16D
12-31  C +1.0k / P +0.6k ｜ Activity HIGH ｜ 23D

## SOXX---CBOE  （同源日环比（HIGH））
12-11  C +1.7k / P +1.2k ｜ Activity HIGH ｜ 3D
12-18  C -3.4k / P -4.4k ｜ Activity HIGH ｜ 10D
12-24  C +78 / P -66 ｜ Activity MEDIUM ｜ 16D
12-31  C +0.2k / P +44 ｜ Activity MEDIUM ｜ 23D

## SPCX---CBOE  （同源日环比（HIGH））
12-09  C +14.6k / P +15.0k ｜ Activity HIGH ｜ 1D
12-11  C +82.0k / P +16.3k ｜ Activity HIGH ｜ 3D
12-14  C +2.0k / P +1.0k ｜ Activity HIGH ｜ 6D
12-16  C +1.0k / P +0.3k ｜ Activity HIGH ｜ 8D

## SPY---CBOE  （同源日环比（HIGH））
12-09  C +61.7k / P +185.4k ｜ Activity HIGH ｜ 1D
12-10  C +16.9k / P -25.5k ｜ Activity HIGH ｜ 2D
12-11  C +31.0k / P -41.2k ｜ Activity HIGH ｜ 3D
12-14  C +23.1k / P +22.9k ｜ Activity HIGH ｜ 6D

## TSLA---CBOE  （同源日环比（HIGH））
12-09  C +32.2k / P +22.4k ｜ Activity HIGH ｜ 1D
12-11  C +19.3k / P +16.1k ｜ Activity HIGH ｜ 3D
12-14  C +24.2k / P +3.3k ｜ Activity HIGH ｜ 6D
12-16  C +2.2k / P +2.2k ｜ Activity HIGH ｜ 8D

## USAR---YAHOO  （跨源衔接（LOW，仅参考））
※ 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考
12-11  C +3.6k / P +1.3k ｜ Activity HIGH ｜ 3D
12-18  C +1.6k / P -0.5k ｜ Activity MEDIUM ｜ 10D
12-24  C +0.3k / P +27 ｜ Activity HIGH ｜ 16D
12-31  C +0.6k / P +74 ｜ Activity HIGH ｜ 23D

## XBI---YAHOO  （跨源衔接（LOW，仅参考））
※ 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考
12-11  C +4.3k / P +11.3k ｜ Activity HIGH ｜ 3D
12-18  C +1.8k / P -37.4k ｜ Activity HIGH ｜ 10D
12-24  C +0.3k / P +0.4k ｜ Activity MEDIUM ｜ 16D
12-31  C +0.7k / P +1.0k ｜ Activity HIGH ｜ 23D

⚠️ 以上为事后补算，仅用于核对当日数据是否齐全；不代表当日推送的实际内容。