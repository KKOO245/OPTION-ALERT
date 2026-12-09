# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.52 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 12:33） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 81.4% vs 12-14 61.7%（差 +19.7pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 137C ΔOI +16,065（距现价 +2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 135.12 → 今开 132.77（-1.7%） | 较昨收变动（含盘初走势） ｜ 今日高 139.34 ｜ 低 130.78

Options: P/C成交量 0.58 | OI比 0.60 | ATM IV 71.9% | Skew 7.8pp | Term 0.81 | ExpMove ±0.0%（近端） | Rank 72%
量化视角： IV 中性（Rank 72%）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价显著（Skew 7.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±0.0% ｜ 12-14（5D）±6.4% ｜ 12-16（7D）±7.2% ｜ 12-18（9D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 58,518,675 | GEX Change vs 上次快照 23,444,761 | Flip: Primary Flip: 131.91（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 814 / LOW 225 / INVALID 1545
结构观察区: Primary Flip 131.91（全链重定价，覆盖 100%）
最近结构参考: Flip 132（现价高于该位 1.8%）
量化视角： 正 Gamma（5852万，无历史分位）｜正 Gamma 增强（+2344万）｜现价位于 Flip 上方 1.77%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 132（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-09 137.0C — Vol 51,477 | 最新价 $1.11 | OI 350→41698 (ΔOI +41348张) | ΔOI/Volume 80.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增41348张（+11813.7% vs前日OI），连续性待观察（方向未知）
12-18 146.0C — Vol 39,401 | 最新价 $1.83 | OI 0→37545 (ΔOI +37545张) | ΔOI/Volume 95.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增37545张（前日OI缺失），连续性待观察（方向未知）
12-18 134.0P — Vol 38,341 | 最新价 $5.27 | OI 297→37344 (ΔOI +37047张) | ΔOI/Volume 96.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增37047张（+12473.7% vs前日OI），连续性待观察（方向未知）
12-18 118.0P — Vol 38,591 | 最新价 $0.96 | OI 2780→38167 (ΔOI +35387张) | ΔOI/Volume 91.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增35387张（+1272.9% vs前日OI），连续性待观察（方向未知）
12-11 145.0C — Vol 6,689 | 最新价 $0.59 | OI 14543→45132 (ΔOI +30589张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增30589张（+210.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 181,916 张（Put 72,434 / Call 109,482），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $20M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 96.0k / P 58.0k，今日成交量: C 192.9k / P 111.6k，平值价格ATM: C $2.65 / P $1.53 ｜ ATM IV 71.9%，预期波动 ±3.1%，Max Pain 132
Top ΔOI: C 137 +41,348 ｜ P 130 +6,763 ｜ C 140 +4,751

📆 Forward Expiration Structure

12-11  C +108.0k / P +31.0k ｜ Activity HIGH ｜ 2D
12-14  C +4.9k / P +5.6k ｜ Activity HIGH ｜ 5D
12-16  C +2.8k / P +1.1k ｜ Activity HIGH ｜ 7D
12-18  C +43.0k / P +75.0k ｜ Activity HIGH ｜ 9D

📆 12-11 Forward Structure
存量OI: C 211.0k / P 138.3k，今日变化ΔOI: C +108.0k / P +31.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 81.4%，净 delta 敞口 2.4M shares
Top ΔOI: C 145 +30,589 ｜ C 147 +22,330 ｜ C 137 +16,065
仓位参考: Max Pain 132 ｜ Call Wall 145（+8.0%）（OI 45.1k） ｜ Put Wall 130（-3.2%，弱）（OI 9.9k）
量化解读： 存量 Call 重｜ATM IV 81.4%｜历史 Rank 72%（近端代理）｜IV/RV 1.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,431,739 股

📆 12-14 Forward Structure
存量OI: C 11.2k / P 9.7k，今日变化ΔOI: C +4.9k / P +5.6k，平值价格ATM: C $4.82 / P $3.80 ｜ ATM IV 61.7%，净 delta 敞口 22k shares
Top ΔOI: P 130 +1,847 ｜ C 135 +767 ｜ C 140 +678
仓位参考: Max Pain 132 ｜ Call Wall 140（+4.3%，弱）（OI 1.1k） ｜ Put Wall 130（-3.2%）（OI 2.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 61.7%｜历史 Rank 72%（近端代理）｜IV/RV 1.30×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 22,309 股

📆 12-16 Forward Structure
存量OI: C 6.3k / P 3.7k，今日变化ΔOI: C +2.8k / P +1.1k，平值价格ATM: C $5.35 / P $4.25 ｜ ATM IV 61.2%，净 delta 敞口 49k shares
Top ΔOI: C 141 +337 ｜ C 140 +214
仓位参考: Max Pain 132 ｜ Call Wall 141（+5.0%，弱）（OI 0.3k） ｜ Put Wall 130（-3.2%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 61.2%｜历史 Rank 72%（近端代理）｜IV/RV 1.29×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 49,356 股

📆 12-18 Forward Structure
存量OI: C 538.1k / P 518.3k，今日变化ΔOI: C +43.0k / P +75.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 73.9%，净 delta 敞口 -336k shares
Top ΔOI: C 146 +37,545 ｜ P 134 +37,047 ｜ P 118 +35,387
仓位参考: Max Pain 140 ｜ Call Wall 146（+8.8%，弱）（OI 37.5k） ｜ Put Wall 134（-0.2%，弱）（OI 37.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 73.9%｜历史 Rank 72%（近端代理）｜IV/RV 1.55×（近似）｜净 delta 敞口 负 336,074 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 81.4% vs 12-14 61.7%（差 +19.7pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/SPCX_morning.json