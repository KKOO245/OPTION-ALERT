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
🟡 **近现价集中开仓**: 12-03 748C ΔOI +3,378（距现价 +1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 737.95 → 收盘 738.86（+0.1%） ｜ 今日高 741.32 ｜ 低 736.75 ｜ 昨收 739.05 → 收盘 738.86（-0.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.90 | OI比 1.02 | ATM IV 16.2% | Skew -1.1pp | Term 0.89 | ExpMove ±0.6%（近端） | Rank 68%
量化视角： IV 中性（Rank 68%）｜期限结构倒挂（Term 0.89，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.1pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.90×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.02×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 62% ｜ P/C OI(近端) 2%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 62%）｜近端持仓极端 Call 重（P/C OI 分位 2%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-03（1D）±0.6% ｜ 12-04（2D）±0.9% ｜ 12-07（5D）±1.1% ｜ 12-08（6D）±1.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 276,531,015 | GEX Change vs 上次快照 -186,660,844 | Flip: Primary Flip: 735.95（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 2796 / LOW 545 / INVALID 1423
结构观察区: Primary Flip 735.95（全链重定价，覆盖 95%）
最近结构参考: Flip 736（现价高于该位 0.4%）
量化视角： 正 Gamma（2.77亿，历史分位 62%，中性区）｜正 Gamma 减弱（1.87亿）｜现价位于 Flip 上方 0.40%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 733（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 736（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-03  C +26.7k / P +24.8k ｜ Activity HIGH ｜ 1D
12-04  C +57.8k / P +38.5k ｜ Activity HIGH ｜ 2D
12-07  C +23.6k / P +14.9k ｜ Activity HIGH ｜ 5D
12-08  C +15.9k / P +10.5k ｜ Activity HIGH ｜ 6D

📆 12-03 Forward Structure
存量OI: C 71.5k / P 92.4k，今日变化ΔOI: C +26.7k / P +24.8k，平值价格ATM: C $1.96 / P $2.58 ｜ ATM IV 14.6%，净 delta 敞口 -141k shares
Top ΔOI: C 748 +3,378 ｜ C 752 +2,837 ｜ P 720 +2,560
仓位参考: Max Pain 732 ｜ Call Wall 752（+1.8%，弱）（OI 4.8k） ｜ Put Wall 720（-2.6%，弱）（OI 3.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 14.6%｜历史 Rank 68%（近端代理）｜IV/RV 0.57×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 141,061 股

📆 12-04 Forward Structure
存量OI: C 412.9k / P 432.7k，今日变化ΔOI: C +57.8k / P +38.5k，平值价格ATM: C $3.13 / P $3.51 ｜ ATM IV 15.1%，净 delta 敞口 -239k shares
Top ΔOI: C 748 +11,540 ｜ C 750 +11,181 ｜ C 747 +9,298
仓位参考: Max Pain 727 ｜ Call Wall 750（+1.5%，弱）（OI 23.2k） ｜ Put Wall 720（-2.6%，弱）（OI 22.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 15.1%｜历史 Rank 68%（近端代理）｜IV/RV 0.59×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 239,017 股

📆 12-07 Forward Structure
存量OI: C 71.6k / P 73.4k，今日变化ΔOI: C +23.6k / P +14.9k，平值价格ATM: C $4.05 / P $4.30 ｜ ATM IV 12.0%，净 delta 敞口 -142k shares
Top ΔOI: C 755 +3,906 ｜ C 747 +3,749 ｜ C 750 +3,566
仓位参考: Max Pain 733 ｜ Call Wall 745（+0.8%，弱）（OI 4.8k） ｜ Put Wall 740（+0.2%，弱）（OI 6.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 12.0%｜历史 Rank 68%（近端代理）｜IV/RV 0.47×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 141,599 股

📆 12-08 Forward Structure
存量OI: C 31.9k / P 36.6k，今日变化ΔOI: C +15.9k / P +10.5k，平值价格ATM: C $4.72 / P $4.90 ｜ ATM IV 12.7%，净 delta 敞口 116k shares
Top ΔOI: C 757 +3,735 ｜ C 749 +3,697
仓位参考: Max Pain 728 ｜ Call Wall 757（+2.5%，弱）（OI 3.9k） ｜ Put Wall 720（-2.6%，弱）（OI 1.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 12.7%｜历史 Rank 68%（近端代理）｜IV/RV 0.49×（近似）｜净 delta 敞口 正 115,520 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/SPY_evening.json