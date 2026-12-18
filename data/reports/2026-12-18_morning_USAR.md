# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $727.25 ｜ QQQ $677.90
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-17 01:04） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## USAR---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 4.95 → 今开 4.76（-3.8%） | 较昨收变动（含盘初走势） ｜ 今日高 5.02 ｜ 低 4.75

Options: P/C成交量 0.33 | OI比 0.64 | ATM IV 92.2% | Skew 29.4pp | Term 1.18 | ExpMove ±11.1%（近端） | Rank 23%
量化视角： IV 历史低位（Rank 23%，期权偏便宜）｜期限结构正常偏陡（Term 1.18）｜保护溢价显著（Skew 29.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.64）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.33×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.64×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±11.1% ｜ 12-31（13D）±16.8% ｜ 01-08（21D）±21.5% ｜ 01-15（28D）±23.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 191 / LOW 120 / INVALID 38
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 10（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 6.5C — Vol 1,000 | 最新价 $0.01 | OI 395→1682 (ΔOI +1287张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1287张（+325.8% vs前日OI），连续性待观察（方向未知）
01-15 7.0P — Vol 12 | 最新价 $2.20 | OI 2520→3660 (ΔOI +1140张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1140张（+45.2% vs前日OI），连续性待观察（方向未知）
12-24 6.0C — Vol 819 | 最新价 $0.05 | OI 49→888 (ΔOI +839张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增839张（+1712.2% vs前日OI），连续性待观察（方向未知）
12-31 5.5C — Vol 221 | 最新价 $0.22 | OI 42→793 (ΔOI +751张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增751张（+1788.1% vs前日OI），连续性待观察（方向未知）
01-15 6.0P — Vol 26 | 最新价 $1.35 | OI 3328→3981 (ΔOI +653张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增653张（+19.6% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,670 张（Put 1,793 / Call 2,877），跨 4 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +1.2k / P +0.7k ｜ Activity HIGH ｜ 6D
12-31  C +0.6k / P -1 ｜ Activity MEDIUM △ ｜ 13D
01-08  C +0 / P +0.2k ｜ Activity HIGH ｜ 21D
01-15  C -0.4k / P +1.0k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 6.5k / P 2.8k，今日变化ΔOI: C +1.2k / P +0.7k，平值价格ATM: C $0.19 / P $0.35 ｜ ATM IV 103.1%，净 delta 敞口 -16k shares
Top ΔOI: P 4 +325
仓位参考: Max Pain 6 ｜ Put Wall 5（+2.5%）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 103.1%｜历史 Rank 23%（近端代理）｜IV/RV 0.87×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 15,549 股

12-31（MEDIUM △）仓位参考: Max Pain 6

📆 01-08 Forward Structure
存量OI: C 1.7k / P 1.0k，今日变化ΔOI: C +0 / P +0.2k，平值价格ATM: C $0.49 / P $0.56 ｜ ATM IV 109.8%，净 delta 敞口 -15k shares
仓位参考: Max Pain 6 ｜ Put Wall 5（+2.5%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 109.8%｜历史 Rank 23%（近端代理）｜IV/RV 0.93×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 15,004 股

📆 01-15 Forward Structure
存量OI: C 179.0k / P 111.7k，今日变化ΔOI: C -0.4k / P +1.0k，平值价格ATM: C $0.53 / P $0.62 ｜ ATM IV 108.4%，净 delta 敞口 -62k shares
Top ΔOI: P 7 +1,140 ｜ P 12 -820 ｜ P 6 +653
仓位参考: Max Pain 10
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 108.4%｜历史 Rank 23%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 负 62,254 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/USAR_morning.json