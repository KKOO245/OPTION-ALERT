# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-24 01:04） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 01-08 135P ΔOI +166（距现价 -2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 140.90 → 收盘 137.82（-2.2%） ｜ 今日高 141.27 ｜ 低 136.73 ｜ 昨收 139.97 → 收盘 137.82（-1.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.93 | OI比 0.92 | ATM IV 45.4% | Skew -5.4pp | Term 1.13 | ExpMove ±2.1%（近端） | Rank 73%
量化视角： IV 中性（Rank 73%）｜期限结构正常（Term 1.13）｜Put 保护异常便宜（Skew -5.4pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 1.93）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.93×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.92×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（1D）±2.1% ｜ 01-08（9D）±5.7% ｜ 01-15（16D）±7.8% ｜ 01-22（23D）±9.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 463 / LOW 409 / INVALID 152
结构观察区: NO_CROSS
Put Wall 140（弱结构｜现价低于该位 1.6%）
最近结构参考: Put Wall 140（现价低于该位 1.6%）
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 140（Put Wall，弱结构） / 140（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 135.0P — Vol 1,267 | 最新价 $3.50 | OI 9962→10340 (ΔOI +378张) | ΔOI/Volume 29.8% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增378张（+3.8% vs前日OI），值得跟踪（方向未知）
01-29 140.0P — Vol 111 | 最新价 $7.60 | OI 60→299 (ΔOI +239张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增239张（+398.3% vs前日OI），值得跟踪（方向未知）
01-08 153.0C — Vol 235 | 最新价 $0.45 | OI 68→284 (ΔOI +216张) | ΔOI/Volume 91.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增216张（+317.6% vs前日OI），连续性待观察（方向未知）
12-31 139.0C — Vol 207 | 最新价 $2.35 | OI 258→425 (ΔOI +167张) | ΔOI/Volume 80.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增167张（+64.7% vs前日OI），连续性待观察（方向未知）
01-15 155.0C — Vol 184 | 最新价 $0.90 | OI 6336→6497 (ΔOI +161张) | ΔOI/Volume 87.5% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增161张（+2.5% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 1,161 张（Put 617 / Call 544），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C -13 / P +59 ｜ Activity LOW ｜ 1D
01-08  C +15 / P +0.3k ｜ Activity MEDIUM △ ｜ 9D
01-15  C -0.2k / P +0.7k ｜ Activity MEDIUM △ ｜ 16D
01-22  C +11 / P +23 ｜ Activity LOW ｜ 23D

📆 12-31 Forward Structure
存量OI: C 22.7k / P 20.8k，今日变化ΔOI: C -13 / P +59，平值价格ATM: C $1.43 / P $1.49 ｜ ATM IV 45.4%，净 delta 敞口 -5k shares
Top ΔOI: P 145 +74 ｜ P 148 -38 ｜ P 134 +11
仓位参考: Max Pain 140 ｜ Call Wall 145（+5.2%，弱）（OI 3.3k） ｜ Put Wall 135（-2.0%，弱）（OI 4.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 45.4%｜历史 Rank 73%（近端代理）｜IV/RV 0.69×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 4,555 股

01-08（MEDIUM △）Top ΔOI: 135P +166 ｜ 145P +64
01-08（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 143（+3.8%，弱）（OI 0.5k） ｜ Put Wall 140（+1.6%，弱）（OI 2.1k）

01-15（MEDIUM △）Top ΔOI: 135P +735 ｜ 130C -149
01-15（MEDIUM △）仓位参考: Max Pain 150 ｜ Call Wall 141.67（+2.8%，弱）（OI 72.2k） ｜ Put Wall 140（+1.6%，弱）（OI 32.3k）

01-22（Activity LOW）仓位参考: Max Pain 138 ｜ Call Wall 140（+1.6%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/SOXX_evening.json