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


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 375.72 → 收盘 366.18（-2.5%） ｜ 今日高 379.02 ｜ 低 365.65 ｜ 昨收 362.57 → 收盘 366.18（+1.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.56 | OI比 0.77 | ATM IV 56.7% | Skew 3.2pp | Term 0.84 | ExpMove ±2.4%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构倒挂（Term 0.84，近月 IV 高于远月）｜保护溢价中性（Skew 3.2pp）｜存量 Call 偏重（OI比 0.77）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.56×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.77×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-16（1D）±2.4% ｜ 12-18（3D）±0.0% ｜ 12-21（6D）±5.0% ｜ 12-23（8D）±6.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 52,529,532 | GEX Change vs 上次快照 -25,183,084 | Flip: Primary Flip: 355.66（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1214 / LOW 393 / INVALID 1377
结构观察区: Primary Flip 355.66（全链重定价，覆盖 97%）
最近结构参考: Flip 356（现价高于该位 3.0%）
量化视角： 正 Gamma（5253万，无历史分位）｜正 Gamma 减弱（2518万）｜现价位于 Flip 上方 2.96%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 362（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 356（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 130.0P — Vol 1（Yahoo补） | 最新价 $0.01 | OI 5537→58176 (ΔOI +52639张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增52639张（+950.7% vs前日OI），连续性待观察（方向未知）
12-18 200.0P — Vol 917 | 最新价 $0.02 | OI 15431→28088 (ΔOI +12657张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12657张（+82.0% vs前日OI），连续性待观察（方向未知）
12-24 200.0P — Vol 39 | 最新价 $0.03 | OI 312→8791 (ΔOI +8479张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8479张（+2717.6% vs前日OI），连续性待观察（方向未知）
12-18 210.0P — Vol 79 | 最新价 $0.10 | OI 1482→9314 (ΔOI +7832张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7832张（+528.5% vs前日OI），连续性待观察（方向未知）
12-18 620.0C — Vol 6,745（Yahoo补） | 最新价 $0.01 | OI 1569→7170 (ΔOI +5601张) | ΔOI/Volume 83.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5601张（+357.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 87,208 张（Put 81,607 / Call 5,601），跨 2 个期限｜远端彩票/名义（4 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-16  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-21  C N/A / P N/A ｜ Activity N/A ｜ 6D
12-23  C N/A / P N/A ｜ Activity N/A ｜ 8D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-16 Forward Structure
存量OI: C 41.6k / P 32.1k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $5.00 / P $3.65 ｜ ATM IV 56.7%
仓位参考: Max Pain 362 ｜ Call Wall 380（+3.8%）（OI 5.8k） ｜ Put Wall 337.5（-7.8%，弱）（OI 2.8k）
量化解读： 存量 Call 重｜ATM IV 56.7%｜历史 Rank 62%（近端代理）｜IV/RV 0.87×（近似）｜期限倒挂（近端 IV > 远月）

12-18（Activity LOW）仓位参考: Max Pain 350 ｜ Call Wall 400（+9.2%，弱）（OI 22.4k） ｜ Put Wall 350（-4.4%，弱）（OI 16.0k）

12-21（Activity LOW）仓位参考: Max Pain 360 ｜ Call Wall 400（+9.2%，弱）（OI 1.0k） ｜ Put Wall 360（-1.7%，弱）（OI 0.7k）

12-23（Activity LOW）仓位参考: Max Pain 362 ｜ Call Wall 400（+9.2%）（OI 1.3k） ｜ Put Wall 365（-0.3%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/TSLA_evening.json