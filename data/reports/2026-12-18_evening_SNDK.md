# 期权晚报 2026-12-18（快照 16:41 ET）

📊 市场环境

SPY $727.39 ｜ QQQ $677.90
VIX 17.39 ↓14.7%（5D -25.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 01-08 95C ΔOI +353（距现价 +2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 86.8）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SNDK---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 89.18 → 收盘 92.32（+3.5%） ｜ 今日高 92.41 ｜ 低 85.82 ｜ 昨收 96.55 → 收盘 92.32（-4.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.48 | OI比 0.70 | ATM IV 110.5% | Skew -14.3pp | Term 0.78 | ExpMove ±8.2%（近端） | Rank 61%
量化视角： IV 中性（Rank 61%）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜Put 保护异常便宜（Skew -14.3pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.70）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.48×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.70×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±8.2% ｜ 12-31（13D）±12.1% ｜ 01-08（21D）±16.6% ｜ 01-15（28D）±20.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 13,281,342 | GEX Change vs 上次快照 14,553,288 | Flip: Candidates 86.84 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 80%（带内） ｜ IV 有效性: VALID 677 / LOW 424 / INVALID 1011
结构观察区: ≈87（全链重定价，覆盖 80%，CONDITIONAL）
Call Wall 100（弱结构｜现价低于该位 7.7%）
最近结构参考: Flip 87（现价高于该位 6.3%）
量化视角： 正 Gamma（1328万，无历史分位）｜由负转正（+1455万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 90（MaxPain，仅结算参考）；上方 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 87（全链重定价，覆盖 80%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 115.0C — Vol 1,429 | 最新价 $4.18 | OI 3393→5105 (ΔOI +1712张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1712张（+50.5% vs前日OI），连续性待观察（方向未知）
量化视角： 1 个事件合计 ΔOI ≈ 1,712 张（Put 0 / Call 1,712），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +11.7k / P +4.5k ｜ Activity HIGH ｜ 6D
12-31  C +5.1k / P +1.7k ｜ Activity HIGH ｜ 13D
01-08  C +0.9k / P +0.3k ｜ Activity HIGH ｜ 21D
01-15  C +3.9k / P +1.4k ｜ Activity MEDIUM △ ｜ 28D

📆 12-24 Forward Structure
存量OI: C 79.5k / P 47.8k，今日变化ΔOI: C +11.7k / P +4.5k，平值价格ATM: C $3.72 / P $3.90 ｜ ATM IV 81.0%，净 delta 敞口 -65k shares
Top ΔOI: C 110 +2,453 ｜ C 100 +1,806 ｜ C 105 +1,687
仓位参考: Max Pain 92 ｜ Call Wall 100（+8.3%，弱）（OI 5.1k） ｜ Put Wall 90（-2.5%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 81.0%｜历史 Rank 61%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 65,242 股

📆 12-31 Forward Structure
存量OI: C 65.3k / P 39.5k，今日变化ΔOI: C +5.1k / P +1.7k，平值价格ATM: C $5.42 / P $5.70 ｜ ATM IV 79.0%，净 delta 敞口 47k shares
Top ΔOI: C 100 +2,687 ｜ C 110 +703 ｜ P 85 +646
仓位参考: Max Pain 92 ｜ Call Wall 100（+8.3%，弱）（OI 5.8k） ｜ Put Wall 85（-7.9%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 79.0%｜历史 Rank 61%（近端代理）｜IV/RV 0.70×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 47,295 股

📆 01-08 Forward Structure
存量OI: C 17.6k / P 10.3k，今日变化ΔOI: C +0.9k / P +0.3k，平值价格ATM: C $8.60 / P $6.70 ｜ ATM IV 84.6%，净 delta 敞口 16k shares
Top ΔOI: C 95 +353 ｜ C 100 +237
仓位参考: Max Pain 90 ｜ Call Wall 100（+8.3%，弱）（OI 3.4k） ｜ Put Wall 85（-7.9%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 84.6%｜历史 Rank 61%（近端代理）｜IV/RV 0.75×（近似）｜净 delta 敞口 正 15,770 股

01-15（MEDIUM △）Top ΔOI: 140P +1,488 ｜ 46C +1,400
01-15（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 88.75（-3.9%，弱）（OI 22.4k） ｜ Put Wall 100（+8.3%，弱）（OI 28.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/SNDK_evening.json