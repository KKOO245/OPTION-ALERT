# 期权晚报 2026-12-09（快照 16:40 ET）

📊 市场环境

SPY $724.75 ｜ QQQ $653.69
VIX 20.73 ↓5.0%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-11 360P ΔOI +7,922（距现价 +3.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 390C ΔOI +18,516 占该期限总 OI 40.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 359.58 → 收盘 349.02（-2.9%） ｜ 今日高 361.20 ｜ 低 348.17 ｜ 昨收 364.70 → 收盘 349.02（-4.3%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-14，窗口结束前不做对错判定）

Options: P/C成交量 0.67 | OI比 0.84 | ATM IV 47.5% | Skew 4.9pp | Term 1.25 | ExpMove ±0.0%（近端） | Rank 33%
量化视角： IV 中性（Rank 33%）｜期限结构正常偏陡（Term 1.25）｜保护溢价中性（Skew 4.9pp）｜存量 Call 偏重（OI比 0.84）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.67×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.84×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（2D）±0.0% ｜ 12-14（5D）±4.8% ｜ 12-16（7D）±6.0% ｜ 12-18（9D）±0.0%
   ⇒ IV–VIX Spread: +26.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -42,360,067 | GEX Change vs 上次快照 -43,195,013 | Flip: Primary Flip: 359.27（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 1169 / LOW 381 / INVALID 1492
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 359.27（全链重定价，覆盖 94%）
最近结构参考: Flip 359（现价低于该位 2.9%）
量化视角： 负 Gamma（4236万，无历史分位）｜由正转负（4320万）｜现价位于 Flip 下方 2.85%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 365（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 359（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-14 390.0C — Vol 38,933 | 最新价 $1.85 | OI 51→18286 (ΔOI +18235张) | ΔOI/Volume 46.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18235张（+35754.9% vs前日OI），连续性待观察（方向未知）
12-11 375.0C — Vol 15,897 | 最新价 $4.01 | OI 275→4922 (ΔOI +4647张) | ΔOI/Volume 29.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4647张（+1689.8% vs前日OI），连续性待观察（方向未知）
12-11 380.0C — Vol 10,002 | 最新价 $2.69 | OI 1210→5511 (ΔOI +4301张) | ΔOI/Volume 43.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4301张（+355.4% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 27,183 张（Put 0 / Call 27,183），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +49.5k / P +36.3k ｜ Activity HIGH ｜ 2D
12-14  C +30.5k / P +6.0k ｜ Activity HIGH ｜ 5D（新行权价 C 3 / P 28）
12-16  C +3.7k / P +3.0k ｜ Activity HIGH ｜ 7D（新行权价 C 1 / P 3）
12-18  C +12.3k / P -8.3k ｜ Activity HIGH ｜ 9D

📆 12-11 Forward Structure
存量OI: C 150.4k / P 263.6k，今日变化ΔOI: C +49.5k / P +36.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 54.2%，净 delta 敞口 -573k shares
Top ΔOI: P 360 +7,922 ｜ C 380 +7,305 ｜ P 372 +5,475
仓位参考: Max Pain 372 ｜ Call Wall 380（+8.9%，弱）（OI 8.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 54.2%｜历史 Rank 33%（近端代理）｜IV/RV 0.78×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 573,462 股

📆 12-14 Forward Structure
存量OI: C 36.3k / P 9.1k，今日变化ΔOI: C +30.5k / P +6.0k（新行权价 C 3 / P 28），平值价格ATM: C $8.10 / P $8.53 ｜ ATM IV 50.8%，净 delta 敞口 -15k shares
Top ΔOI: C 390 +18,516 ｜ C 400 +3,403
仓位参考: Max Pain 370 ｜ Put Wall 350（+0.3%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 50.8%｜历史 Rank 33%（近端代理）｜IV/RV 0.73×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 14,987 股

📆 12-16 Forward Structure
存量OI: C 8.1k / P 4.6k，今日变化ΔOI: C +3.7k / P +3.0k（新行权价 C 1 / P 3），平值价格ATM: C $10.10 / P $10.81 ｜ ATM IV 54.5%，净 delta 敞口 -123k shares
Top ΔOI: P 397 +549 ｜ P 400 +520
仓位参考: Max Pain 390 ｜ Call Wall 365（+4.6%，弱）（OI 0.4k） ｜ Put Wall 365（+4.6%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 54.5%｜历史 Rank 33%（近端代理）｜IV/RV 0.78×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 123,459 股

📆 12-18 Forward Structure
存量OI: C 495.4k / P 417.8k，今日变化ΔOI: C +12.3k / P -8.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 85.0%，净 delta 敞口 1.5M shares
Top ΔOI: C 400 +3,952 ｜ P 365 +3,111 ｜ P 480 -3,098
仓位参考: Max Pain 360 ｜ Call Wall 380（+8.9%，弱）（OI 8.9k） ｜ Put Wall 350（+0.3%，弱）（OI 13.8k）
量化解读： 存量 Call 重｜ATM IV 85.0%｜历史 Rank 33%（近端代理）｜IV/RV 1.22×（近似）｜净 delta 敞口 正 1,515,367 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/TSLA_evening.json