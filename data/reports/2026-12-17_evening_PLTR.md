# 期权晚报 2026-12-17（快照 16:40 ET）

📊 市场环境

SPY $719.14 ｜ QQQ $667.39
VIX 20.38 ↓14.3%（5D -22.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 197C ΔOI +1,183（距现价 +1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 186.90 → 收盘 194.80（+4.2%） ｜ 今日高 195.95 ｜ 低 186.75 ｜ 昨收 182.96 → 收盘 194.80（+6.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.61 | OI比 0.93 | ATM IV 55.2% | Skew 3.3pp | Term 0.86 | ExpMove ±2.5%（近端） | Rank 42%
量化视角： IV 中性（Rank 42%）｜期限结构倒挂（Term 0.86，近月 IV 高于远月）｜保护溢价中性（Skew 3.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.61×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（1D）±2.5% ｜ 12-24（7D）±5.5% ｜ 12-31（14D）±7.3% ｜ 01-08（22D）±9.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 116,387,400 | GEX Change vs 上次快照 5,908,528 | Flip: Primary Flip: 175.17（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 400 / LOW 155 / INVALID 199
结构观察区: Primary Flip 175.17（全链重定价，覆盖 92%）
Call Wall 200（弱结构｜现价低于该位 2.6%）
最近结构参考: Call Wall 200（现价低于该位 2.6%）
量化视角： 正 Gamma（1.16亿，无历史分位）｜正 Gamma 增强（+591万）｜现价位于 Flip 上方 11.21%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 145（MaxPain，仅结算参考）；上方 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 175（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 170.0P — Vol 5,032 | 最新价 $0.03 | OI 7943→10072 (ΔOI +2129张) | ΔOI/Volume 42.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2129张（+26.8% vs前日OI），连续性待观察（方向未知）
12-18 197.5C — Vol 6,259 | 最新价 $1.13 | OI 10046→11229 (ΔOI +1183张) | ΔOI/Volume 18.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1183张（+11.8% vs前日OI），连续性待观察（方向未知）
12-24 170.0P — Vol 1,563 | 最新价 $0.32 | OI 1426→2409 (ΔOI +983张) | ΔOI/Volume 62.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增983张（+68.9% vs前日OI），连续性待观察（方向未知）
12-24 160.0P — Vol 278 | 最新价 $0.12 | OI 1097→1985 (ΔOI +888张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增888张（+81.0% vs前日OI），连续性待观察（方向未知）
12-18 192.5C — Vol 6,146 | 最新价 $3.55 | OI 6147→7026 (ΔOI +879张) | ΔOI/Volume 14.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增879张（+14.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 6,062 张（Put 4,000 / Call 2,062），跨 2 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +2.1k / P +2.8k ｜ Activity MEDIUM △ ｜ 1D
12-24  C +3.0k / P +3.7k ｜ Activity HIGH ｜ 7D
12-31  C +1.1k / P +0.9k ｜ Activity HIGH ｜ 14D
01-08  C +0.8k / P +0.3k ｜ Activity HIGH ｜ 22D

📆 12-18 Forward Structure
存量OI: C 324.2k / P 301.9k，今日变化ΔOI: C +2.1k / P +2.8k，平值价格ATM: C $2.18 / P $2.67 ｜ ATM IV 55.2%，净 delta 敞口 65k shares
Top ΔOI: C 197 +1,183 ｜ C 192 +879
仓位参考: Max Pain 145 ｜ Call Wall 190（-2.5%，弱）（OI 18.7k） ｜ Put Wall 180（-7.6%，弱）（OI 6.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 55.2%｜历史 Rank 42%（近端代理）｜IV/RV 1.26×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 64,815 股

📆 12-24 Forward Structure
存量OI: C 35.4k / P 21.1k，今日变化ΔOI: C +3.0k / P +3.7k，平值价格ATM: C $5.13 / P $5.51 ｜ ATM IV 48.7%，净 delta 敞口 145k shares
Top ΔOI: C 190 +549
仓位参考: Max Pain 175 ｜ Call Wall 190（-2.5%，弱）（OI 6.9k） ｜ Put Wall 177.5（-8.9%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 48.7%｜历史 Rank 42%（近端代理）｜IV/RV 1.11×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 144,880 股

📆 12-31 Forward Structure
存量OI: C 19.1k / P 12.5k，今日变化ΔOI: C +1.1k / P +0.9k，平值价格ATM: C $7.11 / P $7.13 ｜ ATM IV 46.5%，净 delta 敞口 42k shares
Top ΔOI: C 210 +286
仓位参考: Max Pain 175 ｜ Call Wall 200（+2.7%，弱）（OI 2.7k） ｜ Put Wall 180（-7.6%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 46.5%｜历史 Rank 42%（近端代理）｜IV/RV 1.06×（近似）｜净 delta 敞口 正 41,843 股

📆 01-08 Forward Structure
存量OI: C 11.4k / P 4.5k，今日变化ΔOI: C +0.8k / P +0.3k，平值价格ATM: C $8.90 / P $8.78 ｜ ATM IV 46.6%，净 delta 敞口 19k shares
Top ΔOI: C 210 +258 ｜ C 205 +224
仓位参考: Max Pain 175 ｜ Call Wall 180（-7.6%）（OI 2.5k） ｜ Put Wall 180（-7.6%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 46.6%｜历史 Rank 42%（近端代理）｜IV/RV 1.06×（近似）｜净 delta 敞口 正 19,394 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 55.2% vs 12-24 48.7%（差 +6.5pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/PLTR_evening.json