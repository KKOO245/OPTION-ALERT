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


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 75.06 → 今开 75.95（+1.2%） | 较昨收变动（含盘初走势） ｜ 今日高 76.48 ｜ 低 75.03

Options: P/C成交量 0.91 | OI比 1.06 | ATM IV 26.5% | Skew -1.3pp | Term 1.53 | ExpMove ±2.1%（近端） | Rank 4%
量化视角： IV 历史低位（Rank 4%，期权偏便宜）｜期限结构正常偏陡（Term 1.53）｜Put 保护异常便宜（Skew -1.3pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.91×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.06×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 01-04（3D）±2.1% ｜ 01-06（5D）±3.7% ｜ 01-08（7D）±4.7% ｜ 01-11（10D）±2.6%
环境背景（描述性，不判方向）: 相对板块 N/A（无可靠板块代理）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -25,228,095 | GEX Change vs 上次快照 456,895 | Flip: Primary Flip: 77.24（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 438 / LOW 143 / INVALID 453
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 77.24（全链重定价，覆盖 99%）
Put Wall 74（弱结构｜现价高于该位 1.5%）
最近结构参考: Put Wall 74（现价高于该位 1.5%）
量化视角： 负 Gamma（2523万，无历史分位）｜负 Gamma 缓解（+46万）｜现价位于 Flip 下方 2.77%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构）；上方 76（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 77（全链重定价，覆盖 99%）。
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
存量OI: C 0.9k / P 1.0k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $0.85 / P $0.75 ｜ ATM IV 26.5%
仓位参考: Max Pain 76 ｜ Call Wall 76（+1.2%，弱）（OI 0.2k） ｜ Put Wall 72（-4.1%，弱）（OI 0.2k）
量化解读： 存量两侧均衡｜ATM IV 26.5%｜历史 Rank 4%（近端代理）｜IV/RV 0.70×（近似）｜期限正常（远月高于近端）

01-06（Activity LOW）仓位参考: Max Pain 75 ｜ Call Wall 78（+3.9%）（OI 0.2k） ｜ Put Wall 74（-1.5%）（OI 93）

01-08（Activity LOW）仓位参考: Max Pain 76 ｜ Call Wall 78（+3.9%，弱）（OI 9.2k） ｜ Put Wall 77（+2.5%，弱）（OI 2.6k）

01-11（Activity LOW）仓位参考: Max Pain 74 ｜ Call Wall 78（+3.9%，弱）（OI 33） ｜ Put Wall 74（-1.5%，弱）（OI 22）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2027-01-01/GDX_morning.json