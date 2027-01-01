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


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 38.03 → 今开 38.74（+1.9%） | 较昨收变动（含盘初走势） ｜ 今日高 38.98 ｜ 低 37.99

Options: P/C成交量 0.73 | OI比 0.46 | ATM IV 30.2% | Skew -0.1pp | Term 1.57 | ExpMove ±2.6%（近端） | Rank 38%
量化视角： IV 中性（Rank 38%）｜期限结构正常偏陡（Term 1.57）｜Put 保护异常便宜（Skew -0.1pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.46）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.73×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.46×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-04（3D）±2.6% ｜ 01-06（5D）±4.1% ｜ 01-08（7D）±0.0% ｜ 01-11（10D）±6.1%
环境背景（描述性，不判方向）: 相对板块 N/A（无可靠板块代理）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 40,051,067 | GEX Change vs 上次快照 696,635 | Flip: Primary Flip: 36.35（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 633 / LOW 169 / INVALID 636
结构观察区: Primary Flip 36.35（全链重定价，覆盖 100%）
最近结构参考: Flip 36（现价高于该位 4.7%）
量化视角： 正 Gamma（4005万，无历史分位）｜正 Gamma 增强（+70万）｜现价位于 Flip 上方 4.71%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 37（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 36（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

01-04  C N/A / P N/A ｜ Activity N/A ｜ 3D
01-06  C N/A / P N/A ｜ Activity N/A ｜ 5D
01-08  C N/A / P N/A ｜ Activity N/A ｜ 7D
01-11  C N/A / P N/A ｜ Activity N/A ｜ 10D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-30，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 01-04 Forward Structure
存量OI: C 8.6k / P 4.0k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $0.50 / P $0.48 ｜ ATM IV 30.2%
仓位参考: Max Pain 37 ｜ Call Wall 37.5（-1.5%，弱）（OI 1.6k） ｜ Put Wall 36（-5.4%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 30.2%｜历史 Rank 38%（近端代理）｜IV/RV 0.67×（近似）｜期限正常（远月高于近端）

01-06（Activity LOW）仓位参考: Max Pain 37 ｜ Call Wall 39（+2.5%）（OI 1.0k） ｜ Put Wall 36（-5.4%）（OI 4.6k）

01-08（Activity LOW）仓位参考: Max Pain 38 ｜ Call Wall 40（+5.1%，弱）（OI 4.6k） ｜ Put Wall 36（-5.4%，弱）（OI 4.0k）

01-11（Activity LOW）仓位参考: Max Pain 36 ｜ Call Wall 40（+5.1%）（OI 0.8k） ｜ Put Wall 35（-8.0%）（OI 0.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2027-01-01/SLV_morning.json