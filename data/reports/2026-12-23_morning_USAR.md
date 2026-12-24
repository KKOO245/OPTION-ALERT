# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $734.46 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 15:20） ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-24（1D）ATM IV 186.1% vs 12-31 132.8%（差 +53.3pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-31 6C ΔOI +1,830（距现价 -1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 6C ΔOI +6,198 占该期限总 OI 21.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## USAR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 5.58 → 今开 5.98（+7.2%） | 较昨收变动（含盘初走势） ｜ 今日高 6.70 ｜ 低 5.92

Options: P/C成交量 0.22 | OI比 0.28 | ATM IV 186.1% | Skew -12.4pp | Term 0.68 | ExpMove ±7.7%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.68，近月 IV 高于远月）｜Put 保护异常便宜（Skew -12.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.28）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.22×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.28×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±7.7% ｜ 12-31（8D）±15.6% ｜ 01-08（16D）±21.2% ｜ 01-15（23D）±25.1%
   ⇒ IV–VIX Spread: +169.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 9,758,304 | GEX Change vs 上次快照 4,853,346 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 223 / LOW 67 / INVALID 64
结构观察区: NO_CROSS
量化视角： 正 Gamma（976万，无历史分位）｜正 Gamma 增强（+485万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 6（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 6.0C — Vol 15,413 | 最新价 $0.09 | OI 888→7086 (ΔOI +6198张) | ΔOI/Volume 40.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6198张（+698.0% vs前日OI），连续性待观察（方向未知）
01-15 9.0C — Vol 505 | 最新价 $0.10 | OI 3218→7430 (ΔOI +4212张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4212张（+130.9% vs前日OI），连续性待观察（方向未知）
01-15 6.5C — Vol 4,163 | 最新价 $0.36 | OI 0→3598 (ΔOI +3598张) | ΔOI/Volume 86.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3598张（前日OI缺失），连续性待观察（方向未知）
12-31 6.0C — Vol 5,001 | 最新价 $0.22 | OI 338→3650 (ΔOI +3312张) | ΔOI/Volume 66.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3312张（+979.9% vs前日OI），连续性待观察（方向未知）
01-15 6.0C — Vol 5,251 | 最新价 $0.53 | OI 2968→5976 (ΔOI +3008张) | ΔOI/Volume 57.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3008张（+101.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 20,328 张（Put 0 / Call 20,328），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +10.2k / P +3.3k ｜ Activity HIGH ｜ 1D（新行权价 C 2）
12-31  C +8.0k / P +3.3k ｜ Activity HIGH ｜ 8D（新行权价 C 1）
01-08  C +8.3k / P +0.9k ｜ Activity HIGH ｜ 16D
01-15  C +10.1k / P -1.9k ｜ Activity HIGH ｜ 23D（新行权价 C 5.2k / P 0.2k）
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（YFINANCE → CBOE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-24 Forward Structure
存量OI: C 22.3k / P 6.3k，今日变化ΔOI: C +10.2k / P +3.3k（新行权价 C 2），平值价格ATM: C $0.26 / P $0.25 ｜ ATM IV 186.1%，净 delta 敞口 738k shares
Top ΔOI: C 6 +6,198 ｜ C 5 +2,136
仓位参考: Max Pain 6 ｜ Call Wall 6（-9.1%，弱）（OI 7.1k）
量化解读： 存量 Call 重｜ATM IV 186.1%｜历史 Rank 96%（近端代理）｜IV/RV 1.51×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 737,858 股

📆 12-31 Forward Structure
存量OI: C 19.6k / P 5.8k，今日变化ΔOI: C +8.0k / P +3.3k（新行权价 C 1），平值价格ATM: C $0.54 / P $0.49 ｜ ATM IV 132.8%，净 delta 敞口 426k shares
Top ΔOI: C 6 +3,312 ｜ C 6 +1,830 ｜ C 5 +1,816
仓位参考: Max Pain 6 ｜ Call Wall 7（+6.1%，弱）（OI 4.9k） ｜ Put Wall 6（-9.1%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 132.8%｜历史 Rank 96%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 正 426,371 股

📆 01-08 Forward Structure
存量OI: C 12.2k / P 2.4k，今日变化ΔOI: C +8.3k / P +0.9k，平值价格ATM: C $0.73 / P $0.67 ｜ ATM IV 130.4%，净 delta 敞口 524k shares
Top ΔOI: C 6 +2,751 ｜ C 5 +1,960 ｜ C 5 +919
仓位参考: Max Pain 5 ｜ Call Wall 6（-9.1%）（OI 3.7k） ｜ Put Wall 6（-9.1%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 130.4%｜历史 Rank 96%（近端代理）｜IV/RV 1.06×（近似）｜净 delta 敞口 正 523,612 股

📆 01-15 Forward Structure
存量OI: C 229.3k / P 113.9k，今日变化ΔOI: C +10.1k / P -1.9k（新行权价 C 5.2k / P 0.2k），平值价格ATM: C $0.86 / P $0.80 ｜ ATM IV 133.8%，净 delta 敞口 652k shares
Top ΔOI: C 9 +4,212 ｜ C 6 +3,008 ｜ C 7 +1,642
仓位参考: Max Pain 9
量化解读： 存量 Call 重｜ATM IV 133.8%｜历史 Rank 96%（近端代理）｜IV/RV 1.09×（近似）｜净 delta 敞口 正 651,599 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 186.1% vs 12-31 132.8%（差 +53.3pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/USAR_morning.json