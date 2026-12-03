# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $735.64 ｜ QQQ $669.31
VIX 19.52 ↑6.2%（5D -27.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 46.6（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（1D）ATM IV 76.1% vs 12-07 15.4%（差 +60.7pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 275P ΔOI -1,904（距现价 -0.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 276.97 → 今开 274.80（-0.8%） | 较昨收变动（含盘初走势） ｜ 今日高 276.03 ｜ 低 273.64

Options: P/C成交量 0.94 | OI比 1.17 | ATM IV 26.1% | Skew 2.5pp | Term 0.69 | ExpMove ±0.0%（近端） | Rank 45%
量化视角： IV 中性（Rank 45%）｜期限结构倒挂（Term 0.69，近月 IV 高于远月）｜保护溢价中性（Skew 2.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.94×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.17×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（1D）±0.0% ｜ 12-07（4D）±1.3% ｜ 12-08（5D）±1.5% ｜ 12-09（6D）±2.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -437,355,261 | GEX Change vs 上次快照 -218,645,183 | Flip: Primary Flip: 280.25（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1278 / LOW 213 / INVALID 1321
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 280.25（全链重定价，覆盖 97%）
Put Wall 250（弱结构｜现价高于该位 10.1%） | Call Wall 300（弱结构｜现价低于该位 8.3%）
最近结构参考: Flip 280（现价低于该位 1.8%）
量化视角： 负 Gamma（4.37亿，无历史分位）｜负 Gamma 加深（2.19亿）｜现价位于 Flip 下方 1.83%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 275（MaxPain，仅结算参考）；上方 300（Call Wall，弱结构）。
• Gamma 区域：切换参考 280（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 264.0P — Vol 56,363 | 最新价 $1.15 | OI 7982→56991 (ΔOI +49009张) | ΔOI/Volume 87.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增49009张（+614.0% vs前日OI），连续性待观察（方向未知）
12-18 270.0P — Vol 38,006 | 最新价 $2.18 | OI 88373→114783 (ΔOI +26410张) | ΔOI/Volume 69.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增26410张（+29.9% vs前日OI），连续性待观察（方向未知）
12-11 271.0P — Vol 8,643 | 最新价 $1.24 | OI 766→8910 (ΔOI +8144张) | ΔOI/Volume 94.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8144张（+1063.2% vs前日OI），连续性待观察（方向未知）
12-11 261.0P — Vol 8,379 | 最新价 $0.29 | OI 6444→10663 (ΔOI +4219张) | ΔOI/Volume 50.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4219张（+65.5% vs前日OI），连续性待观察（方向未知）
12-11 274.0P — Vol 6,898 | 最新价 $2.10 | OI 935→4799 (ΔOI +3864张) | ΔOI/Volume 56.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3864张（+413.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 91,646 张（Put 91,646 / Call 0），跨 2 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $13M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 30.7k / P 35.7k，今日成交量: C 121.7k / P 114.2k，平值价格ATM: C $0.80 / P $0.77 ｜ ATM IV 26.1%，预期波动 ±0.6%，Max Pain 275
Top ΔOI: C 278 +2,264 ｜ C 285 +2,041 ｜ P 264 +1,820

📆 Forward Expiration Structure

12-04  C +8.4k / P -0.7k ｜ Activity HIGH ｜ 1D
12-07  C +2.1k / P +0.8k ｜ Activity HIGH ｜ 4D
12-08  C +0.8k / P +2.1k ｜ Activity HIGH ｜ 5D
12-09  C +2.2k / P +2.6k ｜ Activity HIGH ｜ 6D

📆 12-04 Forward Structure
存量OI: C 117.2k / P 195.3k，今日变化ΔOI: C +8.4k / P -0.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 76.1%，净 delta 敞口 101k shares
Top ΔOI: P 254 -2,194 ｜ P 252 +2,024 ｜ P 275 -1,904
仓位参考: Max Pain 272 ｜ Call Wall 280（+1.8%，弱）（OI 9.8k） ｜ Put Wall 254（-7.7%）（OI 29.9k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 76.1%｜历史 Rank 45%（近端代理）｜IV/RV 3.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 100,847 股

📆 12-07 Forward Structure
存量OI: C 14.3k / P 11.1k，今日变化ΔOI: C +2.1k / P +0.8k，平值价格ATM: C $1.97 / P $1.71 ｜ ATM IV 15.4%，净 delta 敞口 -36k shares
Top ΔOI: C 282 +999 ｜ C 281 +736 ｜ C 283 +455
仓位参考: Max Pain 273 ｜ Call Wall 282（+2.5%，弱）（OI 2.1k） ｜ Put Wall 272（-1.1%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 15.4%｜历史 Rank 45%（近端代理）｜IV/RV 0.68×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 36,393 股

📆 12-08 Forward Structure
存量OI: C 12.0k / P 10.9k，今日变化ΔOI: C +0.8k / P +2.1k，平值价格ATM: C $2.11 / P $2.02 ｜ ATM IV 15.8%，净 delta 敞口 -70k shares
Top ΔOI: P 278 +432 ｜ C 277 +418 ｜ P 268 +409
仓位参考: Max Pain 274 ｜ Call Wall 285（+3.6%）（OI 2.0k） ｜ Put Wall 252.5（-8.2%）（OI 2.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 15.8%｜历史 Rank 45%（近端代理）｜IV/RV 0.69×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 70,161 股

📆 12-09 Forward Structure
存量OI: C 9.4k / P 6.1k，今日变化ΔOI: C +2.2k / P +2.6k，平值价格ATM: C $2.80 / P $2.60 ｜ ATM IV 18.6%，净 delta 敞口 -75k shares
Top ΔOI: C 286 +1,018 ｜ P 270 +583 ｜ P 267 +482
仓位参考: Max Pain 274 ｜ Call Wall 286（+4.0%）（OI 2.4k） ｜ Put Wall 270（-1.9%）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 18.6%｜历史 Rank 45%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 负 74,634 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 76.1% vs 12-07 15.4%（差 +60.7pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/IWM_morning.json