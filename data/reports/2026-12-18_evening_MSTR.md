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
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-24 60C ΔOI +18,056（距现价 +1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 54.0）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## MSTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 55.41 → 收盘 59.15（+6.7%） ｜ 今日高 59.34 ｜ 低 55.38 ｜ 昨收 58.80 → 收盘 59.15（+0.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.63 | OI比 0.54 | ATM IV 81.5% | Skew 16.0pp | Term 1.15 | ExpMove ±9.5%（近端） | Rank 49%
量化视角： IV 中性（Rank 49%）｜期限结构正常（Term 1.15）｜保护溢价显著（Skew 16.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.54）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.63×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±9.5% ｜ 12-31（13D）±14.1% ｜ 01-08（21D）±18.2% ｜ 01-15（28D）±20.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 26,542,738 | GEX Change vs 上次快照 3,848,465 | Flip: Candidates 53.96 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 76%（带内） ｜ IV 有效性: VALID 422 / LOW 193 / INVALID 565
结构观察区: ≈54（全链重定价，覆盖 76%，CONDITIONAL）
最近结构参考: Flip 54（现价高于该位 9.6%）
量化视角： 正 Gamma（2654万，无历史分位）｜正 Gamma 增强（+385万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 61（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 54（全链重定价，覆盖 76%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 54.0C — Vol 529 | 最新价 $6.30 | OI 1→11399 (ΔOI +11398张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11398张（+1139800.0% vs前日OI），连续性待观察（方向未知）
12-31 40.0P — Vol 6,033 | 最新价 $0.38 | OI 5806→16180 (ΔOI +10374张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10374张（+178.7% vs前日OI），连续性待观察（方向未知）
12-24 58.0C — Vol 733 | 最新价 $3.90 | OI 316→10532 (ΔOI +10216张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10216张（+3232.9% vs前日OI），连续性待观察（方向未知）
12-24 55.0C — Vol 2,395 | 最新价 $5.80 | OI 129→10171 (ΔOI +10042张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10042张（+7784.5% vs前日OI），连续性待观察（方向未知）
01-15 40.0P — Vol 1,631 | 最新价 $1.04 | OI 13904→21208 (ΔOI +7304张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7304张（+52.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 49,334 张（Put 17,678 / Call 31,656），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +70.3k / P +21.7k ｜ Activity HIGH ｜ 6D
12-31  C +3.0k / P +7.6k ｜ Activity HIGH ｜ 13D
01-08  C +0.8k / P +2.3k ｜ Activity HIGH ｜ 21D
01-15  C +2.2k / P +1.3k ｜ Activity MEDIUM △ ｜ 28D

📆 12-24 Forward Structure
存量OI: C 146.1k / P 98.1k，今日变化ΔOI: C +70.3k / P +21.7k，平值价格ATM: C $2.86 / P $2.75 ｜ ATM IV 93.5%，净 delta 敞口 2.3M shares
Top ΔOI: C 60 +18,056 ｜ C 63 +13,441 ｜ C 59 +9,559
仓位参考: Max Pain 57 ｜ Call Wall 60（+1.4%，弱）（OI 19.7k） ｜ Put Wall 55（-7.0%，弱）（OI 7.3k）
量化解读： 存量 Call 重｜ATM IV 93.5%｜历史 Rank 49%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 2,251,735 股

📆 12-31 Forward Structure
存量OI: C 33.3k / P 73.5k，今日变化ΔOI: C +3.0k / P +7.6k，平值价格ATM: C $4.20 / P $4.15 ｜ ATM IV 88.8%，净 delta 敞口 107k shares
Top ΔOI: P 40 +5,598 ｜ C 62 +722
仓位参考: Max Pain 65 ｜ Call Wall 65（+9.9%，弱）（OI 4.2k） ｜ Put Wall 55（-7.0%，弱）（OI 5.4k）
量化解读： 存量 Put 重｜ATM IV 88.8%｜历史 Rank 49%（近端代理）｜IV/RV 0.96×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 107,157 股

📆 01-08 Forward Structure
存量OI: C 16.9k / P 34.1k，今日变化ΔOI: C +0.8k / P +2.3k，平值价格ATM: C $4.75 / P $6.00 ｜ ATM IV 92.8%，净 delta 敞口 -42k shares
Top ΔOI: P 45 +715 ｜ C 75 +636
仓位参考: Max Pain 65 ｜ Call Wall 65（+9.9%）（OI 5.9k） ｜ Put Wall 60（+1.4%，弱）（OI 1.9k）
量化解读： 存量 Put 重｜ATM IV 92.8%｜历史 Rank 49%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 负 41,683 股

01-15（MEDIUM △）Top ΔOI: 120P -2,896 ｜ 45P +1,917
01-15（MEDIUM △）仓位参考: Max Pain 85 ｜ Put Wall 60（+1.4%，弱）（OI 10.6k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/MSTR_evening.json