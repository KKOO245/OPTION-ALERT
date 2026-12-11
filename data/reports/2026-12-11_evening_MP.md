# 期权晚报 2026-12-11（快照 16:40 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## MP---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 36.54 → 收盘 35.23（-3.6%） ｜ 今日高 36.77 ｜ 低 34.62 ｜ 昨收 36.29 → 收盘 35.23（-2.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 2.03 | OI比 0.37 | ATM IV 29.5% | Skew -70.3pp | Term 2.21 | ExpMove ±7.9%（近端） | Rank 40%
量化视角： IV 中性（Rank 40%）｜期限结构正常偏陡（Term 2.21）｜Put 保护异常便宜（Skew -70.3pp，Put IV < Call IV）｜⚠️ 重点观察：存量 Call 重（OI比 0.37）+ 当日成交偏 Put（P/C量 2.03）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 2.03×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.37×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±7.9% ｜ 12-24（13D）±9.8% ｜ 12-31（20D）±13.5% ｜ 01-08（28D）±16.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 316 / LOW 111 / INVALID 26
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 38（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 70.0C — Vol 2 | 最新价 $0.04 | OI 10772→10873 (ΔOI +101张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增101张（量数据缺失），以日内换手为主
12-24 28.0P — Vol 1 | 最新价 $0.16 | OI 53→138 (ΔOI +85张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增85张（+160.4% vs前日OI），值得跟踪（方向未知）
12-24 43.0P — Vol 29 | 最新价 $7.10 | OI 126→170 (ΔOI +44张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增44张（+34.9% vs前日OI），值得跟踪（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 230 张（Put 129 / Call 101），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +0.1k / P +0.2k ｜ Activity LOW ｜ 7D（新行权价 C nan / P nan）
12-24  C +1 / P +9 ｜ Activity LOW ｜ 13D（新行权价 C nan / P nan）
12-31  C +0 / P +0 ｜ Activity LOW ｜ 20D（新行权价 C nan / P nan）
01-08  C +20 / P +0 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +0.1k / P +0.2k（新行权价 C nan / P nan），平值价格ATM: C $1.49 / P $1.29 ｜ ATM IV 66.8%，净 delta 敞口 6k shares
Top ΔOI: C 35 +100
仓位参考: Max Pain 40 ｜ Put Wall 35（-0.7%）（OI 6.9k）
量化解读： ATM IV 66.8%｜历史 Rank 40%（近端代理）｜IV/RV 1.04×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 5,535 股

12-24（Activity LOW）仓位参考: Max Pain 41

12-31（Activity LOW）仓位参考: Max Pain 40 ｜ Put Wall 33（-6.3%，弱）（OI 93）

01-08（Activity LOW）仓位参考: Max Pain 40 ｜ Put Wall 32（-9.2%，弱）（OI nan）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/MP_evening.json