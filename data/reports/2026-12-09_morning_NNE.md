# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.52 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔵 **期限 OI 集中**: 12-11 12C ΔOI +285 占该期限总 OI 10.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NNE---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NNE  昨收 7.67 → 今开 7.68（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 8.09 ｜ 低 7.68

Options: P/C成交量 0.30 | OI比 0.29 | ATM IV 116.0% | Skew 40.2pp | Term 0.84 | ExpMove ±11.1%（近端） | Rank 67%
量化视角： IV 中性（Rank 67%）｜期限结构倒挂（Term 0.84，近月 IV 高于远月）｜保护溢价显著（Skew 40.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.29）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.30×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.29×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±11.1% ｜ 12-31（22D）±17.2%
   ⇒ IV–VIX Spread: +95.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 140,692 | GEX Change vs 上次快照 -7,357 | Flip: Primary Flip: 7.28（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 157 / LOW 106 / INVALID 29
结构观察区: Primary Flip 7.28（全链重定价，覆盖 100%）
最近结构参考: Flip 7（现价高于该位 5.3%）
量化视角： 正 Gamma（14万，无历史分位）｜正 Gamma 减弱（1万）｜现价位于 Flip 上方 5.34%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 7（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 12.5C — Vol 300 | 最新价 $0.05 | OI 18→303 (ΔOI +285张) | ΔOI/Volume 95.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增285张（+1583.3% vs前日OI），连续性待观察（方向未知）
12-11 9.0C — Vol 8 | 最新价 $0.02 | OI 1→277 (ΔOI +276张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增276张（+27600.0% vs前日OI），值得跟踪（方向未知）
12-18 9.0P — Vol 5 | 最新价 $1.47 | OI 171→442 (ΔOI +271张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增271张（+158.5% vs前日OI），值得跟踪（方向未知）
12-11 11.0C — Vol 2 | 最新价 $0.06 | OI 45→291 (ΔOI +246张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增246张（+546.7% vs前日OI），值得跟踪（方向未知）
01-08 9.0C — Vol 12 | 最新价 $0.30 | OI 0→192 (ΔOI +192张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增192张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 1,270 张（Put 271 / Call 999），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +1.7k / P +0.5k ｜ Activity HIGH ｜ 2D（新行权价 C 4）
12-18  C +0.9k / P +0.4k ｜ Activity HIGH ｜ 9D
12-24  C +0.1k / P +82 ｜ Activity MEDIUM △ ｜ 15D
12-31  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 22D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 2.0k / P 0.6k，今日变化ΔOI: C +1.7k / P +0.5k（新行权价 C 4），平值价格ATM: C $0.60 / P $0.25 ｜ ATM IV 116.0%，净 delta 敞口 -18k shares
仓位参考: Max Pain 9 ｜ Call Wall 8（+4.3%，弱）（OI 0.1k） ｜ Put Wall 8（+4.3%，弱）（OI 40）
量化解读： 存量 Call 重｜ATM IV 116.0%｜历史 Rank 67%（近端代理）｜IV/RV 1.34×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 18,184 股

📆 12-18 Forward Structure
存量OI: C 2.1k / P 1.1k，今日变化ΔOI: C +0.9k / P +0.4k，ATM IV 130.9%，净 delta 敞口 -15k shares
仓位参考: Max Pain 10 ｜ Put Wall 8（+4.3%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 130.9%｜历史 Rank 67%（近端代理）｜IV/RV 1.51×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 15,356 股

12-24（MEDIUM △）仓位参考: Max Pain 11 ｜ Call Wall 8（+4.3%，弱）（OI 20） ｜ Put Wall 8（+4.3%，弱）（OI 30）

📆 12-31 Forward Structure
存量OI: C 0.8k / P 0.2k，今日变化ΔOI: C +0.7k / P +0.2k，平值价格ATM: C $0.45 / P $0.87 ｜ ATM IV 94.9%，净 delta 敞口 -445 shares
仓位参考: Max Pain 10 ｜ Put Wall 8（+4.3%，弱）（OI 19）
量化解读： 存量 Call 重｜ATM IV 94.9%｜历史 Rank 67%（近端代理）｜IV/RV 1.10×（近似）｜净 delta 敞口 负 445 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup C v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_mdd >= 0.03 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/NNE_morning.json