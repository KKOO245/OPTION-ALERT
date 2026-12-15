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
🔴 **事件差分**: 12-18（3D）ATM IV 139.5% vs 12-24 118.7%（差 +20.8pp），覆盖 PPI 生产者物价 MoM、零售销售 MoM 等
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 86.99 → 收盘 85.57（-1.6%） ｜ 今日高 91.29 ｜ 低 84.10 ｜ 昨收 84.40 → 收盘 85.57（+1.4%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-18，窗口结束前不做对错判定）

Options: P/C成交量 0.86 | OI比 0.56 | ATM IV 139.5% | Skew 6.9pp | Term 0.80 | ExpMove ±10.1%（近端） | Rank 81%
量化视角： IV 历史高位（Rank 81%，期权偏贵）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价显著（Skew 6.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.56）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.86×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.56×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（3D）±10.1% ｜ 12-24（9D）±14.9% ｜ 12-31（16D）±19.0% ｜ 01-08（24D）±22.6%
   ⇒ IV–VIX Spread: +114.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -8,353,110 | GEX Change vs 上次快照 -1,341,965 | Flip: Primary Flip: 92.08（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 502 / LOW 126 / INVALID 196
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 92.08（全链重定价，覆盖 100%）
最近结构参考: Flip 92（现价低于该位 7.1%）
量化视角： 负 Gamma（835万，无历史分位）｜负 Gamma 加深（134万）｜现价位于 Flip 下方 7.07%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 99（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 110.0C — Vol 225 | 最新价 $0.80 | OI 555→3503 (ΔOI +2948张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2948张（+531.2% vs前日OI），连续性待观察（方向未知）
12-24 100.0C — Vol 3,775 | 最新价 $1.98 | OI 323→2694 (ΔOI +2371张) | ΔOI/Volume 62.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2371张（+734.1% vs前日OI），连续性待观察（方向未知）
01-15 130.0C — Vol 216 | 最新价 $1.52 | OI 2888→4752 (ΔOI +1864张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1864张（+64.5% vs前日OI），连续性待观察（方向未知）
01-15 140.0C — Vol 197 | 最新价 $0.77 | OI 3385→5063 (ΔOI +1678张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1678张（+49.6% vs前日OI），连续性待观察（方向未知）
01-15 100.0C — Vol 332 | 最新价 $5.85 | OI 7293→8603 (ΔOI +1310张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1310张（+18.0% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,171 张（Put 0 / Call 10,171），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-24  C N/A / P N/A ｜ Activity N/A ｜ 9D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 16D
01-08  C N/A / P N/A ｜ Activity N/A ｜ 24D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-18 Forward Structure
存量OI: C 194.7k / P 109.6k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $4.10 / P $4.50 ｜ ATM IV 139.5%
仓位参考: Max Pain 99 ｜ Call Wall 90（+5.2%，弱）（OI 3.5k） ｜ Put Wall 80（-6.5%）（OI 9.2k）
量化解读： 存量 Call 重｜ATM IV 139.5%｜历史 Rank 81%（近端代理）｜IV/RV 1.11×（近似）｜期限倒挂（近端 IV > 远月）

12-24（Activity LOW）仓位参考: Max Pain 100 ｜ Put Wall 87（+1.7%，弱）（OI 1.2k）

12-31（Activity LOW）仓位参考: Max Pain 100 ｜ Call Wall 90（+5.2%，弱）（OI 0.4k） ｜ Put Wall 85（-0.7%，弱）（OI 0.7k）

01-08（Activity LOW）仓位参考: Max Pain 95 ｜ Put Wall 90（+5.2%）（OI 1.2k）

📅 事件差分（观察，非因果）: 12-18（3D）ATM IV 139.5% vs 12-24 118.7%（差 +20.8pp）——覆盖 PPI 生产者物价 MoM、零售销售 MoM 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=124 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=124）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/NBIS_evening.json