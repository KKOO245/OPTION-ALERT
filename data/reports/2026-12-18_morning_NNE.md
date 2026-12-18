# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $727.25 ｜ QQQ $677.90
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## NNE---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NNE  昨收 7.04 → 今开 6.85（-2.7%） | 较昨收变动（含盘初走势） ｜ 今日高 7.39 ｜ 低 6.82

Options: P/C成交量 0.79 | OI比 0.42 | ATM IV 119.5% | Skew -37.4pp | Term 0.75 | ExpMove ±10.1%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜Put 保护异常便宜（Skew -37.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.42）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.79×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.42×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±10.1% ｜ 12-31（13D）±15.3% ｜ 01-08（21D）±20.7% ｜ 01-15（28D）±23.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 137 / LOW 114 / INVALID 30
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 8.0C — Vol 2 | 最新价 $0.02 | OI 32→438 (ΔOI +406张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增406张（+1268.8% vs前日OI），值得跟踪（方向未知）
12-24 6.0P — Vol 44 | 最新价 $0.12 | OI 3→47 (ΔOI +44张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增44张（+1466.7% vs前日OI），连续性待观察（方向未知）
01-15 65.0P — Vol 39 | 最新价 $39.50 | OI 0→40 (ΔOI +40张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增40张（量数据缺失），以日内换手为主
01-22 7.5C — Vol 3 | 最新价 $0.50 | OI 0→6 (ΔOI +6张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增6张（量数据缺失），以日内换手为主
12-18 5.0C — Vol 1 | 最新价 $1.73 | OI 1→3 (ΔOI +2张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增2张（+200.0% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 498 张（Put 84 / Call 414），跨 4 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0 / P +44 ｜ Activity MEDIUM △ ｜ 6D
12-31  C +0 / P -7 ｜ Activity LOW ｜ 13D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 21D
01-15  C +0 / P -1.7k ｜ Activity MEDIUM △ ｜ 28D

📆 12-24 Forward Structure
存量OI: C 0.3k / P 0.3k，今日变化ΔOI: C +0 / P +44，平值价格ATM: C $0.53 / P $0.20 ｜ ATM IV 77.9%，净 delta 敞口 -554 shares
仓位参考: Max Pain 11
量化解读： 存量两侧均衡｜ATM IV 77.9%｜历史 Rank 70%（近端代理）｜IV/RV 0.88×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 554 股

12-31（Activity LOW）仓位参考: Max Pain 9

01-08（Activity LOW）仓位参考: Max Pain 8 ｜ Put Wall 7（-3.4%，弱）（OI 7）

01-15（MEDIUM △）Top ΔOI: 14P -1,506
01-15（MEDIUM △）仓位参考: Max Pain 14

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/NNE_morning.json