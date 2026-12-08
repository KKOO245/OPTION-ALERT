# 期权晚报 2026-12-08（快照 16:40 ET）

📊 市场环境

SPY $724.36 ｜ QQQ $649.73
VIX 21.83 ↓6.2%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔵 **期限 OI 集中**: 12-24 31P ΔOI +2,108 占该期限总 OI 41.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## MP

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 37.90 → 收盘 36.45（-3.8%） ｜ 今日高 37.95 ｜ 低 35.58 ｜ 昨收 37.52 → 收盘 36.45（-2.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.88 | OI比 0.35 | ATM IV 78.3% | Skew 5.9pp | Term 0.84 | ExpMove ±6.3%（近端） | Rank 69%
量化视角： IV 中性（Rank 69%）｜期限结构倒挂（Term 0.84，近月 IV 高于远月）｜保护溢价中性（Skew 5.9pp）｜存量 Call 偏重（OI比 0.35）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.88×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.35×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±6.3% ｜ 12-18（10D）±10.7% ｜ 12-24（16D）±17.4% ｜ 12-31（23D）±12.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 583,145 | GEX Change vs 上次快照 454,209 | Flip: Primary Flip: 36.18（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 292 / LOW 75 / INVALID 27
结构观察区: Primary Flip 36.18（全链重定价，覆盖 99%）
Put Wall 40（弱结构｜现价低于该位 8.9%）
最近结构参考: Flip 36（现价高于该位 0.8%）
量化视角： 正 Gamma（58万，无历史分位）｜正 Gamma 增强（+45万）｜现价位于 Flip 上方 0.76%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 40（Put Wall，弱结构） / 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 36（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +6.1k / P +2.3k ｜ Activity HIGH ｜ 3D（新行权价 C 1.9k / P 62）
12-18  C -0.4k / P +0.7k ｜ Activity MEDIUM △ ｜ 10D
12-24  C +1.2k / P +2.6k ｜ Activity HIGH ｜ 16D（新行权价 C 48 / P 4）
12-31  C +1.5k / P +0.4k ｜ Activity HIGH ｜ 23D（新行权价 C 84 / P 4）
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 10.4k / P 3.6k，今日变化ΔOI: C +6.1k / P +2.3k（新行权价 C 1.9k / P 62），平值价格ATM: C $1.14 / P $1.17 ｜ ATM IV 78.3%，净 delta 敞口 8k shares
Top ΔOI: C 40 +1,071
仓位参考: Max Pain 38 ｜ Call Wall 40（+9.7%，弱）（OI 1.2k） ｜ Put Wall 35（-4.0%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 78.3%｜历史 Rank 69%（近端代理）｜IV/RV 1.27×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 8,276 股

12-18（MEDIUM △）Top ΔOI: 55P -4,021 ｜ 33P +3,062
12-18（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 40（+9.7%，弱）（OI 10.0k） ｜ Put Wall 35（-4.0%，弱）（OI 6.9k）

📆 12-24 Forward Structure
存量OI: C 1.9k / P 3.2k，今日变化ΔOI: C +1.2k / P +2.6k（新行权价 C 48 / P 4），平值价格ATM: C $4.59 / P $1.77 ｜ ATM IV 67.7%，净 delta 敞口 -35k shares
Top ΔOI: P 31 +2,108 ｜ P 42 +214
仓位参考: Max Pain 41 ｜ Call Wall 40（+9.7%，弱）（OI 0.2k）
量化解读： 存量 Put 重｜ATM IV 67.7%｜历史 Rank 69%（近端代理）｜IV/RV 1.10×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 34,716 股

📆 12-31 Forward Structure
存量OI: C 1.9k / P 0.5k，今日变化ΔOI: C +1.5k / P +0.4k（新行权价 C 84 / P 4），平值价格ATM: C $2.60 / P $2.10 ｜ ATM IV 66.5%，净 delta 敞口 18k shares
Top ΔOI: C 40 +348
仓位参考: Max Pain 39 ｜ Call Wall 40（+9.7%，弱）（OI 0.5k） ｜ Put Wall 33（-9.5%，弱）（OI 91）
量化解读： 存量 Call 重｜ATM IV 66.5%｜历史 Rank 69%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 正 18,049 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/MP_evening.json