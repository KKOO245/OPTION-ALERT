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


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 85.94 → 今开 87.88（+2.3%） | 较昨收变动（含盘初走势） ｜ 今日高 89.27 ｜ 低 84.90

Options: P/C成交量 1.11 | OI比 0.48 | ATM IV 85.1% | Skew 4.5pp | Term 1.08 | ExpMove ±10.2%（近端） | Rank 16%
量化视角： IV 历史低位（Rank 16%，期权偏便宜）｜期限结构正常（Term 1.08）｜保护溢价中性（Skew 4.5pp）｜存量 Call 偏重（OI比 0.48）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.11×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.48×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（7D）±10.2% ｜ 01-15（14D）±14.3% ｜ 01-22（21D）±17.5% ｜ 01-29（28D）±20.9%
环境背景（描述性，不判方向）: 相对 XLK 1D -1.20pp / 5D -7.54pp / 20D -15.35pp
   ⇒ IV–VIX Spread: +67.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -4,068,936 | GEX Change vs 上次快照 -589,817 | Flip: Primary Flip: 90.03（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 306 / LOW 93 / INVALID 133
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 90.03（全链重定价，覆盖 100%）
最近结构参考: Flip 90（现价低于该位 5.4%）
量化视角： 负 Gamma（407万，无历史分位）｜负 Gamma 加深（59万）｜现价位于 Flip 下方 5.37%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 92（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 100%）。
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
存量OI: C 24.9k / P 11.9k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $4.90 / P $3.80 ｜ ATM IV 85.1%
仓位参考: Max Pain 92 ｜ Put Wall 80（-6.1%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 85.1%｜历史 Rank 16%（近端代理）｜IV/RV 0.97×（近似）｜期限正常（远月高于近端）

01-15（Activity LOW）仓位参考: Max Pain 95 ｜ Call Wall 80（-6.1%，弱）（OI 6.1k） ｜ Put Wall 80（-6.1%，弱）（OI 11.9k）

01-22（Activity LOW）仓位参考: Max Pain 95 ｜ Call Wall 90（+5.6%，弱）（OI 0.3k） ｜ Put Wall 80（-6.1%，弱）（OI 0.8k）

01-29（Activity LOW）仓位参考: Max Pain 100 ｜ Put Wall 80（-6.1%，弱）（OI 0.9k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.6% ｜ 超额 +1.5pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2027-01-01/NBIS_morning.json