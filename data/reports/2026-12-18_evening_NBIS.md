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
🟡 **近现价集中开仓**: 12-24 105C ΔOI +535（距现价 -1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 92.6）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 100.25 → 收盘 106.17（+5.9%） ｜ 今日高 106.78 ｜ 低 100.16 ｜ 昨收 102.34 → 收盘 106.17（+3.7%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-25，窗口结束前不做对错判定）

Options: P/C成交量 0.48 | OI比 0.52 | ATM IV 129.5% | Skew 29.3pp | Term 0.72 | ExpMove ±8.7%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价显著（Skew 29.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.52）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.48×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±8.7% ｜ 12-31（13D）±13.1% ｜ 01-08（21D）±17.1% ｜ 01-15（28D）±20.2%
   ⇒ IV–VIX Spread: +112.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 15,447,151 | GEX Change vs 上次快照 -4,919,056 | Flip: Candidates 92.61 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 76%（带内） ｜ IV 有效性: VALID 427 / LOW 113 / INVALID 328
结构观察区: ≈93（全链重定价，覆盖 76%，CONDITIONAL）
最近结构参考: Flip 93（现价高于该位 14.6%）
量化视角： 正 Gamma（1545万，无历史分位）｜正 Gamma 减弱（492万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 96（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 93（全链重定价，覆盖 76%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 90.0C — Vol 2,447 | 最新价 $18.65 | OI 3110→5802 (ΔOI +2692张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2692张（+86.6% vs前日OI），连续性待观察（方向未知）
01-15 140.0C — Vol 558 | 最新价 $2.31 | OI 5013→5838 (ΔOI +825张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增825张（+16.5% vs前日OI），值得跟踪（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 3,517 张（Put 0 / Call 3,517），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +2.9k / P +2.8k ｜ Activity HIGH ｜ 6D
12-31  C +1.7k / P +0.8k ｜ Activity HIGH ｜ 13D
01-08  C +1.8k / P -0.4k ｜ Activity HIGH ｜ 21D
01-15  C +1.3k / P +0.7k ｜ Activity MEDIUM △ ｜ 28D

📆 12-24 Forward Structure
存量OI: C 30.2k / P 17.0k，今日变化ΔOI: C +2.9k / P +2.8k，平值价格ATM: C $4.72 / P $4.53 ｜ ATM IV 84.4%，净 delta 敞口 -17k shares
Top ΔOI: P 100 +1,267 ｜ C 105 +535 ｜ C 106 +523
仓位参考: Max Pain 96 ｜ Call Wall 110（+3.6%）（OI 4.4k） ｜ Put Wall 100（-5.8%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 84.4%｜历史 Rank 74%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 17,047 股

📆 12-31 Forward Structure
存量OI: C 22.0k / P 12.3k，今日变化ΔOI: C +1.7k / P +0.8k，平值价格ATM: C $7.20 / P $6.68 ｜ ATM IV 85.3%，净 delta 敞口 34k shares
Top ΔOI: C 105 +257
仓位参考: Max Pain 96 ｜ Call Wall 105（-1.1%，弱）（OI 2.0k） ｜ Put Wall 100（-5.8%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 85.3%｜历史 Rank 74%（近端代理）｜IV/RV 0.73×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 34,141 股

📆 01-08 Forward Structure
存量OI: C 7.1k / P 4.0k，今日变化ΔOI: C +1.8k / P -0.4k，平值价格ATM: C $9.75 / P $8.45 ｜ ATM IV 88.8%，净 delta 敞口 44k shares
Top ΔOI: P 90 -380
仓位参考: Max Pain 95 ｜ Call Wall 105（-1.1%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 88.8%｜历史 Rank 74%（近端代理）｜IV/RV 0.76×（近似）｜净 delta 敞口 正 44,141 股

01-15（MEDIUM △）Top ΔOI: 90C -1,377 ｜ 110C +1,140
01-15（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 100（-5.8%，弱）（OI 8.7k） ｜ Put Wall 100（-5.8%，弱）（OI 9.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/NBIS_evening.json