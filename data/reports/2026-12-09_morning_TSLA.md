# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.52 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 12:34） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-11 360P ΔOI +7,922（距现价 -0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 390C ΔOI +18,516 占该期限总 OI 40.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 364.70 → 今开 359.58（-1.4%） | 较昨收变动（含盘初走势） ｜ 今日高 361.20 ｜ 低 356.67

Options: P/C成交量 0.85 | OI比 0.84 | ATM IV 59.5% | Skew 4.1pp | Term 0.85 | ExpMove ±4.6%（近端） | Rank 68%
量化视角： IV 中性（Rank 68%）｜期限结构倒挂（Term 0.85，近月 IV 高于远月）｜保护溢价中性（Skew 4.1pp）｜存量 Call 偏重（OI比 0.84）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.85×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.84×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（2D）±4.6% ｜ 12-14（5D）±5.5% ｜ 12-16（7D）±6.8% ｜ 12-18（9D）±7.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 834,946 | GEX Change vs 上次快照 -2,135,038 | Flip: Candidates 362.22 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 49%（带内） ｜ IV 有效性: VALID 1 / LOW 1646 / INVALID 1395
结构观察区: ≈362（全链重定价，覆盖 49%，CONDITIONAL）
最近结构参考: Flip 362（现价高于该位 0.0%）
量化视角： 正 Gamma（83万，无历史分位）｜正 Gamma 减弱（214万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 365（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 362（全链重定价，覆盖 49%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-14 390.0C — Vol 38,933 | 最新价 $1.85 | OI 51→18567 (ΔOI +18516张) | ΔOI/Volume 47.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18516张（+36305.9% vs前日OI），连续性待观察（方向未知）
12-11 360.0P — Vol 13,675 | 最新价 $6.12 | OI 1915→9837 (ΔOI +7922张) | ΔOI/Volume 57.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7922张（+413.7% vs前日OI），连续性待观察（方向未知）
12-11 380.0C — Vol 10,002 | 最新价 $2.69 | OI 1210→8515 (ΔOI +7305张) | ΔOI/Volume 73.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7305张（+603.7% vs前日OI），连续性待观察（方向未知）
12-09 367.5P — Vol 2,415 | 最新价 $6.00 | OI 685→7579 (ΔOI +6894张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6894张（+1006.4% vs前日OI），连续性待观察（方向未知）
12-11 372.5P — Vol 6,606 | 最新价 $12.66 | OI 666→6141 (ΔOI +5475张) | ΔOI/Volume 82.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5475张（+822.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 46,112 张（Put 20,291 / Call 25,821），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $16M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 79.8k / P 67.4k，今日成交量: C 321.8k / P 272.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 59.5%，预期波动 ±0.0%，Max Pain 365
Top ΔOI: P 367 +6,894 ｜ C 400 +5,391 ｜ P 355 +4,719

📆 Forward Expiration Structure

12-11  C +49.5k / P +36.3k ｜ Activity HIGH ｜ 2D
12-14  C +30.5k / P +6.0k ｜ Activity HIGH ｜ 5D（新行权价 C 3 / P 28）
12-16  C +3.7k / P +3.0k ｜ Activity HIGH ｜ 7D（新行权价 C 1 / P 3）
12-18  C +12.3k / P -8.3k ｜ Activity HIGH ｜ 9D

📆 12-11 Forward Structure
存量OI: C 150.4k / P 263.6k，今日变化ΔOI: C +49.5k / P +36.3k，平值价格ATM: C $9.39 / P $7.25 ｜ ATM IV 62.3%，净 delta 敞口 1.1M shares
Top ΔOI: P 360 +7,922 ｜ C 380 +7,305 ｜ P 372 +5,475
仓位参考: Max Pain 372 ｜ Call Wall 380（+4.9%，弱）（OI 8.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 62.3%｜历史 Rank 68%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,118,454 股

📆 12-14 Forward Structure
存量OI: C 36.3k / P 9.1k，今日变化ΔOI: C +30.5k / P +6.0k（新行权价 C 3 / P 28），平值价格ATM: C $12.40 / P $7.51 ｜ ATM IV 52.8%，净 delta 敞口 443k shares
Top ΔOI: C 390 +18,516 ｜ C 400 +3,403 ｜ C 395 +1,156
仓位参考: Max Pain 370 ｜ Call Wall 390（+7.6%）（OI 18.6k） ｜ Put Wall 350（-3.4%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 52.8%｜历史 Rank 68%（近端代理）｜IV/RV 0.76×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 443,295 股

📆 12-16 Forward Structure
存量OI: C 8.1k / P 4.6k，今日变化ΔOI: C +3.7k / P +3.0k（新行权价 C 1 / P 3），平值价格ATM: C $14.50 / P $9.99 ｜ ATM IV 54.0%，净 delta 敞口 -43k shares
Top ΔOI: P 397 +549 ｜ P 400 +520 ｜ C 400 +454
仓位参考: Max Pain 390 ｜ Call Wall 365（+0.7%，弱）（OI 0.4k） ｜ Put Wall 397.5（+9.7%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 54.0%｜历史 Rank 68%（近端代理）｜IV/RV 0.78×（近似）｜净 delta 敞口 负 42,943 股

📆 12-18 Forward Structure
存量OI: C 495.4k / P 417.8k，今日变化ΔOI: C +12.3k / P -8.3k，平值价格ATM: C $14.77 / P $11.90 ｜ ATM IV 55.9%，净 delta 敞口 1.8M shares
Top ΔOI: C 400 +3,952 ｜ P 365 +3,111 ｜ P 480 -3,098
仓位参考: Max Pain 360 ｜ Call Wall 380（+4.9%，弱）（OI 8.9k） ｜ Put Wall 350（-3.4%，弱）（OI 13.8k）
量化解读： 存量 Call 重｜ATM IV 55.9%｜历史 Rank 68%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 正 1,831,271 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 62.3% vs 12-14 52.8%（差 +9.6pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/TSLA_morning.json