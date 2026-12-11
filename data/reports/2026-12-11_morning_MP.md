# 期权晨报 2026-12-11（快照 10:20 ET）

📊 市场环境

SPY $704.45 ｜ QQQ $637.61
VIX 25.71 ↓2.0%（5D +18.6%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.0（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 35C ΔOI +100（距现价 +0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## MP---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 36.29 → 今开 36.54（+0.7%） | 较昨收变动（含盘初走势） ｜ 今日高 36.77 ｜ 低 34.91

Options: P/C成交量 3.46 | OI比 0.37 | ATM IV 69.4% | Skew 30.2pp | Term 1.04 | ExpMove ±10.3%（近端） | Rank 52%
量化视角： IV 中性（Rank 52%）｜期限结构正常（Term 1.04）｜保护溢价显著（Skew 30.2pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.37）+ 当日成交偏 Put（P/C量 3.46）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 3.46×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.37×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±10.3% ｜ 12-24（13D）±9.9% ｜ 12-31（20D）±21.5% ｜ 01-08（28D）±16.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 325 / LOW 102 / INVALID 26
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 38（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 30.5P — Vol 280 | 最新价 $0.13 | OI 50→281 (ΔOI +231张) | ΔOI/Volume 82.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增231张（+462.0% vs前日OI），连续性待观察（方向未知）
12-18 35.5C — Vol 115 | 最新价 $2.22 | OI 208→308 (ΔOI +100张) | ΔOI/Volume 87.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增100张（+48.1% vs前日OI），连续性待观察（方向未知）
01-15 130.0C — Vol 1 | 最新价 $0.01 | OI 1478→1578 (ΔOI +100张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增100张（+6.8% vs前日OI），值得跟踪（方向未知）
12-11 33.0P — Vol 211 | 最新价 $0.02 | OI 263→331 (ΔOI +68张) | ΔOI/Volume 32.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增68张（+25.9% vs前日OI），连续性待观察（方向未知）
12-24 39.5P — Vol 0 | 最新价 $2.77 | OI 0→46 (ΔOI +46张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增46张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 545 张（Put 345 / Call 200），跨 4 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 10.7k / P 3.9k，今日成交量: C 0.4k / P 1.3k，平值价格ATM: C $0.49 / P $0.51 ｜ ATM IV 69.4%，预期波动 ±2.8%，Max Pain 38
Top ΔOI: P 33 +68 ｜ P 43 -23 ｜ P 38 +19

📆 Forward Expiration Structure

12-18  C +0.1k / P +0.2k ｜ Activity LOW ｜ 7D（新行权价 C nan / P nan）
12-24  C +1 / P +9 ｜ Activity LOW ｜ 13D（新行权价 C nan / P nan）
12-31  C +0 / P +0 ｜ Activity LOW ｜ 20D（新行权价 C nan / P nan）
01-08  C +20 / P +0 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +0.1k / P +0.2k（新行权价 C nan / P nan），平值价格ATM: C $2.22 / P $1.39 ｜ ATM IV 68.7%，净 delta 敞口 3k shares
Top ΔOI: C 35 +100
仓位参考: Max Pain 40 ｜ Put Wall 35（-0.5%）（OI 6.9k）
量化解读： ATM IV 68.7%｜历史 Rank 52%（近端代理）｜IV/RV 1.07×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 3,119 股

12-24（Activity LOW）仓位参考: Max Pain 41

12-31（Activity LOW）仓位参考: Max Pain 40 ｜ Put Wall 33（-6.2%，弱）（OI 93）

01-08（Activity LOW）仓位参考: Max Pain 40 ｜ Put Wall 32（-9.0%，弱）（OI nan）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/MP_morning.json