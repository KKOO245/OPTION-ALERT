# 期权晚报 2026-12-11（快照 16:40 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-10 01:04） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 6P ΔOI +575（距现价 +1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## USAR---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 6.58 → 收盘 6.38（-3.0%） ｜ 今日高 6.65 ｜ 低 6.21 ｜ 昨收 6.51 → 收盘 6.38（-2.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.99 | OI比 0.22 | ATM IV 66.4% | Skew 21.5pp | Term 1.59 | ExpMove ±12.5%（近端） | Rank 4%
量化视角： IV 历史低位（Rank 4%，期权偏便宜）｜期限结构正常偏陡（Term 1.59）｜保护溢价显著（Skew 21.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.22）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.99×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.22×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±12.5% ｜ 12-24（13D）±15.7% ｜ 12-31（20D）±17.9% ｜ 01-08（28D）±22.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 212 / LOW 120 / INVALID 44
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 7（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 10.0P — Vol 11 | 最新价 $2.42 | OI 9094→19613 (ΔOI +10519张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10519张（+115.7% vs前日OI），连续性待观察（方向未知）
12-18 9.0P — Vol 10 | 最新价 $1.65 | OI 8076→14352 (ΔOI +6276张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6276张（+77.7% vs前日OI），连续性待观察（方向未知）
01-15 10.0C — Vol 137 | 最新价 $0.35 | OI 24000→24474 (ΔOI +474张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增474张（量数据缺失），以日内换手为主
01-15 28.0P — Vol 1 | 最新价 $14.35 | OI 0→120 (ΔOI +120张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增120张（量数据缺失），以日内换手为主
01-15 45.0P — Vol 70 | 最新价 $28.18 | OI 0→104 (ΔOI +104张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增104张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 17,493 张（Put 17,019 / Call 474），跨 2 个期限｜有实质成本保护 4 档（权利金 >$1，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -2 / P +0.6k ｜ Activity MEDIUM △ ｜ 7D（新行权价 P nan）
12-24  C +2 / P +9 ｜ Activity LOW ｜ 13D
12-31  C -0.1k / P +0 ｜ Activity LOW ｜ 20D（新行权价 C nan）
01-08  C +1 / P +1 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C 98.6k / P nan，今日变化ΔOI: C -2 / P +0.6k（新行权价 P nan），平值价格ATM: C $0.34 / P $0.46 ｜ ATM IV 105.1%，净 delta 敞口 -30k shares
Top ΔOI: P 6 +575
仓位参考: Max Pain 10 ｜ Call Wall 7（+9.7%，弱）（OI 2.4k） ｜ Put Wall 7（+9.7%，弱）（OI 4.3k）
量化解读： 存量两侧均衡｜ATM IV 105.1%｜历史 Rank 4%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 负 29,627 股

12-24（Activity LOW）仓位参考: Max Pain 7 ｜ Call Wall 6.5（+1.9%，弱）（OI 0.4k） ｜ Put Wall 7（+9.7%）（OI 0.2k）

12-31（Activity LOW）仓位参考: Max Pain 7 ｜ Call Wall 7（+9.7%，弱）（OI 0.2k） ｜ Put Wall 6（-6.0%，弱）（OI 0.1k）

01-08（Activity LOW）仓位参考: Max Pain 8 ｜ Put Wall 7（+9.7%，弱）（OI 64）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/USAR_evening.json