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


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 637.43 → 收盘 626.53（-1.7%） ｜ 今日高 639.23 ｜ 低 626.34 ｜ 昨收 631.80 → 收盘 626.53（-0.8%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-18，窗口结束前不做对错判定）

Options: P/C成交量 1.16 | OI比 1.38 | ATM IV 44.6% | Skew -4.2pp | Term 0.65 | ExpMove ±1.5%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.65，近月 IV 高于远月）｜Put 保护异常便宜（Skew -4.2pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 1.16）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.16×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.38×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 9% ｜ P/C OI(近端) 27%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 9%）｜近端持仓结构中性（P/C OI 分位 27%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-16（1D）±1.5% ｜ 12-17（2D）±2.2% ｜ 12-18（3D）±2.7% ｜ 12-21（6D）±3.2%
   ⇒ IV–VIX Spread: +19.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -860,853,503 | GEX Change vs 上次快照 -117,113,151 | Flip: Primary Flip: 650.28（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 2764 / LOW 757 / INVALID 2889
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 650.28（全链重定价，覆盖 90%）
最近结构参考: Flip 650（现价低于该位 3.7%）
量化视角： 负 Gamma（8.61亿，历史分位偏负区，比 91% 的交易日更负）｜负 Gamma 加深（1.17亿）｜现价位于 Flip 下方 3.65%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 639（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 650（全链重定价，覆盖 90%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 634.0P — Vol 6,524 | 最新价 $9.59 | OI 1342→15684 (ΔOI +14342张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14342张（+1068.7% vs前日OI），连续性待观察（方向未知）
12-18 390.0P — Vol 2 | 最新价 $0.02 | OI 2126→15825 (ΔOI +13699张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13699张（+644.4% vs前日OI），连续性待观察（方向未知）
01-15 675.0C — Vol 3,890 | 最新价 $4.85 | OI 12712→23064 (ΔOI +10352张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10352张（+81.4% vs前日OI），连续性待观察（方向未知）
12-24 635.0P — Vol 1,007 | 最新价 $13.55 | OI 2321→12097 (ΔOI +9776张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9776张（+421.2% vs前日OI），连续性待观察（方向未知）
12-18 530.0P — Vol 1,317 | 最新价 $0.12 | OI 44114→52332 (ΔOI +8218张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增8218张（+18.6% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 56,387 张（Put 46,035 / Call 10,352），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $27M，买/卖方向不可观测）｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-16  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-17  C N/A / P N/A ｜ Activity N/A ｜ 2D
12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-21  C N/A / P N/A ｜ Activity N/A ｜ 6D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-16 Forward Structure
存量OI: C 54.1k / P 86.3k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $4.83 / P $4.48 ｜ ATM IV 35.5%
仓位参考: Max Pain 643 ｜ Call Wall 645（+2.9%，弱）（OI 2.0k） ｜ Put Wall 616（-1.7%，弱）（OI 3.4k）
量化解读： 存量 Put 重｜ATM IV 35.5%｜历史 Rank 96%（近端代理）｜IV/RV 1.04×（近似）｜期限倒挂（近端 IV > 远月）

12-17（Activity LOW）仓位参考: Max Pain 643 ｜ Call Wall 642（+2.5%，弱）（OI 2.1k） ｜ Put Wall 615（-1.8%，弱）（OI 2.1k）

12-18（Activity LOW）仓位参考: Max Pain 650 ｜ Put Wall 610（-2.6%，弱）（OI 65.2k）

12-21（Activity LOW）仓位参考: Max Pain 653 ｜ Call Wall 630（+0.6%，弱）（OI 1.1k） ｜ Put Wall 630（+0.6%，弱）（OI 1.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=124 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=124）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/QQQ_evening.json