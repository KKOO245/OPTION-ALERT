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
🟡 **近现价集中开仓**: 12-24 660P ΔOI +6,379（距现价 -1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 669.19 → 今开 667.98（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 673.74 ｜ 低 666.40

Options: P/C成交量 0.65 | OI比 1.57 | ATM IV 25.1% | Skew 2.1pp | Term 0.77 | ExpMove ±0.9%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价中性（Skew 2.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.57×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 84% ｜ P/C OI(近端) 45%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 84%）｜近端持仓结构中性（P/C OI 分位 45%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.9% ｜ 12-28（5D）±1.3% ｜ 12-29（6D）±1.6% ｜ 12-30（7D）±1.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 386,319,435 | GEX Change vs 上次快照 355,209,512 | Flip: Primary Flip: 666.83（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 2721 / LOW 487 / INVALID 2786
结构观察区: Primary Flip 666.83（全链重定价，覆盖 97%）
最近结构参考: Flip 667（现价高于该位 0.9%）
量化视角： 正 Gamma（3.86亿，历史分位偏正区，比 84% 的交易日更正）｜正 Gamma 增强（+3.55亿）｜现价位于 Flip 上方 0.91%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 668（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 667（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 630.0P — Vol 40,002 | 最新价 $0.91 | OI 55369→77187 (ΔOI +21818张) | ΔOI/Volume 54.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21818张（+39.4% vs前日OI），连续性待观察（方向未知）
12-31 595.0P — Vol 20,719 | 最新价 $0.26 | OI 28108→48097 (ΔOI +19989张) | ΔOI/Volume 96.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19989张（+71.1% vs前日OI），连续性待观察（方向未知）
12-23 670.0C — Vol 62,945 | 最新价 $2.94 | OI 2235→8734 (ΔOI +6499张) | ΔOI/Volume 10.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6499张（+290.8% vs前日OI），连续性待观察（方向未知）
12-24 660.0P — Vol 24,777 | 最新价 $0.97 | OI 6153→12532 (ΔOI +6379张) | ΔOI/Volume 25.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6379张（+103.7% vs前日OI），连续性待观察（方向未知）
01-15 665.0P — Vol 14,099 | 最新价 $11.23 | OI 24535→30755 (ΔOI +6220张) | ΔOI/Volume 44.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6220张（+25.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 60,905 张（Put 54,406 / Call 6,499），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $7M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 112.2k / P 176.5k，今日成交量: C 541.9k / P 349.7k，平值价格ATM: C $1.52 / P $2.17 ｜ ATM IV 25.1%，预期波动 ±0.5%，Max Pain 668
Top ΔOI: C 670 +6,499 ｜ C 668 +5,450 ｜ P 660 +5,292

📆 Forward Expiration Structure

12-24  C +27.0k / P +20.4k ｜ Activity HIGH ｜ 1D
12-28  C +11.1k / P +11.0k ｜ Activity HIGH ｜ 5D
12-29  C +10.0k / P +14.7k ｜ Activity HIGH ｜ 6D
12-30  C +7.2k / P +10.9k ｜ Activity HIGH ｜ 7D

📆 12-24 Forward Structure
存量OI: C 208.4k / P 268.8k，今日变化ΔOI: C +27.0k / P +20.4k，平值价格ATM: C $2.69 / P $3.09 ｜ ATM IV 19.1%，净 delta 敞口 956k shares
Top ΔOI: P 660 +6,379 ｜ C 690 +5,069 ｜ C 680 +3,391
仓位参考: Max Pain 665 ｜ Call Wall 685（+1.8%，弱）（OI 15.8k） ｜ Put Wall 660（-1.9%，弱）（OI 12.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 19.1%｜历史 Rank 74%（近端代理）｜IV/RV 0.61×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 956,436 股

📆 12-28 Forward Structure
存量OI: C 46.9k / P 72.0k，今日变化ΔOI: C +11.1k / P +11.0k，平值价格ATM: C $4.22 / P $4.49 ｜ ATM IV 13.4%，净 delta 敞口 194k shares
Top ΔOI: P 660 +1,719 ｜ C 684 +1,239 ｜ C 711 +1,015
仓位参考: Max Pain 658 ｜ Call Wall 655（-2.7%，弱）（OI 2.6k） ｜ Put Wall 669（-0.6%，弱）（OI 2.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 13.4%｜历史 Rank 74%（近端代理）｜IV/RV 0.43×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 194,090 股

📆 12-29 Forward Structure
存量OI: C 42.9k / P 59.4k，今日变化ΔOI: C +10.0k / P +14.7k，平值价格ATM: C $5.45 / P $4.95 ｜ ATM IV 15.1%，净 delta 敞口 67k shares
Top ΔOI: P 665 +3,910 ｜ P 660 +3,789 ｜ C 690 +2,338
仓位参考: Max Pain 665 ｜ Call Wall 670（-0.4%）（OI 18.3k） ｜ Put Wall 665（-1.2%）（OI 21.2k）
量化解读： 存量 Put 重｜ATM IV 15.1%｜历史 Rank 74%（近端代理）｜IV/RV 0.48×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 66,559 股

📆 12-30 Forward Structure
存量OI: C 25.3k / P 25.6k，今日变化ΔOI: C +7.2k / P +10.9k，平值价格ATM: C $6.23 / P $6.02 ｜ ATM IV 16.5%，净 delta 敞口 134k shares
Top ΔOI: C 695 +1,562 ｜ P 631 +1,351
仓位参考: Max Pain 661 ｜ Call Wall 680（+1.1%，弱）（OI 1.9k） ｜ Put Wall 660（-1.9%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜ATM IV 16.5%｜历史 Rank 74%（近端代理）｜IV/RV 0.52×（近似）｜净 delta 敞口 正 134,099 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 19.1% vs 12-28 13.4%（差 +5.7pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/QQQ_morning.json