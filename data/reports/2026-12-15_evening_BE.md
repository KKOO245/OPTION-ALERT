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
🔴 **事件差分**: 12-18（3D）ATM IV 110.9% vs 12-24 95.1%（差 +15.8pp），覆盖 PPI 生产者物价 MoM、零售销售 MoM 等
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 178.19 → 收盘 178.16（-0.0%） ｜ 今日高 184.55 ｜ 低 177.22 ｜ 昨收 176.65 → 收盘 178.16（+0.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.57 | OI比 0.94 | ATM IV 110.9% | Skew 8.8pp | Term 0.79 | ExpMove ±8.0%（近端） | Rank 67%
量化视角： IV 中性（Rank 67%）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价显著（Skew 8.8pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.57×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.94×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（3D）±8.0% ｜ 12-24（9D）±12.2% ｜ 12-31（16D）±15.0% ｜ 01-08（24D）±18.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -6,627,843 | GEX Change vs 上次快照 -262,524 | Flip: Primary Flip: 189.30（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 551 / LOW 152 / INVALID 213
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 189.30（全链重定价，覆盖 100%）
最近结构参考: Flip 189（现价低于该位 5.9%）
量化视角： 负 Gamma（663万，无历史分位）｜负 Gamma 加深（26万）｜现价位于 Flip 下方 5.88%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 195（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 189（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 140.0C — Vol 90 | 最新价 $39.79 | OI 704→1992 (ΔOI +1288张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1288张（+182.9% vs前日OI），连续性待观察（方向未知）
12-24 220.0C — Vol 1,197 | 最新价 $1.35 | OI 826→1752 (ΔOI +926张) | ΔOI/Volume 77.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增926张（+112.1% vs前日OI），连续性待观察（方向未知）
12-18 200.0C — Vol 4,380 | 最新价 $1.79 | OI 5761→6566 (ΔOI +805张) | ΔOI/Volume 18.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增805张（+14.0% vs前日OI），连续性待观察（方向未知）
12-18 195.0C — Vol 1,455 | 最新价 $2.65 | OI 1055→1692 (ΔOI +637张) | ΔOI/Volume 43.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增637张（+60.4% vs前日OI），连续性待观察（方向未知）
01-15 210.0C — Vol 233 | 最新价 $8.00 | OI 2486→3001 (ΔOI +515张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增515张（+20.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,171 张（Put 0 / Call 4,171），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-24  C N/A / P N/A ｜ Activity N/A ｜ 9D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 16D
01-08  C N/A / P N/A ｜ Activity N/A ｜ 24D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-18 Forward Structure
存量OI: C 96.7k / P 90.7k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $7.55 / P $6.71 ｜ ATM IV 110.9%
仓位参考: Max Pain 195 ｜ Call Wall 180（+1.0%，弱）（OI 2.4k） ｜ Put Wall 175（-1.8%，弱）（OI 4.8k）
量化解读： 存量两侧均衡｜ATM IV 110.9%｜历史 Rank 67%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）

12-24（Activity LOW）仓位参考: Max Pain 180 ｜ Call Wall 180（+1.0%，弱）（OI 0.5k） ｜ Put Wall 180（+1.0%，弱）（OI 0.9k）

12-31（Activity LOW）仓位参考: Max Pain 190 ｜ Call Wall 190（+6.6%，弱）（OI 0.5k） ｜ Put Wall 175（-1.8%，弱）（OI 0.9k）

01-08（Activity LOW）仓位参考: Max Pain 195 ｜ Call Wall 185（+3.8%，弱）（OI 0.3k） ｜ Put Wall 190（+6.6%）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-18（3D）ATM IV 110.9% vs 12-24 95.1%（差 +15.8pp）——覆盖 PPI 生产者物价 MoM、零售销售 MoM 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/BE_evening.json