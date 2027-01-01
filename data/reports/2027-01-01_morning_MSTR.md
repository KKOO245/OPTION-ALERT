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

📌 数据源：CBOE（源文档 2027-01-01 01:04） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 64.10 → 今开 66.27（+3.4%） | 较昨收变动（含盘初走势） ｜ 今日高 67.67 ｜ 低 63.02

Options: P/C成交量 0.43 | OI比 0.93 | ATM IV 90.1% | Skew 4.4pp | Term 1.01 | ExpMove ±10.6%（近端） | Rank 64%
量化视角： IV 中性（Rank 64%）｜期限结构正常（Term 1.01）｜保护溢价中性（Skew 4.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.43×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 01-08（7D）±10.6% ｜ 01-15（14D）±14.9% ｜ 01-22（21D）±17.8% ｜ 01-29（28D）±20.6%
环境背景（描述性，不判方向）: 相对 XLK 1D +4.06pp / 5D +6.67pp / 20D -23.00pp
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 14,560,597 | GEX Change vs 上次快照 -93,249 | Flip: Primary Flip: 59.21（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 337 / LOW 126 / INVALID 135
结构观察区: Primary Flip 59.21（全链重定价，覆盖 100%）
Call Wall 65（现价低于该位 1.4%）
最近结构参考: Call Wall 65（现价低于该位 1.4%）
量化视角： 正 Gamma（1456万，无历史分位）｜正 Gamma 减弱（9万）｜现价位于 Flip 上方 8.20%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 65（MaxPain，仅结算参考） / 65（Call Wall）。
• Gamma 区域：切换参考 59（全链重定价，覆盖 100%）。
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
存量OI: C 90.7k / P 84.5k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $3.44 / P $3.37 ｜ ATM IV 90.1%
仓位参考: Max Pain 65 ｜ Call Wall 65（+1.5%）（OI 26.1k） ｜ Put Wall 60（-6.3%，弱）（OI 7.1k）
量化解读： 存量两侧均衡｜ATM IV 90.1%｜历史 Rank 64%（近端代理）｜IV/RV 1.26×（近似）

01-15（Activity LOW）仓位参考: Max Pain 65 ｜ Call Wall 65（+1.5%，弱）（OI 26.3k） ｜ Put Wall 60（-6.3%，弱）（OI 12.7k）

01-22（Activity LOW）仓位参考: Max Pain 70 ｜ Put Wall 60（-6.3%，弱）（OI 1.7k）

01-29（Activity LOW）仓位参考: Max Pain 75 ｜ Call Wall 70（+9.3%，弱）（OI 1.2k） ｜ Put Wall 60（-6.3%，弱）（OI 1.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2027-01-01/MSTR_morning.json