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
🟡 **近现价集中开仓**: 12-04 640P ΔOI +2,026（距现价 -4.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-09 600P ΔOI +7,620 占该期限总 OI 12.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 663.56 → 收盘 672.16（+1.3%） ｜ 今日高 675.47 ｜ 低 663.42 ｜ 昨收 666.26 → 收盘 672.16（+0.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.01 | OI比 2.07 | ATM IV 21.9% | Skew 1.3pp | Term 1.05 | ExpMove ±1.2%（近端） | Rank 64%
量化视角： IV 中性（Rank 64%）｜期限结构正常（Term 1.05）｜保护溢价薄（Skew 1.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.01×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.07×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 76% ｜ P/C OI(近端) 80%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 76%）｜近端持仓结构中性（P/C OI 分位 80%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-04（1D）±1.2% ｜ 12-07（4D）±1.7% ｜ 12-08（5D）±2.0% ｜ 12-09（6D）±2.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 264,604,791 | GEX Change vs 上次快照 113,455,187 | Flip: Primary Flip: 665.33（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 2851 / LOW 502 / INVALID 3007
结构观察区: Primary Flip 665.33（全链重定价，覆盖 96%）
最近结构参考: Flip 665（现价高于该位 1.0%）
量化视角： 正 Gamma（2.65亿，历史分位偏正区，比 76% 的交易日更正）｜正 Gamma 增强（+1.13亿）｜现价位于 Flip 上方 1.03%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 665（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 665（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +14.6k / P +19.5k ｜ Activity MEDIUM △ ｜ 1D
12-07  C +7.3k / P +38.4k ｜ Activity HIGH ｜ 4D
12-08  C +4.8k / P +13.9k ｜ Activity HIGH ｜ 5D
12-09  C +4.2k / P +18.0k ｜ Activity HIGH ｜ 6D

📆 12-04 Forward Structure
存量OI: C 231.2k / P 495.2k，今日变化ΔOI: C +14.6k / P +19.5k，平值价格ATM: C $4.12 / P $3.82 ｜ ATM IV 27.9%，净 delta 敞口 302k shares
Top ΔOI: P 630 -3,318 ｜ P 640 +2,026 ｜ P 635 -2,009
仓位参考: Max Pain 657 ｜ Call Wall 670（-0.3%，弱）（OI 15.8k） ｜ Put Wall 660（-1.8%，弱）（OI 8.1k）
量化解读： 存量 Put 重｜ATM IV 27.9%｜历史 Rank 64%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 302,468 股

📆 12-07 Forward Structure
存量OI: C 34.5k / P 88.8k，今日变化ΔOI: C +7.3k / P +38.4k，平值价格ATM: C $5.83 / P $5.46 ｜ ATM IV 20.1%，净 delta 敞口 -153k shares
Top ΔOI: P 661 +7,529 ｜ P 649 +7,474
仓位参考: Max Pain 661 ｜ Call Wall 690（+2.7%，弱）（OI 3.2k） ｜ Put Wall 661（-1.7%，弱）（OI 7.6k）
量化解读： 存量 Put 重｜ATM IV 20.1%｜历史 Rank 64%（近端代理）｜IV/RV 0.51×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 152,680 股

📆 12-08 Forward Structure
存量OI: C 19.7k / P 48.7k，今日变化ΔOI: C +4.8k / P +13.9k，平值价格ATM: C $6.80 / P $6.47 ｜ ATM IV 21.2%，净 delta 敞口 48k shares
Top ΔOI: P 630 +1,438
仓位参考: Max Pain 658 ｜ Call Wall 670（-0.3%，弱）（OI 1.2k）
量化解读： 存量 Put 重｜ATM IV 21.2%｜历史 Rank 64%（近端代理）｜IV/RV 0.54×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 48,129 股

📆 12-09 Forward Structure
存量OI: C 23.6k / P 36.4k，今日变化ΔOI: C +4.2k / P +18.0k，平值价格ATM: C $8.18 / P $7.80 ｜ ATM IV 23.1%，净 delta 敞口 -108k shares
Top ΔOI: P 600 +7,620 ｜ P 650 +1,259
仓位参考: Max Pain 664 ｜ Call Wall 665（-1.1%）（OI 4.4k） ｜ Put Wall 660（-1.8%，弱）（OI 2.0k）
量化解读： 存量 Put 重｜ATM IV 23.1%｜历史 Rank 64%（近端代理）｜IV/RV 0.59×（近似）｜净 delta 敞口 负 108,020 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 27.9% vs 12-07 20.1%（差 +7.8pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/QQQ_evening.json