# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## NNE---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 7.82 → 收盘 7.53（-3.7%） ｜ 今日高 7.87 ｜ 低 7.38 ｜ 昨收 7.80 → 收盘 7.53（-3.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.73 | OI比 0.30 | ATM IV 89.8% | Skew 4.3pp | Term 0.98 | ExpMove ±5.3%（近端） | Rank 25%
量化视角： IV 历史低位（Rank 25%，期权偏便宜）｜期限结构正常（Term 0.98）｜保护溢价中性（Skew 4.3pp）｜存量 Call 偏重（OI比 0.30）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.73×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.30×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±5.3% ｜ 01-08（9D）±12.8% ｜ 01-15（16D）±15.5% ｜ 01-22（23D）±21.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 117 / LOW 98 / INVALID 30
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 8（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 8.5C — Vol 31 | 最新价 $0.03 | OI 141→327 (ΔOI +186张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增186张（+131.9% vs前日OI），值得跟踪（方向未知）
01-15 65.0P — Vol 39 | 最新价 $39.50 | OI 0→40 (ΔOI +40张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增40张（量数据缺失），以日内换手为主
12-31 8.5P — Vol 13 | 最新价 $0.46 | OI 17→30 (ΔOI +13张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13张（+76.5% vs前日OI），连续性待观察（方向未知）
01-22 7.5P — Vol 10 | 最新价 $0.60 | OI 2→12 (ΔOI +10张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10张（+500.0% vs前日OI），连续性待观察（方向未知）
12-31 4.5C — Vol 2 | 最新价 $3.60 | OI 0→5 (ΔOI +5张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增5张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 254 张（Put 63 / Call 191），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +4 / P -13 ｜ Activity LOW ｜ 1D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 9D
01-15  C +21 / P +40 ｜ Activity LOW ｜ 16D
01-22  C +0 / P +0 ｜ Activity LOW ｜ 23D

📆 12-31 Forward Structure
存量OI: C 1.6k / P 0.5k，今日变化ΔOI: C +4 / P -13，平值价格ATM: C $0.20 / P $0.20 ｜ ATM IV 89.8%，净 delta 敞口 1k shares
仓位参考: Max Pain 8 ｜ Call Wall 7.5（-0.4%，弱）（OI 0.3k） ｜ Put Wall 8（+6.2%）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 89.8%｜历史 Rank 25%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,386 股

01-08（Activity LOW）仓位参考: Max Pain 7 ｜ Call Wall 7（-7.0%，弱）（OI 0.3k） ｜ Put Wall 7.5（-0.4%，弱）（OI 15）

01-15（Activity LOW）仓位参考: Max Pain 12

01-22（Activity LOW）仓位参考: Max Pain 8 ｜ Call Wall 8（+6.2%，弱）（OI 36） ｜ Put Wall 8（+6.2%）（OI 95）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/NNE_evening.json