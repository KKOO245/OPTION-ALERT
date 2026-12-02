# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $739.01 ｜ QQQ $664.08
VIX 18.99 ↓1.4%（5D -32.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 33.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-02

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **事件差分**: 12-04 ATM IV 105.4% vs 12-11 92.5%（差 +13.0pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 86C ΔOI +3,674（距现价 +1.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 85.39 → 今开 83.63（-2.1%） | 较昨收变动（含盘初走势） ｜ 今日高 86.36 ｜ 低 82.98

Options: P/C成交量 0.91 | OI比 0.60 | ATM IV 105.4% | Skew 4.8pp | Term 0.80 | ExpMove ±6.7%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价中性（Skew 4.8pp）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.91×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±6.7% ｜ 12-11（9D）±11.8% ｜ 12-18（16D）±15.1% ｜ 12-24（22D）±17.3%
   ⇒ IV–VIX Spread: +86.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 74,089,781 | GEX Change vs 上次快照 1,256,517 | Flip: Primary Flip: 77.40（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 448 / LOW 216 / INVALID 280
结构观察区: Primary Flip 77.40（全链重定价，覆盖 100%）
Call Wall 85（弱结构｜现价低于该位 0.2%）
最近结构参考: Call Wall 85（现价低于该位 0.2%）
量化视角： 正 Gamma（7409万，无历史分位）｜正 Gamma 增强（+126万）｜现价位于 Flip 上方 9.64%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 82（MaxPain，仅结算参考）；上方 85（Call Wall，弱结构）。
• Gamma 区域：切换参考 77（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 88.0C — Vol 8,675 | 最新价 $5.69 | OI 376→8437 (ΔOI +8061张) | ΔOI/Volume 92.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8061张（+2143.9% vs前日OI），连续性待观察（方向未知）
12-04 70.0P — Vol 4,387 | 最新价 $0.18 | OI 12026→16653 (ΔOI +4627张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4627张（+38.5% vs前日OI），连续性待观察（方向未知）
12-11 47.5P — Vol 4,419 | 最新价 $0.11 | OI 1→4420 (ΔOI +4419张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4419张（+441900.0% vs前日OI），连续性待观察（方向未知）
12-04 75.0C — Vol 4,770 | 最新价 $10.81 | OI 786→4494 (ΔOI +3708张) | ΔOI/Volume 77.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3708张（+471.8% vs前日OI），连续性待观察（方向未知）
12-11 86.0C — Vol 4,535 | 最新价 $5.10 | OI 208→3882 (ΔOI +3674张) | ΔOI/Volume 81.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3674张（+1766.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,489 张（Put 9,046 / Call 15,443），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +16.5k / P +17.4k ｜ Activity MEDIUM △ ｜ 2D
12-11  C +9.2k / P +13.4k ｜ Activity HIGH ｜ 9D
12-18  C +10.5k / P +1.5k ｜ Activity MEDIUM △ ｜ 16D
12-24  C +0.2k / P +2.3k ｜ Activity MEDIUM △ ｜ 22D

📆 12-04 Forward Structure
存量OI: C 300.0k / P 178.6k，今日变化ΔOI: C +16.5k / P +17.4k，平值价格ATM: C $2.71 / P $2.95 ｜ ATM IV 105.4%，净 delta 敞口 61k shares
Top ΔOI: P 70 +4,627 ｜ C 75 +3,708 ｜ P 77 +3,517
仓位参考: Max Pain 82 ｜ Call Wall 90（+6.1%，弱）（OI 41.3k） ｜ Put Wall 77（-9.3%，弱）（OI 12.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 105.4%｜历史 Rank 83%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 61,217 股

📆 12-11 Forward Structure
存量OI: C 32.4k / P 75.1k，今日变化ΔOI: C +9.2k / P +13.4k，平值价格ATM: C $5.10 / P $4.95 ｜ ATM IV 92.5%，净 delta 敞口 158k shares
Top ΔOI: C 86 +3,674 ｜ P 85 +1,730
仓位参考: Max Pain 85 ｜ Call Wall 86（+1.3%，弱）（OI 3.9k） ｜ Put Wall 80（-5.7%，弱）（OI 4.0k）
量化解读： 存量 Put 重｜ATM IV 92.5%｜历史 Rank 83%（近端代理）｜IV/RV 1.16×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 157,510 股

12-18（MEDIUM △）Top ΔOI: 88C +8,061
12-18（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 85（+0.2%，弱）（OI 9.8k） ｜ Put Wall 77（-9.3%，弱）（OI 13.4k）

12-24（MEDIUM △）Top ΔOI: 65P +520
12-24（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 90（+6.1%，弱）（OI 0.5k） ｜ Put Wall 90（+6.1%，弱）（OI 1.4k）

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 105.4% vs 12-11 92.5%（差 +13.0pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/MSTR_morning.json