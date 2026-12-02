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
🟡 **近现价集中开仓**: 12-04 180P ΔOI +2,282（距现价 -2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 180.41 → 收盘 183.84（+1.9%） ｜ 今日高 184.36 ｜ 低 179.91 ｜ 昨收 180.55 → 收盘 183.84（+1.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.46 | OI比 0.72 | ATM IV 57.4% | Skew 3.6pp | Term 0.83 | ExpMove ±3.5%（近端） | Rank 58%
量化视角： IV 中性（Rank 58%）｜期限结构倒挂（Term 0.83，近月 IV 高于远月）｜保护溢价中性（Skew 3.6pp）｜存量 Call 偏重（OI比 0.72）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.72×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±3.5% ｜ 12-11（9D）±6.5% ｜ 12-18（16D）±8.5% ｜ 12-24（22D）±9.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 68,997,819 | GEX Change vs 上次快照 5,511,411 | Flip: Primary Flip: 162.85（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 437 / LOW 205 / INVALID 180
结构观察区: Primary Flip 162.85（全链重定价，覆盖 100%）
Call Wall 170（弱结构｜现价高于该位 8.1%）
最近结构参考: Call Wall 170（现价高于该位 8.1%）
量化视角： 正 Gamma（6900万，无历史分位）｜正 Gamma 增强（+551万）｜现价位于 Flip 上方 12.89%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 170（MaxPain，仅结算参考） / 170（Call Wall，弱结构）。
• Gamma 区域：切换参考 163（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +3.4k / P +14.4k ｜ Activity HIGH ｜ 2D
12-11  C +5.5k / P +4.1k ｜ Activity HIGH ｜ 9D
12-18  C +0.3k / P -1.7k ｜ Activity MEDIUM △ ｜ 16D
12-24  C +1.1k / P +0.2k ｜ Activity HIGH ｜ 22D

📆 12-04 Forward Structure
存量OI: C 111.7k / P 80.8k，今日变化ΔOI: C +3.4k / P +14.4k，平值价格ATM: C $2.66 / P $3.68 ｜ ATM IV 57.4%，净 delta 敞口 -406k shares
Top ΔOI: P 170 +3,544 ｜ P 180 +2,282
仓位参考: Max Pain 170 ｜ Call Wall 170（-7.5%，弱）（OI 15.7k） ｜ Put Wall 170（-7.5%，弱）（OI 5.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 57.4%｜历史 Rank 58%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 405,771 股

📆 12-11 Forward Structure
存量OI: C 26.2k / P 27.4k，今日变化ΔOI: C +5.5k / P +4.1k，平值价格ATM: C $5.58 / P $6.33 ｜ ATM IV 51.6%，净 delta 敞口 125k shares
Top ΔOI: C 187 +1,484 ｜ C 195 +745
仓位参考: Max Pain 170 ｜ Call Wall 200（+8.8%，弱）（OI 2.7k） ｜ Put Wall 170（-7.5%，弱）（OI 2.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 51.6%｜历史 Rank 58%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 124,525 股

12-18（MEDIUM △）Top ΔOI: 150P -1,485 ｜ 195C -888
12-18（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 185（+0.6%，弱）（OI 16.7k） ｜ Put Wall 170（-7.5%，弱）（OI 6.1k）

📆 12-24 Forward Structure
存量OI: C 9.7k / P 6.2k，今日变化ΔOI: C +1.1k / P +0.2k，平值价格ATM: C $8.64 / P $9.04 ｜ ATM IV 48.9%，净 delta 敞口 23k shares
Top ΔOI: C 200 +420 ｜ C 190 +232
仓位参考: Max Pain 165 ｜ Call Wall 200（+8.8%）（OI 2.2k） ｜ Put Wall 170（-7.5%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 48.9%｜历史 Rank 58%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 正 22,975 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 57.4% vs 12-11 51.6%（差 +5.8pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/PLTR_evening.json