# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 736C ΔOI +10,033（距现价 -0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 736.62 → 收盘 740.23（+0.5%） ｜ 今日高 740.47 ｜ 低 736.28 ｜ 昨收 734.44 → 收盘 740.23（+0.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.52 | OI比 0.92 | ATM IV 10.1% | Skew -2.2pp | Term 1.15 | ExpMove ±0.5%（近端） | Rank 22%
量化视角： IV 历史低位（Rank 22%，期权偏便宜）｜期限结构正常（Term 1.15）｜Put 保护异常便宜（Skew -2.2pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.92×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 91% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 91%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-28（4D）±0.5% ｜ 12-29（5D）±0.7% ｜ 12-30（6D）±0.8% ｜ 12-31（7D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,018,618,592 | GEX Change vs 上次快照 63,711,017 | Flip: Primary Flip: 726.79（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 2644 / LOW 653 / INVALID 2871
结构观察区: Primary Flip 726.79（全链重定价，覆盖 92%）
Call Wall 750（现价低于该位 1.3%）
最近结构参考: Call Wall 750（现价低于该位 1.3%）
量化视角： 正 Gamma（20.19亿，历史分位偏正区，比 91% 的交易日更正）｜正 Gamma 增强（+6371万）｜现价位于 Flip 上方 1.85%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 727（MaxPain，仅结算参考）；上方 750（Call Wall）。
• Gamma 区域：切换参考 727（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 693.0P — Vol 31,313 | 最新价 $1.54 | OI 1130→18280 (ΔOI +17150张) | ΔOI/Volume 54.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17150张（+1517.7% vs前日OI），连续性待观察（方向未知）
01-08 735.0C — Vol 5,406 | 最新价 $7.82 | OI 2482→16905 (ΔOI +14423张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14423张（+581.1% vs前日OI），连续性待观察（方向未知）
01-15 605.0P — Vol 125 | 最新价 $0.30 | OI 71421→81563 (ΔOI +10142张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10142张（+14.2% vs前日OI），值得跟踪（方向未知）
01-15 535.0P — Vol 137 | 最新价 $0.16 | OI 71615→81609 (ΔOI +9994张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增9994张（+14.0% vs前日OI），值得跟踪（方向未知）
01-08 736.0C — Vol 1,151 | 最新价 $7.20 | OI 3128→10885 (ΔOI +7757张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7757张（+248.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 59,466 张（Put 37,286 / Call 22,180），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-28  C +42.9k / P +19.1k ｜ Activity HIGH ｜ 4D
12-29  C +19.6k / P +22.7k ｜ Activity HIGH ｜ 5D
12-30  C +7.7k / P +19.5k ｜ Activity HIGH ｜ 6D
12-31  C +28.1k / P +51.6k ｜ Activity HIGH ｜ 7D

📆 12-28 Forward Structure
存量OI: C 133.0k / P 95.4k，今日变化ΔOI: C +42.9k / P +19.1k，平值价格ATM: C $1.54 / P $1.95 ｜ ATM IV 5.5%，净 delta 敞口 2.1M shares
Top ΔOI: C 736 +10,033 ｜ C 731 +5,394 ｜ C 735 +3,911
仓位参考: Max Pain 725 ｜ Call Wall 736（-0.6%，弱）（OI 10.4k） ｜ Put Wall 725（-2.1%，弱）（OI 4.6k）
量化解读： 存量 Call 重｜ATM IV 5.5%｜历史 Rank 22%（近端代理）｜IV/RV 0.24×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 2,128,358 股

📆 12-29 Forward Structure
存量OI: C 71.1k / P 61.4k，今日变化ΔOI: C +19.6k / P +22.7k，平值价格ATM: C $2.21 / P $2.66 ｜ ATM IV 6.9%，净 delta 敞口 689k shares
Top ΔOI: P 724 +5,191 ｜ P 719 +4,704 ｜ C 743 +2,978
仓位参考: Max Pain 725 ｜ Call Wall 750（+1.3%，弱）（OI 3.9k） ｜ Put Wall 724（-2.2%，弱）（OI 5.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 6.9%｜历史 Rank 22%（近端代理）｜IV/RV 0.31×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 689,415 股

📆 12-30 Forward Structure
存量OI: C 63.5k / P 49.2k，今日变化ΔOI: C +7.7k / P +19.5k，平值价格ATM: C $2.88 / P $3.20 ｜ ATM IV 8.0%，净 delta 敞口 109k shares
Top ΔOI: P 729 +4,728 ｜ P 724 +4,584 ｜ C 735 +1,803
仓位参考: Max Pain 727 ｜ Call Wall 725（-2.1%，弱）（OI 3.9k） ｜ Put Wall 729（-1.5%，弱）（OI 5.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 8.0%｜历史 Rank 22%（近端代理）｜IV/RV 0.35×（近似）｜净 delta 敞口 正 109,450 股

📆 12-31 Forward Structure
存量OI: C 977.3k / P 1080.8k，今日变化ΔOI: C +28.1k / P +51.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 607k shares
Top ΔOI: P 712 +9,505 ｜ P 707 +8,827 ｜ C 749 +7,496
仓位参考: Max Pain 725 ｜ Call Wall 745（+0.6%，弱）（OI 64.6k） ｜ Put Wall 730（-1.4%，弱）（OI 29.4k）
量化解读： 存量两侧均衡｜净 delta 敞口 正 607,034 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/SPY_evening.json