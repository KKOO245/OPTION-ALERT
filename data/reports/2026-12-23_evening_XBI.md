# 期权晚报 2026-12-23（快照 16:40 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓7.8%（5D -38.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 158P ΔOI -527（距现价 +0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 160C ΔOI -246 占该期限总 OI 13.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## XBI---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 156.00 → 收盘 157.14（+0.7%） ｜ 今日高 157.31 ｜ 低 154.28 ｜ 昨收 155.50 → 收盘 157.14（+1.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.68 | OI比 1.84 | ATM IV 30.4% | Skew 3.6pp | Term 1.02 | ExpMove ±1.9%（近端） | Rank 31%
量化视角： IV 中性（Rank 31%）｜期限结构正常（Term 1.02）｜保护溢价中性（Skew 3.6pp）｜当日成交偏 Put（P/C量 1.68）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.68×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.84×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±1.9% ｜ 12-31（8D）±2.8% ｜ 01-08（16D）±5.4% ｜ 01-15（23D）±5.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -4,431,377 | GEX Change vs 上次快照 4,717,870 | Flip: Primary Flip: 158.75（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 293 / LOW 176 / INVALID 54
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 158.75（全链重定价，覆盖 93%）
Put Wall 150（弱结构｜现价高于该位 4.8%）
最近结构参考: Flip 159（现价低于该位 1.0%）
量化视角： 负 Gamma（443万，无历史分位）｜负 Gamma 缓解（+472万）｜现价位于 Flip 下方 1.01%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 159（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 158.0P — Vol 888 | 最新价 $2.44 | OI 3123→3789 (ΔOI +666张) | ΔOI/Volume 75.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增666张（+21.3% vs前日OI），连续性待观察（方向未知）
12-24 151.0P — Vol 201 | 最新价 $0.06 | OI 104→181 (ΔOI +77张) | ΔOI/Volume 38.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增77张（+74.0% vs前日OI），连续性待观察（方向未知）
01-15 152.0P — Vol 417 | 最新价 $2.43 | OI 1398→1438 (ΔOI +40张) | ΔOI/Volume 9.6% | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增仓仅占量9.6%，以日内换手为主
01-15 155.0P — Vol 1,010 | 最新价 $3.45 | OI 3682→3716 (ΔOI +34张) | ΔOI/Volume 3.4% | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增仓仅占量3.4%，以日内换手为主
12-31 153.0P — Vol 4 | 最新价 $1.15 | OI 98→111 (ΔOI +13张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增13张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 830 张（Put 830 / Call 0），跨 3 个期限｜近端保护（5 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +6 / P -0.3k ｜ Activity MEDIUM △ ｜ 1D
12-31  C +0.1k / P +7 ｜ Activity HIGH ｜ 8D
01-08  C -0.2k / P +5 ｜ Activity MEDIUM △ ｜ 16D
01-15  C -3 / P -0.4k ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 3.6k / P 6.6k，今日变化ΔOI: C +6 / P -0.3k，平值价格ATM: C $0.85 / P $2.09 ｜ ATM IV 30.4%，净 delta 敞口 25k shares
Top ΔOI: P 158 -527 ｜ P 156 +185
仓位参考: Max Pain 158 ｜ Call Wall 160（+1.8%）（OI 0.9k） ｜ Put Wall 158（+0.5%）（OI 3.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 30.4%｜历史 Rank 31%（近端代理）｜IV/RV 1.26×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 25,286 股

📆 12-31 Forward Structure
存量OI: C 2.6k / P 3.5k，今日变化ΔOI: C +0.1k / P +7，平值价格ATM: C $2.11 / P $2.35 ｜ ATM IV 28.0%，净 delta 敞口 4k shares
Top ΔOI: C 160 +132 ｜ P 153 +4 ｜ P 157 +3
仓位参考: Max Pain 160 ｜ Call Wall 160（+1.8%，弱）（OI 0.2k） ｜ Put Wall 155（-1.4%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 28.0%｜历史 Rank 31%（近端代理）｜IV/RV 1.16×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 3,999 股

01-08（MEDIUM △）Top ΔOI: 160C -246 ｜ 144P +4
01-08（MEDIUM △）仓位参考: Max Pain 158 ｜ Call Wall 160（+1.8%）（OI 0.3k） ｜ Put Wall 155（-1.4%，弱）（OI 0.1k）

01-15（MEDIUM △）Top ΔOI: 155P -700 ｜ 159P +290
01-15（MEDIUM △）仓位参考: Max Pain 150 ｜ Call Wall 165（+5.0%，弱）（OI 5.0k） ｜ Put Wall 150（-4.5%，弱）（OI 7.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/XBI_evening.json