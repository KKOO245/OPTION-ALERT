# 期权晨报 2026-12-11（快照 11:06 ET）

📊 市场环境

SPY $706.85 ｜ QQQ $640.57
VIX 24.00 ↓8.5%（5D +10.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 156.48 → 今开 156.69（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 157.98 ｜ 低 155.52

Options: P/C成交量 4.22 | OI比 1.73 | ATM IV 64.9% | Skew -1.8pp | Term 0.59 | ExpMove ±4.2%（近端） | Rank 99%
量化视角： IV 历史高位（Rank 99%，期权偏贵）｜期限结构倒挂（Term 0.59，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.8pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 4.22）——观察点，非方向信号
   ⇒ Put/Call Volume: 4.22×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.73×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±4.2% ｜ 12-24（13D）±6.7% ｜ 12-31（20D）±9.8% ｜ 01-08（28D）±7.9%
   ⇒ IV–VIX Spread: +40.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 508 / LOW 206 / INVALID 68
结构观察区: NO_CROSS
Put Wall 150（弱结构｜现价高于该位 5.1%）
最近结构参考: Put Wall 150（现价高于该位 5.1%）
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 160（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 175.0C — Vol 473 | 最新价 $0.39 | OI 83→832 (ΔOI +749张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增749张（+902.4% vs前日OI），连续性待观察（方向未知）
01-15 181.0C — Vol 2 | 最新价 $0.51 | OI 102→374 (ΔOI +272张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增272张（+266.7% vs前日OI），值得跟踪（方向未知）
01-15 182.0C — Vol 22 | 最新价 $0.62 | OI 518→598 (ΔOI +80张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增80张（+15.4% vs前日OI），值得跟踪（方向未知）
12-18 162.0C — Vol 30 | 最新价 $1.29 | OI 458→504 (ΔOI +46张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增46张（量数据缺失），以日内换手为主
01-15 154.0P — Vol 210 | 最新价 $5.00 | OI 188→227 (ΔOI +39张) | ΔOI/Volume 18.6% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增39张（+20.7% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 1,186 张（Put 39 / Call 1,147），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 16.2k / P 28.1k，今日成交量: C 0.8k / P 3.3k，平值价格ATM: C $0.87 / P $1.55 ｜ ATM IV 64.9%，预期波动 ±1.5%，Max Pain 160
Top ΔOI: C 160 -11 ｜ P 156 -4 ｜ P 146 -1

📆 Forward Expiration Structure

12-18  C +67 / P -73 ｜ Activity LOW ｜ 7D（新行权价 C nan / P nan）
12-24  C +0 / P +0 ｜ Activity LOW ｜ 13D（新行权价 C nan / P nan）
12-31  C +0.7k / P +0 ｜ Activity HIGH ｜ 20D（新行权价 C nan / P nan）
01-08  C +0 / P +0 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +67 / P -73（新行权价 C nan / P nan），平值价格ATM: C $2.46 / P $4.13 ｜ ATM IV 40.5%，净 delta 敞口 10k shares
Top ΔOI: P 174 -78 ｜ C 162 +46 ｜ C 148 +20
仓位参考: Max Pain 144 ｜ Put Wall 150（-4.9%，弱）（OI 5.4k）
量化解读： ATM IV 40.5%｜历史 Rank 99%（近端代理）｜IV/RV 1.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 10,242 股

12-24（Activity LOW）仓位参考: Max Pain 153 ｜ Call Wall 155（-1.7%）（OI 0.3k） ｜ Put Wall 148（-6.2%，弱）（OI 0.2k）

📆 12-31 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +0.7k / P +0（新行权价 C nan / P nan），平值价格ATM: C $8.50 / P $6.95 ｜ ATM IV 38.0%，净 delta 敞口 9k shares
仓位参考: Max Pain 159 ｜ Put Wall 150（-4.9%，弱）（OI 0.3k）
量化解读： ATM IV 38.0%｜历史 Rank 99%（近端代理）｜IV/RV 1.06×（近似）｜净 delta 敞口 正 9,471 股

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 159（+0.8%，弱）（OI 41） ｜ Put Wall 148（-6.2%，弱）（OI 62）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/XBI_morning.json