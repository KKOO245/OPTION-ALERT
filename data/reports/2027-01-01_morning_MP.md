# 期权晨报 2027-01-01（快照 10:20 ET）

📊 市场环境

SPY $722.40 ｜ QQQ $662.52
VIX 17.69 ↑0.0%（5D +19.4%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。
环境背景（描述性，不判方向）: 1D SPY -0.85% / QQQ -1.06% ｜ VIX期限 正向（近月低于远月）（VIX/VIX3M 0.893，近1年分位 58%） ｜ VIX9D 15.28 / VIX3M 19.80 ｜ VVIX 88.2（近1年分位 18%） ｜ SKEW 148.2（近1年分位 71%） ｜ 10Y 5.20% ｜ DXY 107.44（1D +0.41%）
⇒ 以上仅描述波动/风险状态，不预测涨跌方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-31 01:04） —— 已自动降级 ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## MP---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 42.14 → 今开 42.71（+1.4%） | 较昨收变动（含盘初走势） ｜ 今日高 43.85 ｜ 低 41.51

Options: P/C成交量 0.13 | OI比 0.18 | ATM IV 73.2% | Skew -6.2pp | Term 0.99 | ExpMove ±8.8%（近端） | Rank 58%
量化视角： IV 中性（Rank 58%）｜期限结构正常（Term 0.99）｜Put 保护异常便宜（Skew -6.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.18）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.13×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.18×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（7D）±8.8% ｜ 01-15（14D）±11.3% ｜ 01-22（21D）±13.8% ｜ 01-29（28D）±16.9%
环境背景（描述性，不判方向）: 相对 XLB 1D +0.64pp / 5D +5.93pp / 20D +8.66pp
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 242 / LOW 62 / INVALID 16
结构观察区: NO_CROSS
Put Wall 40（弱结构｜现价高于该位 5.0%）
最近结构参考: Put Wall 40（现价高于该位 5.0%）
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 38（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

01-08  C N/A / P N/A ｜ Activity N/A ｜ 7D
01-15  C N/A / P N/A ｜ Activity N/A ｜ 14D
01-22  C N/A / P N/A ｜ Activity N/A ｜ 21D
01-29  C N/A / P N/A ｜ Activity N/A ｜ 28D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-30，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 01-08 Forward Structure
存量OI: C 18.9k / P 3.5k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.91 / P $1.78 ｜ ATM IV 73.2%
仓位参考: Max Pain 38 ｜ Call Wall 45（+7.1%，弱）（OI 6.1k） ｜ Put Wall 42（-0.0%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 73.2%｜历史 Rank 58%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）

01-15（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 45（+7.1%，弱）（OI 11.1k） ｜ Put Wall 40（-4.8%，弱）（OI 9.9k）

01-22（Activity LOW）仓位参考: Max Pain 38 ｜ Call Wall 39（-7.1%，弱）（OI 0.5k） ｜ Put Wall 39（-7.1%）（OI 0.1k）

01-29（Activity LOW）仓位参考: Max Pain 36 ｜ Call Wall 45（+7.1%，弱）（OI 0.4k） ｜ Put Wall 40（-4.8%，弱）（OI 0.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2027-01-01/MP_morning.json