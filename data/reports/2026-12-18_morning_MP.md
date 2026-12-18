# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $726.59 ｜ QQQ $675.51
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## MP---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 33.20 → 今开 32.57（-1.9%） | 较昨收变动（含盘初走势） ｜ 今日高 34.25 ｜ 低 32.55

Options: P/C成交量 0.14 | OI比 0.37 | ATM IV 65.4% | Skew 23.5pp | Term 0.99 | ExpMove ±6.6%（近端） | Rank 45%
量化视角： IV 中性（Rank 45%）｜期限结构正常（Term 0.99）｜保护溢价显著（Skew 23.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.37）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.14×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.37×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±6.6% ｜ 12-31（13D）±10.5% ｜ 01-08（21D）±12.0% ｜ 01-15（28D）±15.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 259 / LOW 105 / INVALID 27
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 40（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 33.5C — Vol 309 | 最新价 $0.36 | OI 26→386 (ΔOI +360张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增360张（+1384.6% vs前日OI），值得跟踪（方向未知）
01-15 110.0C — Vol 64 | 最新价 $0.01 | OI 970→1138 (ΔOI +168张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增168张（+17.3% vs前日OI），值得跟踪（方向未知）
12-24 34.0C — Vol 75 | 最新价 $1.20 | OI 16→140 (ΔOI +124张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增124张（+775.0% vs前日OI），值得跟踪（方向未知）
12-18 33.0C — Vol 71 | 最新价 $0.53 | OI 229→347 (ΔOI +118张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增118张（+51.5% vs前日OI），值得跟踪（方向未知）
12-18 32.5P — Vol 136 | 最新价 $0.31 | OI 182→298 (ΔOI +116张) | ΔOI/Volume 85.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增116张（+63.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 886 张（Put 116 / Call 770），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0.2k / P +71 ｜ Activity HIGH ｜ 6D
12-31  C +0.1k / P +49 ｜ Activity HIGH ｜ 13D
01-08  C +71 / P +0.1k ｜ Activity HIGH ｜ 21D
01-15  C +0.2k / P -0.2k ｜ Activity MEDIUM △ ｜ 28D

📆 12-24 Forward Structure
存量OI: C 2.5k / P 3.7k，今日变化ΔOI: C +0.2k / P +71，平值价格ATM: C $1.20 / P $1.04 ｜ ATM IV 64.1%，净 delta 敞口 5k shares
Top ΔOI: C 34 +124 ｜ P 32 +54
仓位参考: Max Pain 39 ｜ Call Wall 34（-0.1%，弱）（OI 0.1k） ｜ Put Wall 31（-8.9%）（OI 2.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 64.1%｜历史 Rank 45%（近端代理）｜IV/RV 1.14×（近似）｜净 delta 敞口 正 4,810 股

📆 12-31 Forward Structure
存量OI: C 2.0k / P 0.8k，今日变化ΔOI: C +0.1k / P +49，平值价格ATM: C $2.00 / P $1.57 ｜ ATM IV 61.7%，净 delta 敞口 6k shares
Top ΔOI: C 35 +96 ｜ C 34 +61 ｜ P 37 +45
仓位参考: Max Pain 37 ｜ Call Wall 35（+2.9%，弱）（OI 0.1k） ｜ Put Wall 35（+2.9%）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 61.7%｜历史 Rank 45%（近端代理）｜IV/RV 1.10×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 5,521 股

📆 01-08 Forward Structure
存量OI: C 1.0k / P 0.7k，今日变化ΔOI: C +71 / P +0.1k，平值价格ATM: C $1.89 / P $2.20 ｜ ATM IV 64.4%，净 delta 敞口 -7k shares
Top ΔOI: P 33 +61 ｜ P 43 +57
仓位参考: Max Pain 40 ｜ Put Wall 33（-3.0%）（OI 0.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 64.4%｜历史 Rank 45%（近端代理）｜IV/RV 1.15×（近似）｜净 delta 敞口 负 6,564 股

01-15（MEDIUM △）Top ΔOI: 35P -141 ｜ 45P -102
01-15（MEDIUM △）仓位参考: Max Pain 42 ｜ Call Wall 35（+2.9%，弱）（OI 3.2k） ｜ Put Wall 35（+2.9%，弱）（OI 6.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/MP_morning.json