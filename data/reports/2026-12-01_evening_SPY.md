# 期权晚报 2026-12-01（快照 16:40 ET）

📊 市场环境

SPY $739.05 ｜ QQQ $670.01
VIX 19.26 ↓12.3%（5D -26.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 35.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-01

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 55.4 ｜ 前值 55.5　✅ 今日已公布
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 7.739 ｜ 前值 7.525　✅ 今日已公布
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-02 745C ΔOI +8,671（距现价 +0.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## SPY

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 735.52 → 收盘 739.05（+0.5%） ｜ 今日高 740.24 ｜ 低 733.44 ｜ 昨收 732.92 → 收盘 739.05（+0.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.95 | OI比 0.93 | ATM IV 16.2% | Skew -1.3pp | Term 0.95 | ExpMove ±0.7%（近端） | Rank 68%
量化视角： IV 中性（Rank 68%）｜期限结构正常（Term 0.95）｜Put 保护异常便宜（Skew -1.3pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.95×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 65% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 65%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-02（1D）±0.7% ｜ 12-03（2D）±1.0% ｜ 12-04（3D）±1.2% ｜ 12-07（6D）±1.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 445,024,857 | GEX Change vs 上次快照 27,148,821 | Flip: Primary Flip: 732.86（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 2987 / LOW 481 / INVALID 1558
结构观察区: Primary Flip 732.86（全链重定价，覆盖 96%）
最近结构参考: Flip 733（现价高于该位 0.8%）
量化视角： 正 Gamma（4.45亿，历史分位 65%，中性区）｜正 Gamma 增强（+2715万）｜现价位于 Flip 上方 0.84%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 730（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 733（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-02  C +45.2k / P +25.7k ｜ Activity HIGH ｜ 1D
12-03  C +14.0k / P +10.3k ｜ Activity HIGH ｜ 2D
12-04  C +44.8k / P +79.1k ｜ Activity HIGH ｜ 3D
12-07  C +8.3k / P +15.0k ｜ Activity HIGH ｜ 6D

📆 12-02 Forward Structure
存量OI: C 136.2k / P 121.7k，今日变化ΔOI: C +45.2k / P +25.7k，平值价格ATM: C $2.51 / P $2.39 ｜ ATM IV 15.8%，净 delta 敞口 709k shares
Top ΔOI: C 745 +8,671 ｜ C 740 +7,627 ｜ P 730 +3,406
仓位参考: Max Pain 718 ｜ Call Wall 740（+0.1%，弱）（OI 11.0k） ｜ Put Wall 730（-1.2%，弱）（OI 3.9k）
量化解读： 存量两侧均衡｜ATM IV 15.8%｜历史 Rank 68%（近端代理）｜IV/RV 0.59×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 709,423 股

📆 12-03 Forward Structure
存量OI: C 44.8k / P 67.6k，今日变化ΔOI: C +14.0k / P +10.3k，平值价格ATM: C $3.62 / P $3.47 ｜ ATM IV 16.3%，净 delta 敞口 189k shares
Top ΔOI: C 752 +1,571 ｜ C 795 +1,569 ｜ C 751 +1,387
仓位参考: Max Pain 724 ｜ Call Wall 740（+0.1%，弱）（OI 2.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 16.3%｜历史 Rank 68%（近端代理）｜IV/RV 0.61×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 188,608 股

📆 12-04 Forward Structure
存量OI: C 355.0k / P 394.2k，今日变化ΔOI: C +44.8k / P +79.1k，平值价格ATM: C $4.72 / P $4.30 ｜ ATM IV 16.8%，净 delta 敞口 630k shares
Top ΔOI: P 717 +9,448 ｜ P 725 +5,822 ｜ C 745 +5,091
仓位参考: Max Pain 725 ｜ Call Wall 740（+0.1%，弱）（OI 17.5k） ｜ Put Wall 720（-2.6%，弱）（OI 17.2k）
量化解读： 存量两侧均衡｜ATM IV 16.8%｜历史 Rank 68%（近端代理）｜IV/RV 0.62×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 630,239 股

📆 12-07 Forward Structure
存量OI: C 47.9k / P 58.5k，今日变化ΔOI: C +8.3k / P +15.0k，平值价格ATM: C $5.53 / P $5.12 ｜ ATM IV 14.1%，净 delta 敞口 -112k shares
Top ΔOI: P 735 +3,114 ｜ P 740 +2,816 ｜ C 745 +939
仓位参考: Max Pain 727 ｜ Call Wall 733（-0.8%，弱）（OI 4.0k） ｜ Put Wall 735（-0.5%，弱）（OI 3.2k）
量化解读： 存量 Put 重｜ATM IV 14.1%｜历史 Rank 68%（近端代理）｜IV/RV 0.52×（近似）｜净 delta 敞口 负 111,569 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/SPY_evening.json