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
🟡 **近现价集中开仓**: 12-02 140C ΔOI +2,786（距现价 +1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## SPCX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 139.13 → 收盘 137.50（-1.2%） ｜ 今日高 140.41 ｜ 低 137.20 ｜ 昨收 137.92 → 收盘 137.50（-0.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.56 | OI比 0.63 | ATM IV 54.7% | Skew 4.1pp | Term 1.12 | ExpMove ±2.3%（近端） | Rank 37%
量化视角： IV 中性（Rank 37%）｜期限结构正常（Term 1.12）｜保护溢价中性（Skew 4.1pp）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.56×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-02（1D）±2.3% ｜ 12-04（3D）±0.0% ｜ 12-07（6D）±5.4% ｜ 12-09（8D）±7.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 83,364,343 | GEX Change vs 上次快照 -17,174,996 | Flip: Primary Flip: 131.15（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 768 / LOW 254 / INVALID 972
结构观察区: Primary Flip 131.15（全链重定价，覆盖 99%）
Call Wall 150（弱结构｜现价低于该位 8.3%）
最近结构参考: Flip 131（现价高于该位 4.8%）
量化视角： 正 Gamma（8336万，无历史分位）｜正 Gamma 减弱（1717万）｜现价位于 Flip 上方 4.84%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 131（MaxPain，仅结算参考）；上方 150（Call Wall，弱结构）。
• Gamma 区域：切换参考 131（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-02  C +16.3k / P +15.2k ｜ Activity HIGH ｜ 1D
12-04  C +60.0k / P +10.7k ｜ Activity HIGH ｜ 3D
12-07  C +4.8k / P +3.9k ｜ Activity HIGH ｜ 6D
12-09  C +1.5k / P +1.0k ｜ Activity HIGH ｜ 8D

📆 12-02 Forward Structure
存量OI: C 38.5k / P 24.4k，今日变化ΔOI: C +16.3k / P +15.2k，平值价格ATM: C $1.85 / P $1.37 ｜ ATM IV 54.7%，净 delta 敞口 190k shares
Top ΔOI: C 140 +2,786 ｜ C 145 +1,593
仓位参考: Max Pain 131 ｜ Call Wall 150（+9.1%，弱）（OI 4.7k） ｜ Put Wall 130（-5.5%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 54.7%｜历史 Rank 37%（近端代理）｜IV/RV 1.05×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 190,054 股

📆 12-04 Forward Structure
存量OI: C 202.3k / P 133.9k，今日变化ΔOI: C +60.0k / P +10.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 71.7%，净 delta 敞口 997k shares
Top ΔOI: C 150 +26,909 ｜ C 152 +22,394 ｜ C 160 -20,275
仓位参考: Max Pain 135 ｜ Call Wall 150（+9.1%，弱）（OI 35.5k） ｜ Put Wall 140（+1.8%，弱）（OI 11.7k）
量化解读： 存量 Call 重｜ATM IV 71.7%｜历史 Rank 37%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 997,458 股

📆 12-07 Forward Structure
存量OI: C 12.6k / P 6.3k，今日变化ΔOI: C +4.8k / P +3.9k，平值价格ATM: C $4.30 / P $3.16 ｜ ATM IV 49.5%，净 delta 敞口 97k shares
Top ΔOI: P 125 +988 ｜ C 138 +700
仓位参考: Max Pain 131 ｜ Call Wall 145（+5.5%）（OI 4.4k） ｜ Put Wall 125（-9.1%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 49.5%｜历史 Rank 37%（近端代理）｜IV/RV 0.95×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 96,622 股

📆 12-09 Forward Structure
存量OI: C 5.0k / P 2.3k，今日变化ΔOI: C +1.5k / P +1.0k，平值价格ATM: C $5.50 / P $4.10 ｜ ATM IV 52.4%，净 delta 敞口 39k shares
Top ΔOI: C 135 +513 ｜ P 135 +200
仓位参考: Max Pain 127 ｜ Call Wall 146（+6.2%，弱）（OI 0.7k） ｜ Put Wall 135（-1.8%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 52.4%｜历史 Rank 37%（近端代理）｜IV/RV 1.00×（近似）｜净 delta 敞口 正 39,061 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/SPCX_evening.json