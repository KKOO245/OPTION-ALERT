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
🟡 **近现价集中开仓**: 12-24 155C ΔOI +1,099（距现价 +4.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 130.1）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SOXX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 145.65 → 收盘 148.74（+2.1%） ｜ 今日高 148.79 ｜ 低 143.20 ｜ 昨收 148.78 → 收盘 148.74（-0.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-25，窗口结束前不做对错判定）

Options: P/C成交量 0.16 | OI比 0.54 | ATM IV 132.3% | Skew 99.2pp | Term 0.37 | ExpMove ±4.5%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.37，近月 IV 高于远月）｜保护溢价显著（Skew 99.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.54）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.16×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±4.5% ｜ 12-31（13D）±6.5% ｜ 01-08（21D）±8.6% ｜ 01-15（28D）±12.9%
   ⇒ IV–VIX Spread: +114.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 58,069,758 | GEX Change vs 上次快照 -37,850,061 | Flip: Candidates 130.12 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 70%（带内） ｜ IV 有效性: VALID 422 / LOW 267 / INVALID 637
结构观察区: ≈130（全链重定价，覆盖 70%，CONDITIONAL）
最近结构参考: Flip 130（现价高于该位 14.3%）
量化视角： 正 Gamma（5807万，无历史分位）｜正 Gamma 减弱（3785万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 142（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 130（全链重定价，覆盖 70%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 141.67C — Vol 30 | 最新价 $12.99 | OI 314→72183 (ΔOI +71869张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增71869张（+22888.2% vs前日OI），连续性待观察（方向未知）
01-15 160.0C — Vol 12,816 | 最新价 $4.11 | OI 21517→93259 (ΔOI +71742张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增71742张（+333.4% vs前日OI），连续性待观察（方向未知）
01-15 140.0C — Vol 1,365 | 最新价 $14.14 | OI 8482→8906 (ΔOI +424张) | ΔOI/Volume 31.1% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增424张（+5.0% vs前日OI），值得跟踪（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 144,035 张（Put 0 / Call 144,035），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +2.1k / P +0.2k ｜ Activity HIGH ｜ 6D
12-31  C +2.1k / P +2.8k ｜ Activity HIGH ｜ 13D
01-08  C +0.1k / P +0.3k ｜ Activity MEDIUM △ ｜ 21D
01-15  C +7.1k / P -3.5k ｜ Activity MEDIUM △ ｜ 28D

📆 12-24 Forward Structure
存量OI: C 36.9k / P 33.3k，今日变化ΔOI: C +2.1k / P +0.2k，平值价格ATM: C $3.00 / P $3.70 ｜ ATM IV 44.1%，净 delta 敞口 29k shares
Top ΔOI: C 155 +1,099 ｜ P 135 +303
仓位参考: Max Pain 131
量化解读： 存量两侧均衡｜ATM IV 44.1%｜历史 Rank 100%（近端代理）｜IV/RV 0.59×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 28,719 股

📆 12-31 Forward Structure
存量OI: C 19.7k / P 15.9k，今日变化ΔOI: C +2.1k / P +2.8k，平值价格ATM: C $4.50 / P $5.15 ｜ ATM IV 41.8%，净 delta 敞口 36k shares
Top ΔOI: P 125 +1,973 ｜ C 149 +1,306 ｜ C 160 +652
仓位参考: Max Pain 140 ｜ Call Wall 140（-5.9%，弱）（OI 3.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 41.8%｜历史 Rank 100%（近端代理）｜IV/RV 0.56×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 36,361 股

01-08（MEDIUM △）Top ΔOI: 143P +263 ｜ 146C +67
01-08（MEDIUM △）仓位参考: Max Pain 138 ｜ Call Wall 143（-3.9%，弱）（OI 0.3k）

01-15（MEDIUM △）Top ΔOI: 150C +5,839 ｜ 123P -1,444
01-15（MEDIUM △）仓位参考: Max Pain 142 ｜ Call Wall 141.67（-4.8%，弱）（OI 72.2k） ｜ Put Wall 150（+0.8%，弱）（OI 12.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/SOXX_evening.json