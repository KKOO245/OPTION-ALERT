# 期权晚报 2026-12-02（快照 16:40 ET）

📊 市场环境

SPY $738.86 ｜ QQQ $666.26
VIX 18.38 ↓4.6%（5D -35.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 32.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-02

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-03 267P ΔOI +3,984（距现价 -3.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 275.37 → 收盘 276.97（+0.6%） ｜ 今日高 277.77 ｜ 低 274.75 ｜ 昨收 275.52 → 收盘 276.97（+0.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.73 | OI比 1.29 | ATM IV 22.9% | Skew 4.1pp | Term 0.74 | ExpMove ±0.7%（近端） | Rank 35%
量化视角： IV 中性（Rank 35%）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价中性（Skew 4.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.73×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.29×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-03（1D）±0.7% ｜ 12-04（2D）±1.0% ｜ 12-07（5D）±1.4% ｜ 12-08（6D）±1.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -217,894,877 | GEX Change vs 上次快照 118,103 | Flip: Primary Flip: 279.80（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1209 / LOW 255 / INVALID 1082
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 279.80（全链重定价，覆盖 95%）
Put Wall 250（弱结构｜现价高于该位 10.8%） | Call Wall 300（弱结构｜现价低于该位 7.7%）
最近结构参考: Flip 280（现价低于该位 1.0%）
量化视角： 负 Gamma（2.18亿，无历史分位）｜负 Gamma 缓解（+12万）｜现价位于 Flip 下方 1.01%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 275（MaxPain，仅结算参考）；上方 300（Call Wall，弱结构）。
• Gamma 区域：切换参考 280（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-03  C +8.7k / P +8.1k ｜ Activity HIGH ｜ 1D
12-04  C +5.7k / P -0.5k ｜ Activity HIGH ｜ 2D
12-07  C +2.9k / P +2.0k ｜ Activity HIGH ｜ 5D
12-08  C +4.3k / P +1.9k ｜ Activity HIGH ｜ 6D

📆 12-03 Forward Structure
存量OI: C 21.8k / P 25.2k，今日变化ΔOI: C +8.7k / P +8.1k，平值价格ATM: C $0.76 / P $1.11 ｜ ATM IV 15.8%，净 delta 敞口 249k shares
Top ΔOI: P 267 +3,984 ｜ C 279 +3,765 ｜ C 276 +2,031
仓位参考: Max Pain 271 ｜ Call Wall 279（+0.7%，弱）（OI 3.9k） ｜ Put Wall 267（-3.6%，弱）（OI 4.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 15.8%｜历史 Rank 35%（近端代理）｜IV/RV 0.70×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 249,407 股

📆 12-04 Forward Structure
存量OI: C 108.8k / P 196.0k，今日变化ΔOI: C +5.7k / P -0.5k，平值价格ATM: C $1.32 / P $1.55 ｜ ATM IV 17.2%，净 delta 敞口 206k shares
Top ΔOI: P 275 -1,840 ｜ P 272 +1,507 ｜ C 277 +1,240
仓位参考: Max Pain 272 ｜ Call Wall 300（+8.3%，弱）（OI 9.8k） ｜ Put Wall 254（-8.3%）（OI 32.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 17.2%｜历史 Rank 35%（近端代理）｜IV/RV 0.76×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 206,143 股

📆 12-07 Forward Structure
存量OI: C 12.2k / P 10.2k，今日变化ΔOI: C +2.9k / P +2.0k，平值价格ATM: C $1.95 / P $1.86 ｜ ATM IV 13.5%，净 delta 敞口 -10k shares
Top ΔOI: C 280 +1,244 ｜ C 282 +875 ｜ P 272 +605
仓位参考: Max Pain 272 ｜ Call Wall 280（+1.1%，弱）（OI 2.1k） ｜ Put Wall 272（-1.8%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 13.5%｜历史 Rank 35%（近端代理）｜IV/RV 0.59×（近似）｜净 delta 敞口 负 10,208 股

📆 12-08 Forward Structure
存量OI: C 11.2k / P 8.8k，今日变化ΔOI: C +4.3k / P +1.9k，平值价格ATM: C $1.87 / P $1.79 ｜ ATM IV 13.9%，净 delta 敞口 62k shares
Top ΔOI: C 285 +1,803 ｜ C 276 +1,056 ｜ P 276 +849
仓位参考: Max Pain 273 ｜ Call Wall 285（+2.9%）（OI 2.1k） ｜ Put Wall 252.5（-8.8%）（OI 2.3k）
量化解读： 存量 Call 重｜ATM IV 13.9%｜历史 Rank 35%（近端代理）｜IV/RV 0.61×（近似）｜净 delta 敞口 正 62,026 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/IWM_evening.json