# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $735.38 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **事件差分**: 12-24 ATM IV 77.8% vs 12-31 66.1%（差 +11.7pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 100C ΔOI +820（距现价 +3.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 97.08 → 今开 96.85（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 98.00 ｜ 低 95.19

Options: P/C成交量 0.27 | OI比 0.54 | ATM IV 77.8% | Skew -9.9pp | Term 0.93 | ExpMove ±3.9%（近端） | Rank 53%
量化视角： IV 中性（Rank 53%）｜期限结构正常（Term 0.93）｜Put 保护异常便宜（Skew -9.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.54）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.27×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±3.9% ｜ 12-31（8D）±7.9% ｜ 01-08（16D）±13.2% ｜ 01-15（23D）±14.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 32,748,353 | GEX Change vs 上次快照 2,386,357 | Flip: Primary Flip: 90.44（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 401 / LOW 218 / INVALID 301
结构观察区: Primary Flip 90.44（全链重定价，覆盖 99%）
Call Wall 100（弱结构｜现价低于该位 3.5%）
最近结构参考: Call Wall 100（现价低于该位 3.5%）
量化视角： 正 Gamma（3275万，无历史分位）｜正 Gamma 增强（+239万）｜现价位于 Flip 上方 6.75%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 92（MaxPain，仅结算参考）；上方 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 100.0C — Vol 4,090 | 最新价 $1.27 | OI 7171→7991 (ΔOI +820张) | ΔOI/Volume 20.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增820张（+11.4% vs前日OI），连续性待观察（方向未知）
12-24 98.0P — Vol 774 | 最新价 $3.00 | OI 53→768 (ΔOI +715张) | ΔOI/Volume 92.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增715张（+1349.1% vs前日OI），连续性待观察（方向未知）
12-24 101.0C — Vol 930 | 最新价 $1.07 | OI 713→1388 (ΔOI +675张) | ΔOI/Volume 72.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增675张（+94.7% vs前日OI），连续性待观察（方向未知）
12-24 99.0C — Vol 1,365 | 最新价 $1.50 | OI 7435→8100 (ΔOI +665张) | ΔOI/Volume 48.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增665张（+8.9% vs前日OI），连续性待观察（方向未知）
01-15 110.0C — Vol 1,698 | 最新价 $3.00 | OI 2608→3254 (ΔOI +646张) | ΔOI/Volume 38.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增646张（+24.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,521 张（Put 715 / Call 2,806），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +3.8k / P +1.4k ｜ Activity HIGH ｜ 1D
12-31  C +1.2k / P +3.3k ｜ Activity HIGH ｜ 8D
01-08  C +0.5k / P +0.6k ｜ Activity HIGH ｜ 16D
01-15  C +1.8k / P +0.3k ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 69.8k / P 37.4k，今日变化ΔOI: C +3.8k / P +1.4k，平值价格ATM: C $2.15 / P $1.61 ｜ ATM IV 77.8%，净 delta 敞口 60k shares
Top ΔOI: C 100 +820 ｜ P 98 +715 ｜ C 101 +675
仓位参考: Max Pain 92 ｜ Call Wall 95（-1.6%，弱）（OI 8.5k） ｜ Put Wall 90（-6.8%，弱）（OI 3.7k）
量化解读： 存量 Call 重｜ATM IV 77.8%｜历史 Rank 53%（近端代理）｜IV/RV 1.03×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 59,820 股

📆 12-31 Forward Structure
存量OI: C 20.1k / P 15.4k，今日变化ΔOI: C +1.2k / P +3.3k，平值价格ATM: C $4.16 / P $3.44 ｜ ATM IV 66.1%，净 delta 敞口 -29k shares
Top ΔOI: C 105 +572 ｜ P 87 +559
仓位参考: Max Pain 95 ｜ Call Wall 92（-4.7%，弱）（OI 2.3k） ｜ Put Wall 100（+3.6%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 66.1%｜历史 Rank 53%（近端代理）｜IV/RV 0.88×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 29,173 股

📆 01-08 Forward Structure
存量OI: C 6.8k / P 8.2k，今日变化ΔOI: C +0.5k / P +0.6k，平值价格ATM: C $6.05 / P $6.67 ｜ ATM IV 70.4%，净 delta 敞口 14k shares
Top ΔOI: C 105 +81
仓位参考: Max Pain 95 ｜ Call Wall 95（-1.6%）（OI 1.5k） ｜ Put Wall 90（-6.8%，弱）（OI 0.5k）
量化解读： 存量 Put 重｜ATM IV 70.4%｜历史 Rank 53%（近端代理）｜IV/RV 0.93×（近似）｜净 delta 敞口 正 13,822 股

01-15（MEDIUM △）Top ΔOI: 110C +646 ｜ 107C +310
01-15（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 100（+3.6%，弱）（OI 4.2k） ｜ Put Wall 90（-6.8%，弱）（OI 4.6k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 77.8% vs 12-31 66.1%（差 +11.7pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/COIN_morning.json