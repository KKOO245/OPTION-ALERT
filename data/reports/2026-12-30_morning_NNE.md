# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $672.80
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## NNE---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NNE  昨收 7.80 → 今开 7.82（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 7.87 ｜ 低 7.57

Options: P/C成交量 0.35 | OI比 0.30 | ATM IV 96.1% | Skew -0.3pp | Term 0.96 | ExpMove ±6.2%（近端） | Rank 38%
量化视角： IV 中性（Rank 38%）｜期限结构正常（Term 0.96）｜Put 保护异常便宜（Skew -0.3pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.30）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.35×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.30×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±6.2% ｜ 01-08（9D）±11.6% ｜ 01-15（16D）±14.6% ｜ 01-22（23D）±20.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 122 / LOW 92 / INVALID 31
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 8（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 65.0P — Vol 39 | 最新价 $39.50 | OI 0→40 (ΔOI +40张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增40张（量数据缺失），以日内换手为主
01-15 10.0C — Vol 24 | 最新价 $0.10 | OI 1209→1231 (ΔOI +22张) | ΔOI/Volume 91.7% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增22张（+1.8% vs前日OI），值得跟踪（方向未知）
01-15 9.5C — Vol 10 | 最新价 $0.13 | OI 25→35 (ΔOI +10张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10张（+40.0% vs前日OI），连续性待观察（方向未知）
12-31 5.0C — Vol 4 | 最新价 $2.79 | OI 0→4 (ΔOI +4张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增4张（前日OI缺失），值得跟踪（方向未知）
01-15 7.5P — Vol 3 | 最新价 $0.48 | OI 34→35 (ΔOI +1张) | ΔOI/Volume 33.3% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1张（+2.9% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 77 张（Put 41 / Call 36），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +4 / P -13 ｜ Activity LOW ｜ 1D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 9D
01-15  C +21 / P +0 ｜ Activity LOW ｜ 16D
01-22  C +0 / P +0 ｜ Activity LOW ｜ 23D

📆 12-31 Forward Structure
存量OI: C 1.6k / P 0.5k，今日变化ΔOI: C +4 / P -13，平值价格ATM: C $0.35 / P $0.13 ｜ ATM IV 96.1%，净 delta 敞口 2k shares
Top ΔOI: P 8 -13
仓位参考: Max Pain 8 ｜ Call Wall 8.5（+10.0%，弱）（OI 0.3k） ｜ Put Wall 8（+3.5%）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 96.1%｜历史 Rank 38%（近端代理）｜IV/RV 1.03×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,632 股

01-08（Activity LOW）仓位参考: Max Pain 7 ｜ Call Wall 7（-9.4%，弱）（OI 0.3k） ｜ Put Wall 7.5（-3.0%，弱）（OI 15）

01-15（Activity LOW）仓位参考: Max Pain 12

01-22（Activity LOW）仓位参考: Max Pain 8 ｜ Call Wall 8.5（+10.0%，弱）（OI 54） ｜ Put Wall 8（+3.5%）（OI 95）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/NNE_morning.json