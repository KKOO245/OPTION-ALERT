# 期权晚报 2026-12-21（快照 21:35 ET）

📊 市场环境

SPY $731.48 ｜ QQQ $677.99
VIX 17.00 ↓2.2%（5D -30.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 100C ΔOI +6,255（距现价 +3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 94.00 → 收盘 96.83（+3.0%） ｜ 今日高 98.50 ｜ 低 92.43 ｜ 昨收 93.67 → 收盘 96.83（+3.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.65 | OI比 0.53 | ATM IV 68.8% | Skew 1.2pp | Term 1.03 | ExpMove ±5.3%（近端） | Rank 28%
量化视角： IV 中性（Rank 28%）｜期限结构正常（Term 1.03）｜保护溢价薄（Skew 1.2pp）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±5.3% ｜ 12-31（10D）±8.8% ｜ 01-08（18D）±11.9% ｜ 01-15（25D）±7.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 24,598,222 | GEX Change vs 上次快照 8,007,750 | Flip: Primary Flip: 89.65（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 322 / LOW 218 / INVALID 380
结构观察区: Primary Flip 89.65（全链重定价，覆盖 96%）
Call Wall 100（弱结构｜现价低于该位 3.2%）
最近结构参考: Call Wall 100（现价低于该位 3.2%）
量化视角： 正 Gamma（2460万，无历史分位）｜正 Gamma 增强（+801万）｜现价位于 Flip 上方 8.01%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 91（MaxPain，仅结算参考）；上方 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 100.0C — Vol 3,873 | 最新价 $1.29 | OI 1341→7596 (ΔOI +6255张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6255张（+466.4% vs前日OI），连续性待观察（方向未知）
12-24 96.0C — Vol 591 | 最新价 $2.95 | OI 138→5264 (ΔOI +5126张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5126张（+3714.5% vs前日OI），连续性待观察（方向未知）
12-24 95.0C — Vol 1,520 | 最新价 $3.55 | OI 6098→8835 (ΔOI +2737张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2737张（+44.9% vs前日OI），连续性待观察（方向未知）
12-24 87.0P — Vol 149 | 最新价 $0.16 | OI 99→2619 (ΔOI +2520张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2520张（+2545.4% vs前日OI），连续性待观察（方向未知）
12-24 91.0P — Vol 170 | 最新价 $0.51 | OI 239→2565 (ΔOI +2326张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2326张（+973.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 18,964 张（Put 4,846 / Call 14,118），跨 1 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +19.3k / P +11.0k ｜ Activity HIGH ｜ 3D
12-31  C +1.1k / P +1.0k ｜ Activity HIGH ｜ 10D
01-08  C +0.7k / P +0.1k ｜ Activity HIGH ｜ 18D
01-15  C +2.9k / P +0.3k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 64.2k / P 33.8k，今日变化ΔOI: C +19.3k / P +11.0k，平值价格ATM: C $2.40 / P $2.69 ｜ ATM IV 68.8%，净 delta 敞口 709k shares
Top ΔOI: C 100 +6,255 ｜ C 96 +5,126 ｜ C 95 +2,737
仓位参考: Max Pain 91 ｜ Call Wall 95（-1.9%，弱）（OI 8.8k） ｜ Put Wall 90（-7.1%，弱）（OI 3.9k）
量化解读： 存量 Call 重｜ATM IV 68.8%｜历史 Rank 28%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 708,777 股

📆 12-31 Forward Structure
存量OI: C 15.7k / P 10.9k，今日变化ΔOI: C +1.1k / P +1.0k，平值价格ATM: C $4.30 / P $4.25 ｜ ATM IV 66.5%，净 delta 敞口 32k shares
Top ΔOI: C 100 +201 ｜ C 105 +149
仓位参考: Max Pain 93 ｜ Call Wall 92（-5.0%，弱）（OI 2.3k） ｜ Put Wall 100（+3.3%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 66.5%｜历史 Rank 28%（近端代理）｜IV/RV 0.87×（近似）｜净 delta 敞口 正 32,067 股

📆 01-08 Forward Structure
存量OI: C 5.9k / P 7.3k，今日变化ΔOI: C +0.7k / P +0.1k，平值价格ATM: C $6.17 / P $5.35 ｜ ATM IV 68.0%，净 delta 敞口 15k shares
Top ΔOI: C 105 +107
仓位参考: Max Pain 95 ｜ Call Wall 95（-1.9%）（OI 1.4k） ｜ Put Wall 90（-7.1%，弱）（OI 0.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 68.0%｜历史 Rank 28%（近端代理）｜IV/RV 0.89×（近似）｜净 delta 敞口 正 15,303 股

📆 01-15 Forward Structure
存量OI: C 182.4k / P 77.9k，今日变化ΔOI: C +2.9k / P +0.3k，平值价格ATM: C $7.16 / P $0.00 ｜ ATM IV 68.4%，净 delta 敞口 131k shares
Top ΔOI: C 100 +1,142 ｜ C 95 +970
仓位参考: Max Pain 115 ｜ Call Wall 100（+3.3%，弱）（OI 4.5k） ｜ Put Wall 90（-7.1%，弱）（OI 4.5k）
量化解读： 存量 Call 重｜ATM IV 68.4%｜历史 Rank 28%（近端代理）｜IV/RV 0.90×（近似）｜净 delta 敞口 正 130,839 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/COIN_evening.json