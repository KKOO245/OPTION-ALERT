# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.07 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **事件差分**: 12-18 ATM IV 97.8% vs 12-24 84.9%（差 +12.9pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-31 90P ΔOI -147（距现价 +1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 90.30 → 今开 93.95（+4.0%） | 较昨收变动（含盘初走势） ｜ 今日高 94.40 ｜ 低 88.85

Options: P/C成交量 1.07 | OI比 0.38 | ATM IV 97.8% | Skew 8.2pp | Term 0.81 | ExpMove ±7.3%（近端） | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价显著（Skew 8.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.07×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±7.3% ｜ 12-24（8D）±10.1% ｜ 12-31（15D）±13.3% ｜ 01-08（23D）±16.9%
   ⇒ IV–VIX Spread: +73.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -12,214,544 | GEX Change vs 上次快照 -2,115,406 | Flip: Primary Flip: 94.11（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 367 / LOW 256 / INVALID 377
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 94.11（全链重定价，覆盖 97%）
最近结构参考: Flip 94（现价低于该位 5.6%）
量化视角： 负 Gamma（1221万，无历史分位）｜负 Gamma 加深（212万）｜现价位于 Flip 下方 5.64%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 101（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 94（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 84.0P — Vol 1,065 | 最新价 $0.87 | OI 145→1141 (ΔOI +996张) | ΔOI/Volume 93.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增996张（+686.9% vs前日OI），连续性待观察（方向未知）
12-18 88.0P — Vol 1,327 | 最新价 $1.90 | OI 236→1190 (ΔOI +954张) | ΔOI/Volume 71.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增954张（+404.2% vs前日OI），连续性待观察（方向未知）
12-18 100.0C — Vol 2,393 | 最新价 $0.41 | OI 3936→4718 (ΔOI +782张) | ΔOI/Volume 32.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增782张（+19.9% vs前日OI），连续性待观察（方向未知）
01-15 50.0P — Vol 1,020 | 最新价 $0.23 | OI 2204→2981 (ΔOI +777张) | ΔOI/Volume 76.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增777张（+35.2% vs前日OI），连续性待观察（方向未知）
01-15 165.0C — Vol 903 | 最新价 $0.10 | OI 4544→5203 (ΔOI +659张) | ΔOI/Volume 73.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增659张（+14.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,168 张（Put 2,727 / Call 1,441），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +1.8k / P -2.4k ｜ Activity MEDIUM △ ｜ 2D
12-24  C +1.5k / P +0.8k ｜ Activity HIGH ｜ 8D
12-31  C +0.9k / P +88 ｜ Activity HIGH ｜ 15D
01-08  C +0.2k / P +0.6k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 199.9k / P 75.2k，今日变化ΔOI: C +1.8k / P -2.4k，平值价格ATM: C $3.99 / P $2.46 ｜ ATM IV 97.8%，净 delta 敞口 490k shares
Top ΔOI: P 115 -2,386 ｜ P 120 -1,458 ｜ P 84 +996
仓位参考: Max Pain 101 ｜ Put Wall 80（-9.9%，弱）（OI 5.0k）
量化解读： 存量 Call 重｜ATM IV 97.8%｜历史 Rank 85%（近端代理）｜IV/RV 1.28×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 489,557 股

📆 12-24 Forward Structure
存量OI: C 13.3k / P 11.0k，今日变化ΔOI: C +1.5k / P +0.8k，平值价格ATM: C $5.35 / P $3.63 ｜ ATM IV 84.9%，净 delta 敞口 18k shares
Top ΔOI: P 94 +184
仓位参考: Max Pain 99 ｜ Call Wall 95（+7.0%，弱）（OI 0.5k） ｜ Put Wall 90（+1.4%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 84.9%｜历史 Rank 85%（近端代理）｜IV/RV 1.11×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 17,618 股

📆 12-31 Forward Structure
存量OI: C 9.6k / P 9.2k，今日变化ΔOI: C +0.9k / P +88，平值价格ATM: C $7.00 / P $4.82 ｜ ATM IV 78.4%，净 delta 敞口 28k shares
Top ΔOI: P 90 -147 ｜ C 93 +134
仓位参考: Max Pain 100 ｜ Call Wall 95（+7.0%，弱）（OI 0.5k） ｜ Put Wall 80（-9.9%，弱）（OI 1.0k）
量化解读： 存量两侧均衡｜ATM IV 78.4%｜历史 Rank 85%（近端代理）｜IV/RV 1.02×（近似）｜净 delta 敞口 正 28,370 股

📆 01-08 Forward Structure
存量OI: C 4.3k / P 6.4k，今日变化ΔOI: C +0.2k / P +0.6k，平值价格ATM: C $8.31 / P $6.70 ｜ ATM IV 78.9%，净 delta 敞口 576 shares
Top ΔOI: P 85 +87 ｜ C 90 +82
仓位参考: Max Pain 95 ｜ Call Wall 95（+7.0%）（OI 1.3k） ｜ Put Wall 90（+1.4%，弱）（OI 0.4k）
量化解读： 存量 Put 重｜ATM IV 78.9%｜历史 Rank 85%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 576 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 97.8% vs 12-24 84.9%（差 +12.9pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/COIN_morning.json