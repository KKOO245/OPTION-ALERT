# 期权晚报 2026-12-17（快照 16:40 ET）

📊 市场环境

SPY $719.14 ｜ QQQ $667.39
VIX 20.38 ↓14.3%（5D -22.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-17 01:04） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 5C ΔOI -250（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 6C ΔOI -862 占该期限总 OI 35.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## USAR---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 4.78 → 收盘 4.95（+3.6%） ｜ 今日高 5.18 ｜ 低 4.75 ｜ 昨收 4.46 → 收盘 4.95（+11.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.58 | OI比 0.65 | ATM IV 94.5% | Skew 5.3pp | Term 1.13 | ExpMove ±5.9%（近端） | Rank 25%
量化视角： IV 中性（Rank 25%）｜期限结构正常（Term 1.13）｜保护溢价中性（Skew 5.3pp）｜存量 Call 偏重（OI比 0.65）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±5.9% ｜ 12-24（7D）±12.3% ｜ 12-31（14D）±17.8% ｜ 01-08（22D）±21.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 190 / LOW 120 / INVALID 39
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 10（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 9.0P — Vol 30 | 最新价 $4.05 | OI 7916→14352 (ΔOI +6436张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6436张（+81.3% vs前日OI），连续性待观察（方向未知）
12-18 14.0P — Vol 1 | 最新价 $9.47 | OI 452→4127 (ΔOI +3675张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3675张（+813.0% vs前日OI），连续性待观察（方向未知）
12-18 19.0P — Vol 1 | 最新价 $14.50 | OI 1098→2626 (ΔOI +1528张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1528张（+139.2% vs前日OI），连续性待观察（方向未知）
12-18 8.0P — Vol 139 | 最新价 $3.14 | OI 7818→9322 (ΔOI +1504张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1504张（+19.2% vs前日OI），值得跟踪（方向未知）
12-18 16.0P — Vol 1 | 最新价 $11.05 | OI 2778→3439 (ΔOI +661张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增661张（+23.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,804 张（Put 13,804 / Call 0），跨 1 个期限｜有实质成本保护 5 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -12.2k / P +10.6k ｜ Activity MEDIUM △ ｜ 1D
12-24  C -1.2k / P -0.2k ｜ Activity HIGH ｜ 7D
12-31  C -0.9k / P -0.8k ｜ Activity HIGH ｜ 14D
01-08  C -1.3k / P -0.4k ｜ Activity HIGH ｜ 22D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-18 Forward Structure
存量OI: C 99.1k / P 64.8k，今日变化ΔOI: C -12.2k / P +10.6k，平值价格ATM: C $0.12 / P $0.17 ｜ ATM IV 94.5%，净 delta 敞口 -1.2M shares
Top ΔOI: P 9 +6,436 ｜ P 14 +3,675
仓位参考: Max Pain 10
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 94.5%｜历史 Rank 25%（近端代理）｜IV/RV 0.81×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,203,741 股

📆 12-24 Forward Structure
存量OI: C 5.3k / P 2.1k，今日变化ΔOI: C -1.2k / P -0.2k，平值价格ATM: C $0.27 / P $0.34 ｜ ATM IV 102.0%，净 delta 敞口 -18k shares
Top ΔOI: C 5 -250 ｜ P 4 -233
仓位参考: Max Pain 6 ｜ Put Wall 5（+1.0%）（OI 0.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 102.0%｜历史 Rank 25%（近端代理）｜IV/RV 0.88×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 18,403 股

📆 12-31 Forward Structure
存量OI: C 9.5k / P 1.1k，今日变化ΔOI: C -0.9k / P -0.8k，平值价格ATM: C $0.41 / P $0.47 ｜ ATM IV 96.3%，净 delta 敞口 18k shares
Top ΔOI: P 5 -252
仓位参考: Max Pain 7
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 96.3%｜历史 Rank 25%（近端代理）｜IV/RV 0.83×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 17,554 股

📆 01-08 Forward Structure
存量OI: C 1.6k / P 0.8k，今日变化ΔOI: C -1.3k / P -0.4k，平值价格ATM: C $0.49 / P $0.56 ｜ ATM IV 107.6%，净 delta 敞口 -4k shares
仓位参考: Max Pain 7 ｜ Put Wall 5（+1.0%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 107.6%｜历史 Rank 25%（近端代理）｜IV/RV 0.92×（近似）｜净 delta 敞口 负 3,637 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/USAR_evening.json