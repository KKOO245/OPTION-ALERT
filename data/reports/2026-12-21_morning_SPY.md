# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.55
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-21 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-22 733C ΔOI +9,946（距现价 +0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 727.39 → 今开 731.34（+0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 733.45 ｜ 低 728.71

Options: P/C成交量 1.18 | OI比 0.90 | ATM IV 20.3% | Skew 2.8pp | Term 0.71 | ExpMove ±0.7%（近端） | Rank 81%
量化视角： IV 历史高位（Rank 81%，期权偏贵）｜期限结构倒挂（Term 0.71，近月 IV 高于远月）｜保护溢价中性（Skew 2.8pp）｜当日成交偏 Put（P/C量 1.18）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.18×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.90×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 72% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 72%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-22（1D）±0.7% ｜ 12-23（2D）±1.0% ｜ 12-24（3D）±1.1% ｜ 12-28（7D）±1.3%
   ⇒ IV–VIX Spread: +2.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 784,125,265 | GEX Change vs 上次快照 245,851,910 | Flip: Primary Flip: 721.90（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 2917 / LOW 548 / INVALID 2663
结构观察区: Primary Flip 721.90（全链重定价，覆盖 97%）
Call Wall 750（弱结构｜现价低于该位 2.8%）
最近结构参考: Flip 722（现价高于该位 1.0%）
量化视角： 正 Gamma（7.84亿，历史分位 72%，中性区）｜正 Gamma 增强（+2.46亿）｜现价位于 Flip 上方 1.02%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 721（MaxPain，仅结算参考）；上方 750（Call Wall，弱结构）。
• Gamma 区域：切换参考 722（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 705.0P — Vol 70,098 | 最新价 $4.70 | OI 28295→89079 (ΔOI +60784张) | ΔOI/Volume 86.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增60784张（+214.8% vs前日OI），连续性待观察（方向未知）
01-15 685.0P — Vol 59,796 | 最新价 $2.48 | OI 29888→79870 (ΔOI +49982张) | ΔOI/Volume 83.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增49982张（+167.2% vs前日OI），连续性待观察（方向未知）
12-31 698.0P — Vol 18,538 | 最新价 $1.21 | OI 8731→23287 (ΔOI +14556张) | ΔOI/Volume 78.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14556张（+166.7% vs前日OI），连续性待观察（方向未知）
01-15 692.0P — Vol 15,329 | 最新价 $3.08 | OI 999→15490 (ΔOI +14491张) | ΔOI/Volume 94.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14491张（+1450.5% vs前日OI），连续性待观察（方向未知）
12-22 733.0C — Vol 11,670 | 最新价 $1.06 | OI 799→10745 (ΔOI +9946张) | ΔOI/Volume 85.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9946张（+1244.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 149,759 张（Put 139,813 / Call 9,946），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $47M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 258.6k / P 232.5k，今日成交量: C 688.1k / P 809.3k，平值价格ATM: C $1.78 / P $1.42 ｜ ATM IV 20.3%，预期波动 ±0.4%，Max Pain 721
Top ΔOI: C 740 +9,657 ｜ C 735 +9,615 ｜ C 729 +8,994

📆 Forward Expiration Structure

12-22  C +47.5k / P +42.4k ｜ Activity HIGH ｜ 1D
12-23  C +15.2k / P +21.9k ｜ Activity HIGH ｜ 2D
12-24  C +26.2k / P +31.6k ｜ Activity HIGH ｜ 3D
12-28  C +19.1k / P +20.3k ｜ Activity HIGH ｜ 7D

📆 12-22 Forward Structure
存量OI: C 128.9k / P 102.7k，今日变化ΔOI: C +47.5k / P +42.4k，平值价格ATM: C $2.95 / P $2.48 ｜ ATM IV 15.8%，净 delta 敞口 905k shares
Top ΔOI: C 733 +9,946 ｜ C 728 +6,139 ｜ C 730 +4,395
仓位参考: Max Pain 714 ｜ Call Wall 733（+0.5%，弱）（OI 10.7k） ｜ Put Wall 710（-2.6%，弱）（OI 5.0k）
量化解读： 存量 Call 重｜ATM IV 15.8%｜历史 Rank 81%（近端代理）｜IV/RV 0.68×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 904,565 股

📆 12-23 Forward Structure
存量OI: C 96.1k / P 77.9k，今日变化ΔOI: C +15.2k / P +21.9k，平值价格ATM: C $3.85 / P $3.21 ｜ ATM IV 15.2%，净 delta 敞口 110k shares
Top ΔOI: P 710 +2,349 ｜ P 722 +2,188 ｜ C 750 +1,854
仓位参考: Max Pain 717 ｜ Call Wall 734（+0.6%）（OI 7.7k） ｜ Put Wall 710（-2.6%，弱）（OI 2.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 15.2%｜历史 Rank 81%（近端代理）｜IV/RV 0.66×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 109,845 股

📆 12-24 Forward Structure
存量OI: C 284.6k / P 270.5k，今日变化ΔOI: C +26.2k / P +31.6k，平值价格ATM: C $4.43 / P $3.55 ｜ ATM IV 14.4%，净 delta 敞口 -99k shares
Top ΔOI: P 710 +6,803 ｜ P 695 +5,265 ｜ C 740 +4,594
仓位参考: Max Pain 718 ｜ Call Wall 750（+2.8%，弱）（OI 14.1k） ｜ Put Wall 710（-2.6%，弱）（OI 13.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 14.4%｜历史 Rank 81%（近端代理）｜IV/RV 0.62×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 99,070 股

📆 12-28 Forward Structure
存量OI: C 65.6k / P 43.2k，今日变化ΔOI: C +19.1k / P +20.3k，平值价格ATM: C $5.29 / P $4.31 ｜ ATM IV 11.6%，净 delta 敞口 146k shares
Top ΔOI: P 714 +3,255 ｜ P 715 +2,553 ｜ P 719 +1,536
仓位参考: Max Pain 715 ｜ Call Wall 725（-0.6%）（OI 9.5k） ｜ Put Wall 714（-2.1%，弱）（OI 3.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 11.6%｜历史 Rank 81%（近端代理）｜IV/RV 0.50×（近似）｜净 delta 敞口 正 145,560 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/SPY_morning.json