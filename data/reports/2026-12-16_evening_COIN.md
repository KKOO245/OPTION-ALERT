# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **事件差分**: 12-18 ATM IV 97.3% vs 12-24 84.6%（差 +12.7pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-18 84P ΔOI +996（距现价 -3.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 93.95 → 收盘 86.57（-7.9%） ｜ 今日高 89.29 ｜ 低 84.70 ｜ 昨收 90.30 → 收盘 86.57（-4.1%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-21，窗口结束前不做对错判定）

Options: P/C成交量 0.31 | OI比 0.38 | ATM IV 97.3% | Skew 4.8pp | Term 0.86 | ExpMove ±5.7%（近端） | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构倒挂（Term 0.86，近月 IV 高于远月）｜保护溢价中性（Skew 4.8pp）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.31×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±5.7% ｜ 12-24（8D）±9.9% ｜ 12-31（15D）±13.3% ｜ 01-08（23D）±17.9%
   ⇒ IV–VIX Spread: +73.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -12,888,096 | GEX Change vs 上次快照 -673,552 | Flip: Primary Flip: 92.83（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 377 / LOW 250 / INVALID 373
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 92.83（全链重定价，覆盖 99%）
最近结构参考: Flip 93（现价低于该位 6.7%）
量化视角： 负 Gamma（1289万，无历史分位）｜负 Gamma 加深（67万）｜现价位于 Flip 下方 6.75%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 101（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 93（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 110.0C — Vol 1,850 | 最新价 $0.05 | OI 5354→11242 (ΔOI +5888张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5888张（+110.0% vs前日OI），连续性待观察（方向未知）
12-18 65.0P — Vol 55 | 最新价 $0.04 | OI 574→3120 (ΔOI +2546张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2546张（+443.6% vs前日OI），连续性待观察（方向未知）
01-15 60.0P — Vol 28 | 最新价 $0.65 | OI 757→1431 (ΔOI +674张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增674张（+89.0% vs前日OI），连续性待观察（方向未知）
01-15 165.0C — Vol 903 | 最新价 $0.10 | OI 3941→4544 (ΔOI +603张) | ΔOI/Volume 66.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增603张（+15.3% vs前日OI），连续性待观察（方向未知）
12-18 115.0C — Vol 393 | 最新价 $0.02 | OI 1539→2042 (ΔOI +503张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增503张（+32.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,214 张（Put 3,220 / Call 6,994），跨 2 个期限｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +1.8k / P -2.4k ｜ Activity MEDIUM △ ｜ 2D
12-24  C +1.5k / P +0.8k ｜ Activity HIGH ｜ 8D
12-31  C +0.9k / P +88 ｜ Activity HIGH ｜ 15D
01-08  C +0.2k / P +0.6k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 199.9k / P 75.2k，今日变化ΔOI: C +1.8k / P -2.4k，平值价格ATM: C $2.27 / P $2.65 ｜ ATM IV 97.3%，净 delta 敞口 406k shares
Top ΔOI: P 115 -2,386 ｜ P 120 -1,458 ｜ P 84 +996
仓位参考: Max Pain 101 ｜ Put Wall 80（-7.6%，弱）（OI 5.0k）
量化解读： 存量 Call 重｜ATM IV 97.3%｜历史 Rank 85%（近端代理）｜IV/RV 1.27×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 405,523 股

📆 12-24 Forward Structure
存量OI: C 13.3k / P 11.0k，今日变化ΔOI: C +1.5k / P +0.8k，平值价格ATM: C $4.20 / P $4.34 ｜ ATM IV 84.6%，净 delta 敞口 -3k shares
Top ΔOI: P 94 +184
仓位参考: Max Pain 99 ｜ Call Wall 95（+9.7%，弱）（OI 0.5k） ｜ Put Wall 90（+4.0%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 84.6%｜历史 Rank 85%（近端代理）｜IV/RV 1.10×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,894 股

📆 12-31 Forward Structure
存量OI: C 9.6k / P 9.2k，今日变化ΔOI: C +0.9k / P +88，平值价格ATM: C $5.65 / P $5.85 ｜ ATM IV 78.7%，净 delta 敞口 21k shares
Top ΔOI: P 90 -147 ｜ C 93 +134
仓位参考: Max Pain 100 ｜ Call Wall 95（+9.7%，弱）（OI 0.5k） ｜ Put Wall 80（-7.6%，弱）（OI 1.0k）
量化解读： 存量两侧均衡｜ATM IV 78.7%｜历史 Rank 85%（近端代理）｜IV/RV 1.03×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 20,595 股

📆 01-08 Forward Structure
存量OI: C 4.3k / P 6.4k，今日变化ΔOI: C +0.2k / P +0.6k，平值价格ATM: C $9.25 / P $6.20 ｜ ATM IV 82.9%，净 delta 敞口 -2k shares
Top ΔOI: P 85 +87 ｜ C 90 +82
仓位参考: Max Pain 95 ｜ Call Wall 95（+9.7%）（OI 1.3k） ｜ Put Wall 90（+4.0%，弱）（OI 0.4k）
量化解读： 存量 Put 重｜ATM IV 82.9%｜历史 Rank 85%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 负 2,160 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 97.3% vs 12-24 84.6%（差 +12.7pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/COIN_evening.json