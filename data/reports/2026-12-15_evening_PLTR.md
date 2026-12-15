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
🟡 **事件差分**: 12-18 ATM IV 70.2% vs 12-24 59.2%（差 +11.1pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 179.81 → 收盘 177.96（-1.0%） ｜ 今日高 182.41 ｜ 低 175.50 ｜ 昨收 175.89 → 收盘 177.96（+1.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.45 | OI比 0.93 | ATM IV 70.2% | Skew 8.0pp | Term 0.76 | ExpMove ±5.2%（近端） | Rank 77%
量化视角： IV 历史高位（Rank 77%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价显著（Skew 8.0pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.45×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（3D）±5.2% ｜ 12-24（9D）±7.3% ｜ 12-31（16D）±9.3% ｜ 01-08（24D）±10.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 49,120,526 | GEX Change vs 上次快照 1,528,338 | Flip: Primary Flip: 166.21（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 445 / LOW 131 / INVALID 152
结构观察区: Primary Flip 166.21（全链重定价，覆盖 99%）
最近结构参考: Flip 166（现价高于该位 7.1%）
量化视角： 正 Gamma（4912万，无历史分位）｜正 Gamma 增强（+153万）｜现价位于 Flip 上方 7.07%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 145（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 166（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 187.5C — Vol 2,743 | 最新价 $1.20 | OI 1195→12392 (ΔOI +11197张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11197张（+937.0% vs前日OI），连续性待观察（方向未知）
12-18 182.5C — Vol 3,190 | 最新价 $2.40 | OI 925→8756 (ΔOI +7831张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7831张（+846.6% vs前日OI），连续性待观察（方向未知）
12-18 185.0C — Vol 6,038 | 最新价 $1.67 | OI 11629→17106 (ΔOI +5477张) | ΔOI/Volume 90.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5477张（+47.1% vs前日OI），连续性待观察（方向未知）
12-18 190.0C — Vol 9,794 | 最新价 $0.79 | OI 11638→16416 (ΔOI +4778张) | ΔOI/Volume 48.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4778张（+41.1% vs前日OI），连续性待观察（方向未知）
12-18 192.5C — Vol 2,880 | 最新价 $0.52 | OI 1299→4786 (ΔOI +3487张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3487张（+268.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 32,770 张（Put 0 / Call 32,770），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-24  C N/A / P N/A ｜ Activity N/A ｜ 9D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 16D
01-08  C N/A / P N/A ｜ Activity N/A ｜ 24D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-18 Forward Structure
存量OI: C 318.6k / P 297.6k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $4.95 / P $4.30 ｜ ATM IV 70.2%
仓位参考: Max Pain 145 ｜ Call Wall 190（+6.8%，弱）（OI 17.2k） ｜ Put Wall 170（-4.5%，弱）（OI 7.6k）
量化解读： 存量两侧均衡｜ATM IV 70.2%｜历史 Rank 77%（近端代理）｜IV/RV 1.29×（近似）｜期限倒挂（近端 IV > 远月）

12-24（Activity LOW）仓位参考: Max Pain 172 ｜ Call Wall 180（+1.1%，弱）（OI 4.8k） ｜ Put Wall 170（-4.5%，弱）（OI 1.3k）

12-31（Activity LOW）仓位参考: Max Pain 175 ｜ Call Wall 190（+6.8%，弱）（OI 1.4k） ｜ Put Wall 170（-4.5%，弱）（OI 1.3k）

01-08（Activity LOW）仓位参考: Max Pain 175 ｜ Call Wall 180（+1.1%）（OI 2.5k） ｜ Put Wall 180（+1.1%，弱）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-18（3D）ATM IV 70.2% vs 12-24 59.2%（差 +11.1pp）——覆盖 PPI 生产者物价 MoM、零售销售 MoM 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/PLTR_evening.json