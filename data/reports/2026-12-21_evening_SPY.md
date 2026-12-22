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
🟡 **近现价集中开仓**: 12-22 733C ΔOI +9,946（距现价 +0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 731.34 → 收盘 731.48（+0.0%） ｜ 今日高 733.45 ｜ 低 728.35 ｜ 昨收 727.39 → 收盘 731.48（+0.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.73 | OI比 0.80 | ATM IV 13.6% | Skew 2.4pp | Term 1.01 | ExpMove ±0.6%（近端） | Rank 52%
量化视角： IV 中性（Rank 52%）｜期限结构正常（Term 1.01）｜保护溢价中性（Skew 2.4pp）｜存量 Call 偏重（OI比 0.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.73×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.80×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 72% ｜ P/C OI(近端) 0%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 72%）｜近端持仓极端 Call 重（P/C OI 分位 0%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-22（1D）±0.6% ｜ 12-23（2D）±0.8% ｜ 12-24（3D）±0.9% ｜ 12-28（7D）±1.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 768,848,329 | GEX Change vs 上次快照 -15,276,936 | Flip: Primary Flip: 722.92（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 2753 / LOW 499 / INVALID 2530
结构观察区: Primary Flip 722.92（全链重定价，覆盖 97%）
Call Wall 750（弱结构｜现价低于该位 2.5%）
最近结构参考: Flip 723（现价高于该位 1.2%）
量化视角： 正 Gamma（7.69亿，历史分位 72%，中性区）｜正 Gamma 减弱（1528万）｜现价位于 Flip 上方 1.18%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 714（MaxPain，仅结算参考）；上方 750（Call Wall，弱结构）。
• Gamma 区域：切换参考 723（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 705.0P — Vol 33,241 | 最新价 $3.43 | OI 28295→89079 (ΔOI +60784张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增60784张（+214.8% vs前日OI），连续性待观察（方向未知）
01-15 685.0P — Vol 30,157 | 最新价 $1.85 | OI 29888→79870 (ΔOI +49982张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增49982张（+167.2% vs前日OI），连续性待观察（方向未知）
12-31 698.0P — Vol 2,012 | 最新价 $0.71 | OI 8731→23287 (ΔOI +14556张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14556张（+166.7% vs前日OI），连续性待观察（方向未知）
01-15 692.0P — Vol 15,662 | 最新价 $2.28 | OI 999→15490 (ΔOI +14491张) | ΔOI/Volume 92.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14491张（+1450.5% vs前日OI），连续性待观察（方向未知）
12-22 733.0C — Vol 82,800 | 最新价 $1.44 | OI 799→10745 (ΔOI +9946张) | ΔOI/Volume 12.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9946张（+1244.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 149,759 张（Put 139,813 / Call 9,946），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $33M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-22  C +47.5k / P +42.4k ｜ Activity HIGH ｜ 1D
12-23  C +15.2k / P +21.9k ｜ Activity HIGH ｜ 2D
12-24  C +26.2k / P +31.6k ｜ Activity HIGH ｜ 3D
12-28  C +19.1k / P +20.3k ｜ Activity HIGH ｜ 7D

📆 12-22 Forward Structure
存量OI: C 128.9k / P 102.7k，今日变化ΔOI: C +47.5k / P +42.4k，平值价格ATM: C $2.51 / P $1.69 ｜ ATM IV 13.6%，净 delta 敞口 1.5M shares
Top ΔOI: C 733 +9,946 ｜ C 728 +6,139 ｜ C 730 +4,395
仓位参考: Max Pain 714 ｜ Call Wall 733（+0.2%，弱）（OI 10.7k） ｜ Put Wall 710（-2.9%，弱）（OI 5.0k）
量化解读： 存量 Call 重｜ATM IV 13.6%｜历史 Rank 52%（近端代理）｜IV/RV 0.60×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,467,404 股

📆 12-23 Forward Structure
存量OI: C 96.1k / P 77.9k，今日变化ΔOI: C +15.2k / P +21.9k，平值价格ATM: C $3.30 / P $2.40 ｜ ATM IV 13.1%，净 delta 敞口 316k shares
Top ΔOI: P 710 +2,349 ｜ P 722 +2,188 ｜ C 750 +1,854
仓位参考: Max Pain 717 ｜ Call Wall 734（+0.3%）（OI 7.7k） ｜ Put Wall 710（-2.9%，弱）（OI 2.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 13.1%｜历史 Rank 52%（近端代理）｜IV/RV 0.58×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 315,817 股

📆 12-24 Forward Structure
存量OI: C 284.6k / P 270.5k，今日变化ΔOI: C +26.2k / P +31.6k，平值价格ATM: C $3.97 / P $2.75 ｜ ATM IV 12.7%，净 delta 敞口 126k shares
Top ΔOI: P 710 +6,803 ｜ P 695 +5,265 ｜ C 740 +4,594
仓位参考: Max Pain 718 ｜ Call Wall 750（+2.5%，弱）（OI 14.1k） ｜ Put Wall 710（-2.9%，弱）（OI 13.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 12.7%｜历史 Rank 52%（近端代理）｜IV/RV 0.57×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 126,092 股

📆 12-28 Forward Structure
存量OI: C 65.6k / P 43.2k，今日变化ΔOI: C +19.1k / P +20.3k，平值价格ATM: C $5.06 / P $3.60 ｜ ATM IV 10.5%，净 delta 敞口 290k shares
Top ΔOI: P 714 +3,255 ｜ P 715 +2,553 ｜ P 719 +1,536
仓位参考: Max Pain 715 ｜ Call Wall 725（-0.9%）（OI 9.5k） ｜ Put Wall 714（-2.4%，弱）（OI 3.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 10.5%｜历史 Rank 52%（近端代理）｜IV/RV 0.47×（近似）｜净 delta 敞口 正 290,464 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/SPY_evening.json