# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **近现价集中开仓**: 12-17 264C ΔOI +2,178（距现价 +2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 261.09 → 收盘 258.54（-1.0%） ｜ 今日高 259.41 ｜ 低 255.46 ｜ 昨收 256.57 → 收盘 258.54（+0.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.30 | OI比 0.72 | ATM IV 27.7% | Skew 10.3pp | Term 0.78 | ExpMove ±1.1%（近端） | Rank 47%
量化视角： IV 中性（Rank 47%）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价显著（Skew 10.3pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.72）+ 当日成交偏 Put（P/C量 1.30）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.30×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.72×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-17（1D）±1.1% ｜ 12-18（2D）±1.6% ｜ 12-21（5D）±1.9% ｜ 12-22（6D）±2.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,761,665,708 | GEX Change vs 上次快照 -94,513,800 | Flip: Primary Flip: 271.68（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1193 / LOW 260 / INVALID 2127
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 271.68（全链重定价，覆盖 95%）
Put Wall 250（弱结构｜现价高于该位 3.4%）
最近结构参考: Put Wall 250（现价高于该位 3.4%）
量化视角： 负 Gamma（17.62亿，无历史分位）｜负 Gamma 加深（9451万）｜现价位于 Flip 下方 4.84%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构）；上方 260（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 272（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 248.0P — Vol 24,806 | 最新价 $3.70 | OI 292→24419 (ΔOI +24127张) | ΔOI/Volume 97.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24127张（+8262.7% vs前日OI），连续性待观察（方向未知）
12-18 253.0P — Vol 34,579 | 最新价 $1.32 | OI 43028→65915 (ΔOI +22887张) | ΔOI/Volume 66.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22887张（+53.2% vs前日OI），连续性待观察（方向未知）
12-18 257.0P — Vol 14,188 | 最新价 $2.67 | OI 42279→58105 (ΔOI +15826张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15826张（+37.4% vs前日OI），连续性待观察（方向未知）
12-18 254.0P — Vol 5,401 | 最新价 $1.56 | OI 34544→46202 (ΔOI +11658张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11658张（+33.8% vs前日OI），连续性待观察（方向未知）
01-15 249.0P — Vol 8,452 | 最新价 $3.93 | OI 329→10659 (ΔOI +10330张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10330张（+3139.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 84,828 张（Put 84,828 / Call 0），跨 2 个期限｜近端保护（5 档，距现价 ≤5%，权利金合计约 $22M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-17  C +8.7k / P +1.7k ｜ Activity HIGH ｜ 1D
12-18  C +10.2k / P -332.8k ｜ Activity MEDIUM △ ｜ 2D
12-21  C +1.2k / P +1.4k ｜ Activity HIGH ｜ 5D
12-22  C +0.9k / P +3.1k ｜ Activity HIGH ｜ 6D

📆 12-17 Forward Structure
存量OI: C 18.5k / P 15.0k，今日变化ΔOI: C +8.7k / P +1.7k，平值价格ATM: C $1.30 / P $1.54 ｜ ATM IV 26.1%，净 delta 敞口 327k shares
Top ΔOI: C 264 +2,178 ｜ C 259 +2,050 ｜ C 265 +2,025
仓位参考: Max Pain 262 ｜ Call Wall 264（+2.1%，弱）（OI 3.3k） ｜ Put Wall 260（+0.6%）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 26.1%｜历史 Rank 47%（近端代理）｜IV/RV 1.50×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 326,819 股

12-18（MEDIUM △）Top ΔOI: 275P -68,674 ｜ 290P -47,538
12-18（MEDIUM △）仓位参考: Max Pain 270 ｜ Call Wall 275（+6.4%，弱）（OI 54.2k） ｜ Put Wall 260（+0.6%，弱）（OI 109.4k）

📆 12-21 Forward Structure
存量OI: C 9.4k / P 20.6k，今日变化ΔOI: C +1.2k / P +1.4k，平值价格ATM: C $2.45 / P $2.56 ｜ ATM IV 20.6%，净 delta 敞口 67k shares
Top ΔOI: P 256 +554 ｜ C 261 +454 ｜ P 245 +400
仓位参考: Max Pain 260 ｜ Call Wall 258（-0.2%，弱）（OI 0.7k） ｜ Put Wall 250（-3.3%）（OI 8.7k）
量化解读： 存量 Put 重｜ATM IV 20.6%｜历史 Rank 47%（近端代理）｜IV/RV 1.18×（近似）｜净 delta 敞口 正 66,835 股

📆 12-22 Forward Structure
存量OI: C 6.3k / P 11.2k，今日变化ΔOI: C +0.9k / P +3.1k，平值价格ATM: C $2.87 / P $3.20 ｜ ATM IV 21.2%，净 delta 敞口 -9k shares
Top ΔOI: P 245 +580 ｜ P 247 +442 ｜ P 240 +441
仓位参考: Max Pain 263 ｜ Call Wall 274（+6.0%，弱）（OI 0.6k） ｜ Put Wall 250（-3.3%，弱）（OI 2.4k）
量化解读： 存量 Put 重｜ATM IV 21.2%｜历史 Rank 47%（近端代理）｜IV/RV 1.22×（近似）｜净 delta 敞口 负 9,227 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/IWM_evening.json