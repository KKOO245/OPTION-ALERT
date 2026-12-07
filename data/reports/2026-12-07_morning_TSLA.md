# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $723.28 ｜ QQQ $646.93
VIX 22.86 ↑5.5%（5D +4.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-07

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🔵 **期限 OI 集中**: 12-11 140P ΔOI +65,554 占该期限总 OI 20.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 410.65 → 今开 370.61（-9.8%） | 较昨收变动（含盘初走势） ｜ 今日高 371.60 ｜ 低 357.70

Options: P/C成交量 1.10 | OI比 0.92 | ATM IV 101.2% | Skew 10.9pp | Term 0.54 | ExpMove ±4.7%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.54，近月 IV 高于远月）｜保护溢价显著（Skew 10.9pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.10×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.92×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-09（2D）±4.7% ｜ 12-11（4D）±5.9% ｜ 12-14（7D）±6.6% ｜ 12-16（9D）±7.4%
   ⇒ IV–VIX Spread: +78.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -33,891,182 | GEX Change vs 上次快照 -73,800,217 | Flip: Primary Flip: 375.88（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1252 / LOW 270 / INVALID 1284
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 375.88（全链重定价，覆盖 100%）
最近结构参考: Flip 376（现价低于该位 3.8%）
量化视角： 负 Gamma（3389万，无历史分位）｜由正转负（7380万）｜现价位于 Flip 下方 3.76%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 412（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 376（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 140.0P — Vol 66,476 | 最新价 $0.01 | OI 5974→71528 (ΔOI +65554张) | ΔOI/Volume 98.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增65554张（+1097.3% vs前日OI），连续性待观察（方向未知）
12-11 250.0P — Vol 15,194 | 最新价 $0.09 | OI 617→13545 (ΔOI +12928张) | ΔOI/Volume 85.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12928张（+2095.3% vs前日OI），连续性待观察（方向未知）
12-11 235.0P — Vol 14,788 | 最新价 $0.09 | OI 199→11495 (ΔOI +11296张) | ΔOI/Volume 76.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11296张（+5676.4% vs前日OI），连续性待观察（方向未知）
12-11 287.5P — Vol 8,802 | 最新价 $0.10 | OI 131→8844 (ΔOI +8713张) | ΔOI/Volume 99.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8713张（+6651.1% vs前日OI），连续性待观察（方向未知）
12-11 240.0P — Vol 6,416 | 最新价 $0.07 | OI 8690→14071 (ΔOI +5381张) | ΔOI/Volume 83.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5381张（+61.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 103,872 张（Put 103,872 / Call 0），跨 1 个期限｜远端彩票/名义（5 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 52.1k / P 48.2k，今日成交量: C 136.8k / P 150.6k，平值价格ATM: C $3.92 / P $3.97 ｜ ATM IV 101.2%，预期波动 ±2.2%，Max Pain 412
Top ΔOI: P 255 +2,566 ｜ P 400 +2,080 ｜ P 410 +2,063

📆 Forward Expiration Structure

12-09  C +5.8k / P +7.4k ｜ Activity HIGH ｜ 2D
12-11  C +30.2k / P +134.3k ｜ Activity HIGH ｜ 4D
12-14  C +3.2k / P +0.5k ｜ Activity HIGH ｜ 7D
12-16  C +2.1k / P +0.6k ｜ Activity HIGH ｜ 9D

📆 12-09 Forward Structure
存量OI: C 21.3k / P 19.2k，今日变化ΔOI: C +5.8k / P +7.4k，平值价格ATM: C $8.68 / P $8.30 ｜ ATM IV 74.0%，净 delta 敞口 -421k shares
Top ΔOI: P 335 +1,506 ｜ P 402 +798
仓位参考: Max Pain 415 ｜ Put Wall 335（-7.4%，弱）（OI 1.5k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 74.0%｜历史 Rank 96%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 420,558 股

📆 12-11 Forward Structure
存量OI: C 101.0k / P 227.3k，今日变化ΔOI: C +30.2k / P +134.3k，平值价格ATM: C $10.90 / P $10.49 ｜ ATM IV 69.1%，净 delta 敞口 -537k shares
Top ΔOI: P 140 +65,554 ｜ P 250 +12,928 ｜ P 235 +11,296
仓位参考: Max Pain 400
量化解读： 存量 Put 重｜ATM IV 69.1%｜历史 Rank 96%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 537,135 股

📆 12-14 Forward Structure
存量OI: C 5.9k / P 3.1k，今日变化ΔOI: C +3.2k / P +0.5k，平值价格ATM: C $13.65 / P $10.35 ｜ ATM IV 58.2%，净 delta 敞口 -9k shares
仓位参考: Max Pain 410 ｜ Put Wall 375（+3.7%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 58.2%｜历史 Rank 96%（近端代理）｜IV/RV 0.85×（近似）｜净 delta 敞口 负 9,378 股

📆 12-16 Forward Structure
存量OI: C 4.4k / P 1.7k，今日变化ΔOI: C +2.1k / P +0.6k，平值价格ATM: C $14.45 / P $12.45 ｜ ATM IV 59.4%，净 delta 敞口 -33k shares
仓位参考: Max Pain 418 ｜ Put Wall 390（+7.8%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 59.4%｜历史 Rank 96%（近端代理）｜IV/RV 0.87×（近似）｜净 delta 敞口 负 32,814 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/TSLA_morning.json