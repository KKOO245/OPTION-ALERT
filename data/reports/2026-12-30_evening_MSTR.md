# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:02） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 65C ΔOI +3,021（距现价 +4.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 64.28 → 收盘 62.42（-2.9%） ｜ 今日高 65.46 ｜ 低 61.74 ｜ 昨收 62.61 → 收盘 62.42（-0.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.36 | OI比 0.87 | ATM IV 94.3% | Skew 0.8pp | Term 0.96 | ExpMove ±4.0%（近端） | Rank 69%
量化视角： IV 中性（Rank 69%）｜期限结构正常（Term 0.96）｜保护溢价薄（Skew 0.8pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.36×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.87×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（1D）±4.0% ｜ 01-08（9D）±11.0% ｜ 01-15（16D）±15.3% ｜ 01-22（23D）±17.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 40,214,162 | GEX Change vs 上次快照 -30,114,116 | Flip: Primary Flip: 60.47（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 409 / LOW 177 / INVALID 210
结构观察区: Primary Flip 60.47（全链重定价，覆盖 100%）
Call Wall 65（现价低于该位 4.0%）
最近结构参考: Flip 60（现价高于该位 3.2%）
量化视角： 正 Gamma（4021万，无历史分位）｜正 Gamma 减弱（3011万）｜现价位于 Flip 上方 3.22%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 61（MaxPain，仅结算参考）；上方 65（Call Wall）。
• Gamma 区域：切换参考 60（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 65.0C — Vol 810 | 最新价 $3.67 | OI 5136→26572 (ΔOI +21436张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21436张（+417.4% vs前日OI），连续性待观察（方向未知）
12-31 66.0C — Vol 4,649 | 最新价 $0.53 | OI 12128→15978 (ΔOI +3850张) | ΔOI/Volume 82.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3850张（+31.7% vs前日OI），连续性待观察（方向未知）
12-31 40.0P — Vol 340 | 最新价 $0.01 | OI 26294→28807 (ΔOI +2513张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增2513张（+9.6% vs前日OI），值得跟踪（方向未知）
01-15 59.0P — Vol 387 | 最新价 $3.15 | OI 1650→4066 (ΔOI +2416张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2416张（+146.4% vs前日OI），连续性待观察（方向未知）
12-31 69.0C — Vol 847 | 最新价 $0.15 | OI 3016→5280 (ΔOI +2264张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2264张（+75.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 32,479 张（Put 4,929 / Call 27,550），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C -3.1k / P +3.8k ｜ Activity MEDIUM △ ｜ 1D
01-08  C +4.4k / P +5.7k ｜ Activity HIGH ｜ 9D
01-15  C -1.8k / P +1.7k ｜ Activity MEDIUM △ ｜ 16D
01-22  C +0.3k / P +2.8k ｜ Activity HIGH ｜ 23D

📆 12-31 Forward Structure
存量OI: C 232.7k / P 202.5k，今日变化ΔOI: C -3.1k / P +3.8k，平值价格ATM: C $1.23 / P $1.25 ｜ ATM IV 94.2%，净 delta 敞口 -67k shares
Top ΔOI: C 65 +3,021 ｜ C 68 +2,673
仓位参考: Max Pain 61 ｜ Call Wall 65（+4.1%，弱）（OI 27.0k） ｜ Put Wall 58（-7.1%，弱）（OI 10.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 94.2%｜历史 Rank 69%（近端代理）｜IV/RV 1.42×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 67,053 股

📆 01-08 Forward Structure
存量OI: C 33.8k / P 72.7k，今日变化ΔOI: C +4.4k / P +5.7k，平值价格ATM: C $3.47 / P $3.40 ｜ ATM IV 89.3%，净 delta 敞口 53k shares
Top ΔOI: C 71 +1,586 ｜ C 64 +860
仓位参考: Max Pain 65 ｜ Call Wall 65（+4.1%）（OI 7.0k） ｜ Put Wall 60（-3.9%，弱）（OI 3.6k）
量化解读： 存量 Put 重｜ATM IV 89.3%｜历史 Rank 69%（近端代理）｜IV/RV 1.35×（近似）｜净 delta 敞口 正 53,363 股

01-15（MEDIUM △）Top ΔOI: 70C -2,188
01-15（MEDIUM △）仓位参考: Max Pain 67 ｜ Call Wall 65（+4.1%，弱）（OI 26.5k） ｜ Put Wall 60（-3.9%，弱）（OI 12.7k）

📆 01-22 Forward Structure
存量OI: C 31.5k / P 32.1k，今日变化ΔOI: C +0.3k / P +2.8k，平值价格ATM: C $6.65 / P $4.38 ｜ ATM IV 89.8%，净 delta 敞口 -44k shares
Top ΔOI: P 50 +776
仓位参考: Max Pain 70 ｜ Put Wall 60（-3.9%，弱）（OI 1.8k）
量化解读： 存量两侧均衡｜ATM IV 89.8%｜历史 Rank 69%（近端代理）｜IV/RV 1.36×（近似）｜净 delta 敞口 负 44,137 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/MSTR_evening.json