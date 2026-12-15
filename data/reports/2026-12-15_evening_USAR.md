# 期权晚报 2026-12-15（快照 16:40 ET）

📊 市场环境

SPY $688.57 ｜ QQQ $626.53
VIX 25.40 ↑3.2%（5D +16.4%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 22.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-15 21:40） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-15 08:30　【高】PPI 生产者物价 MoM　预测 -0.2 ｜ 实际 -0.1 ｜ 前值 0.1　✅ 今日已公布
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 待公布 ｜ 前值 0.2
- 周四 12-17 08:30　【高】新屋开工　预测 1.253 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.315 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## USAR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 5.26 → 收盘 4.69（-10.8%） ｜ 今日高 5.34 ｜ 低 4.64 ｜ 昨收 5.41 → 收盘 4.69（-13.3%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-22，窗口结束前不做对错判定）

Options: P/C成交量 0.97 | OI比 0.55 | ATM IV 140.4% | Skew 10.1pp | Term 0.87 | ExpMove ±10.4% | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜保护溢价显著（Skew 10.1pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.55）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.97×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.55×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ⇒ IV–VIX Spread: +115.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 870,384 | GEX Change vs 上次快照 -2,008,998 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 129 / LOW 115 / INVALID 144
结构观察区: NO_CROSS
量化视角： 正 Gamma（87万，无历史分位）｜正 Gamma 减弱（201万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 9.0C — Vol 20 | 最新价 $0.02 | OI 692→722 (ΔOI +30张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增30张（量数据缺失），以日内换手为主
01-15 38.0P — Vol 1 | 最新价 $16.50 | OI 0→17 (ΔOI +17张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增17张（量数据缺失），以日内换手为主
12-31 9.0P — Vol 5 | 最新价 $3.73 | OI 23→29 (ΔOI +6张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增6张（+26.1% vs前日OI），值得跟踪（方向未知）
12-31 13.0C — Vol 4 | 最新价 $0.01 | OI 66→70 (ΔOI +4张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增4张（+6.1% vs前日OI），值得跟踪（方向未知）
01-15 36.0P — Vol 1 | 最新价 $14.85 | OI 0→4 (ΔOI +4张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增4张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 61 张（Put 27 / Call 34），跨 3 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/USAR_evening.json