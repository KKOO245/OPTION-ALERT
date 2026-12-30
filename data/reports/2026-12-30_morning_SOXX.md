# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $673.10
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-24 01:04） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 145P ΔOI +74（距现价 +3.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 139.97 → 今开 140.90（+0.7%） | 较昨收变动（含盘初走势） ｜ 今日高 141.27 ｜ 低 139.30

Options: P/C成交量 1.06 | OI比 0.92 | ATM IV 36.7% | Skew -11.7pp | Term 1.25 | ExpMove ±2.3%（近端） | Rank 54%
量化视角： IV 中性（Rank 54%）｜期限结构正常偏陡（Term 1.25）｜Put 保护异常便宜（Skew -11.7pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.06×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.92×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（1D）±2.3% ｜ 01-08（9D）±5.2% ｜ 01-15（16D）±7.7% ｜ 01-22（23D）±8.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 466 / LOW 403 / INVALID 155
结构观察区: NO_CROSS
Put Wall 140（弱结构｜现价高于该位 0.2%）
最近结构参考: Put Wall 140（现价高于该位 0.2%）
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 140（Put Wall，弱结构） / 140（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 135.0P — Vol 1,267 | 最新价 $3.50 | OI 10340→11075 (ΔOI +735张) | ΔOI/Volume 58.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增735张（+7.1% vs前日OI），连续性待观察（方向未知）
01-08 135.0P — Vol 196 | 最新价 $2.10 | OI 184→350 (ΔOI +166张) | ΔOI/Volume 84.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增166张（+90.2% vs前日OI），连续性待观察（方向未知）
01-15 143.33C — Vol 167 | 最新价 $4.10 | OI 578→705 (ΔOI +127张) | ΔOI/Volume 76.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增127张（+22.0% vs前日OI），连续性待观察（方向未知）
12-31 145.0P — Vol 128 | 最新价 $5.28 | OI 793→867 (ΔOI +74张) | ΔOI/Volume 57.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增74张（+9.3% vs前日OI），连续性待观察（方向未知）
01-08 145.0P — Vol 3 | 最新价 $6.94 | OI 187→251 (ΔOI +64张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增64张（+34.2% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 1,166 张（Put 1,039 / Call 127），跨 3 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C -13 / P +59 ｜ Activity LOW ｜ 1D
01-08  C +15 / P +0.3k ｜ Activity MEDIUM △ ｜ 9D
01-15  C -0.2k / P +0.7k ｜ Activity MEDIUM △ ｜ 16D
01-22  C +11 / P +23 ｜ Activity LOW ｜ 23D

📆 12-31 Forward Structure
存量OI: C 22.7k / P 20.8k，今日变化ΔOI: C -13 / P +59，平值价格ATM: C $1.70 / P $1.49 ｜ ATM IV 36.7%，净 delta 敞口 -4k shares
Top ΔOI: P 145 +74 ｜ P 148 -38 ｜ P 134 +11
仓位参考: Max Pain 140 ｜ Call Wall 145（+3.4%，弱）（OI 3.3k） ｜ Put Wall 135（-3.7%，弱）（OI 4.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 36.7%｜历史 Rank 54%（近端代理）｜IV/RV 0.56×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 4,236 股

01-08（MEDIUM △）Top ΔOI: 135P +166 ｜ 153C -71
01-08（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 143（+2.0%，弱）（OI 0.5k） ｜ Put Wall 140（-0.1%，弱）（OI 2.1k）

01-15（MEDIUM △）Top ΔOI: 135P +735 ｜ 130C -149
01-15（MEDIUM △）仓位参考: Max Pain 150 ｜ Call Wall 141.67（+1.0%，弱）（OI 72.2k） ｜ Put Wall 140（-0.1%，弱）（OI 32.3k）

01-22（Activity LOW）仓位参考: Max Pain 138 ｜ Call Wall 140（-0.1%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/SOXX_morning.json