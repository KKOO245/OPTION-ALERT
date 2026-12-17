# 期权晚报 2026-12-17（快照 16:40 ET）

📊 市场环境

SPY $719.14 ｜ QQQ $667.39
VIX 20.38 ↓14.3%（5D -22.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 134.6% vs 12-24 103.3%（差 +31.3pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 100C ΔOI +847（距现价 -2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 99.46 → 收盘 102.34（+2.9%） ｜ 今日高 105.28 ｜ 低 99.46 ｜ 昨收 93.40 → 收盘 102.34（+9.6%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-24，窗口结束前不做对错判定）

Options: P/C成交量 0.83 | OI比 0.53 | ATM IV 134.6% | Skew 1.3pp | Term 0.76 | ExpMove ±5.6%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价薄（Skew 1.3pp）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.83×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±5.6% ｜ 12-24（7D）±11.3% ｜ 12-31（14D）±15.3% ｜ 01-08（22D）±19.4%
   ⇒ IV–VIX Spread: +114.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 17,460,436 | GEX Change vs 上次快照 -1,296,097 | Flip: Primary Flip: 92.53（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 515 / LOW 130 / INVALID 223
结构观察区: Primary Flip 92.53（全链重定价，覆盖 98%）
最近结构参考: Flip 93（现价高于该位 10.6%）
量化视角： 正 Gamma（1746万，无历史分位）｜正 Gamma 减弱（130万）｜现价位于 Flip 上方 10.60%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 93（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 90.0C — Vol 2,447 | 最新价 $18.65 | OI 3110→5802 (ΔOI +2692张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2692张（+86.6% vs前日OI），连续性待观察（方向未知）
12-18 100.0C — Vol 3,985 | 最新价 $4.15 | OI 9755→10602 (ΔOI +847张) | ΔOI/Volume 21.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增847张（+8.7% vs前日OI），连续性待观察（方向未知）
01-15 140.0C — Vol 558 | 最新价 $2.31 | OI 5013→5838 (ΔOI +825张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增825张（+16.5% vs前日OI），值得跟踪（方向未知）
12-18 98.0C — Vol 911 | 最新价 $5.85 | OI 1089→1868 (ΔOI +779张) | ΔOI/Volume 85.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增779张（+71.5% vs前日OI），连续性待观察（方向未知）
12-18 105.0C — Vol 5,436 | 最新价 $1.82 | OI 4013→4736 (ΔOI +723张) | ΔOI/Volume 13.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增723张（+18.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,866 张（Put 0 / Call 5,866），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +3.6k / P +0.2k ｜ Activity MEDIUM △ ｜ 1D
12-24  C +4.0k / P +0.4k ｜ Activity HIGH ｜ 7D
12-31  C +1.6k / P +0.4k ｜ Activity HIGH ｜ 14D
01-08  C +0.3k / P +56 ｜ Activity MEDIUM △ ｜ 22D

📆 12-18 Forward Structure
存量OI: C 204.7k / P 107.5k，今日变化ΔOI: C +3.6k / P +0.2k，平值价格ATM: C $3.00 / P $2.75 ｜ ATM IV 134.6%，净 delta 敞口 263k shares
Top ΔOI: C 100 +847 ｜ C 98 +779
仓位参考: Max Pain 95 ｜ Call Wall 100（-2.3%，弱）（OI 10.6k） ｜ Put Wall 100（-2.3%，弱）（OI 4.1k）
量化解读： 存量 Call 重｜ATM IV 134.6%｜历史 Rank 79%（近端代理）｜IV/RV 1.17×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 263,038 股

📆 12-24 Forward Structure
存量OI: C 27.4k / P 14.2k，今日变化ΔOI: C +4.0k / P +0.4k，平值价格ATM: C $5.93 / P $5.61 ｜ ATM IV 103.3%，净 delta 敞口 218k shares
Top ΔOI: C 95 +723 ｜ C 90 +464 ｜ C 97 +456
仓位参考: Max Pain 91 ｜ Call Wall 110（+7.5%）（OI 4.2k） ｜ Put Wall 100（-2.3%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 103.3%｜历史 Rank 79%（近端代理）｜IV/RV 0.89×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 218,033 股

📆 12-31 Forward Structure
存量OI: C 20.3k / P 11.5k，今日变化ΔOI: C +1.6k / P +0.4k，平值价格ATM: C $8.15 / P $7.49 ｜ ATM IV 101.2%，净 delta 敞口 55k shares
Top ΔOI: C 105 +279 ｜ C 115 +234
仓位参考: Max Pain 95 ｜ Call Wall 105（+2.6%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 101.2%｜历史 Rank 79%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 54,535 股

01-08（MEDIUM △）Top ΔOI: 105C +119 ｜ 110C -85
01-08（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 105（+2.6%）（OI 1.6k）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 134.6% vs 12-24 103.3%（差 +31.3pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/NBIS_evening.json