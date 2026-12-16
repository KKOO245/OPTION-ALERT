# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **事件差分**: 12-18（2D）ATM IV 122.7% vs 12-24 95.3%（差 +27.3pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）


## NNE---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 6.86 → 收盘 6.48（-5.5%） ｜ 今日高 6.77 ｜ 低 6.31 ｜ 昨收 6.56 → 收盘 6.48（-1.2%）
Target 等待验证: 3D_mdd >= 0.03（3D） — PENDING（评估日 ≈ 2026-12-21，窗口结束前不做对错判定）

Options: P/C成交量 1.11 | OI比 0.48 | ATM IV 122.7% | Skew -72.1pp | Term 0.77 | ExpMove ±8.2%（近端） | Rank 73%
量化视角： IV 中性（Rank 73%）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜Put 保护异常便宜（Skew -72.1pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.48）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.11×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.48×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±8.2% ｜ 12-24（8D）±11.6%
   ⇒ IV–VIX Spread: +98.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 137 / LOW 118 / INVALID 26
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 10（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 8.5C — Vol 72 | 最新价 $0.01 | OI 187→244 (ΔOI +57张) | ΔOI/Volume 79.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增57张（+30.5% vs前日OI），连续性待观察（方向未知）
12-31 8.5C — Vol 11 | 最新价 $0.17 | OI 30→36 (ΔOI +6张) | ΔOI/Volume 54.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6张（+20.0% vs前日OI），连续性待观察（方向未知）
01-15 11.0C — Vol 2 | 最新价 $0.05 | OI 174→176 (ΔOI +2张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增2张（+1.1% vs前日OI），值得跟踪（方向未知）
01-15 6.0P — Vol 135 | 最新价 $0.46 | OI 14→16 (ΔOI +2张) | ΔOI/Volume 1.5% | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增仓仅占量1.5%，以日内换手为主
12-24 10.0P — Vol 1 | 最新价 $2.89 | OI 20→21 (ΔOI +1张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1张（+5.0% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 68 张（Put 3 / Call 65），跨 4 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +45 / P -93 ｜ Activity HIGH ｜ 2D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 8D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 15D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 23D

📆 12-18 Forward Structure
存量OI: C 2.2k / P 1.0k，今日变化ΔOI: C +45 / P -93，平值价格ATM: C $0.22 / P $0.31 ｜ ATM IV 122.7%，净 delta 敞口 9k shares
仓位参考: Max Pain 10
量化解读： 存量 Call 重｜ATM IV 122.7%｜历史 Rank 73%（近端代理）｜IV/RV 1.44×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 8,628 股

12-24（Activity LOW）仓位参考: Max Pain 11

12-31（Activity LOW）仓位参考: Max Pain 10 ｜ Put Wall 6.5（+0.3%）（OI 77）

01-08（Activity LOW）仓位参考: Max Pain 9 ｜ Put Wall 7（+8.0%，弱）（OI 5）

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 122.7% vs 12-24 95.3%（差 +27.3pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup C v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_mdd >= 0.03 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/NNE_evening.json