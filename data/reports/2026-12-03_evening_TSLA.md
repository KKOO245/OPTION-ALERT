# 期权晚报 2026-12-03（快照 16:40 ET）

📊 市场环境

SPY $739.18 ｜ QQQ $672.16
VIX 18.46 ↑0.4%（5D -31.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 47.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-04 427C ΔOI +2,645（距现价 +0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 420.06 → 收盘 424.76（+1.1%） ｜ 今日高 430.49 ｜ 低 418.08 ｜ 昨收 424.59 → 收盘 424.76（+0.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.57 | OI比 1.60 | ATM IV 41.3% | Skew 3.3pp | Term 1.19 | ExpMove ±0.1%（近端） | Rank 14%
量化视角： IV 历史低位（Rank 14%，期权偏便宜）｜期限结构正常偏陡（Term 1.19）｜保护溢价中性（Skew 3.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.57×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.60×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±0.1% ｜ 12-07（4D）±3.4% ｜ 12-09（6D）±4.6% ｜ 12-11（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 120,159,949 | GEX Change vs 上次快照 1,585,235 | Flip: Primary Flip: 388.44（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1241 / LOW 257 / INVALID 880
结构观察区: Primary Flip 388.44（全链重定价，覆盖 100%）
最近结构参考: Flip 388（现价高于该位 9.4%）
量化视角： 正 Gamma（1.20亿，无历史分位）｜正 Gamma 增强（+159万）｜现价位于 Flip 上方 9.35%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 400（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 388（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +18.1k / P +26.9k ｜ Activity HIGH ｜ 1D
12-07  C +4.7k / P +7.7k ｜ Activity HIGH ｜ 4D
12-09  C +1.2k / P +3.4k ｜ Activity HIGH ｜ 6D
12-11  C +7.7k / P +5.0k ｜ Activity HIGH ｜ 8D

📆 12-04 Forward Structure
存量OI: C 178.8k / P 286.7k，今日变化ΔOI: C +18.1k / P +26.9k，平值价格ATM: C $0.52 / P $0.00 ｜ ATM IV 20.4%，净 delta 敞口 -74k shares
Top ΔOI: C 427 +2,645 ｜ P 420 +2,125
仓位参考: Max Pain 400 ｜ Call Wall 400（-5.8%，弱）（OI 13.1k）
量化解读： 存量 Put 重｜ATM IV 20.4%｜历史 Rank 14%（近端代理）｜IV/RV 0.36×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 73,802 股

📆 12-07 Forward Structure
存量OI: C 20.7k / P 23.4k，今日变化ΔOI: C +4.7k / P +7.7k，平值价格ATM: C $7.23 / P $7.39 ｜ ATM IV 41.2%，净 delta 敞口 -15k shares
Top ΔOI: P 415 +1,092
仓位参考: Max Pain 410 ｜ Call Wall 450（+5.9%）（OI 2.0k） ｜ Put Wall 415（-2.3%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜ATM IV 41.2%｜历史 Rank 14%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 15,029 股

📆 12-09 Forward Structure
存量OI: C 11.7k / P 9.0k，今日变化ΔOI: C +1.2k / P +3.4k，平值价格ATM: C $9.79 / P $9.90 ｜ ATM IV 45.4%，净 delta 敞口 -51k shares
Top ΔOI: P 415 +1,346 ｜ C 450 +614 ｜ P 390 +387
仓位参考: Max Pain 415 ｜ Call Wall 430（+1.2%，弱）（OI 1.7k） ｜ Put Wall 415（-2.3%）（OI 1.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 45.4%｜历史 Rank 14%（近端代理）｜IV/RV 0.79×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 51,446 股

📆 12-11 Forward Structure
存量OI: C 57.2k / P 63.8k，今日变化ΔOI: C +7.7k / P +5.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 48.8%，净 delta 敞口 156k shares
Top ΔOI: C 440 +2,682 ｜ C 452 +1,769
仓位参考: Max Pain 395 ｜ Call Wall 420（-1.1%，弱）（OI 5.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 48.8%｜历史 Rank 14%（近端代理）｜IV/RV 0.85×（近似）｜净 delta 敞口 正 156,274 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/TSLA_evening.json