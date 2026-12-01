# 期权晨报 2026-12-01（快照 10:20 ET）

📊 市场环境

SPY $736.62 ｜ QQQ $665.19
VIX 20.39 ↓7.2%（5D -22.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 35.2（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-01

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 55.4 ｜ 前值 55.5　✅ 今日已公布
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 7.739 ｜ 前值 7.525　✅ 今日已公布
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（3D）ATM IV 134.6% vs 12-11 118.5%（差 +16.1pp），覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）


## NBIS

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 95.33 → 今开 97.97（+2.8%） | 较昨收变动（含盘初走势） ｜ 今日高 106.25 ｜ 低 97.72

Options: P/C成交量 0.44 | OI比 0.61 | ATM IV 134.6% | Skew 7.6pp | Term 0.77 | ExpMove ±9.9%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价显著（Skew 7.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.44×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±9.9% ｜ 12-11（10D）±15.6% ｜ 12-18（17D）±19.9% ｜ 12-24（23D）±21.9%
   ⇒ IV–VIX Spread: +114.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,251,377 | GEX Change vs 上次快照 5,019,296 | Flip: Primary Flip: 91.39（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 568 / LOW 87 / INVALID 163
结构观察区: Primary Flip 91.39（全链重定价，覆盖 100%）
最近结构参考: Flip 91（现价高于该位 13.7%）
量化视角： 正 Gamma（725万，无历史分位）｜正 Gamma 增强（+502万）｜现价位于 Flip 上方 13.70%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 93（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 125.0C — Vol 3,619 | 最新价 $1.85 | OI 1876→4462 (ΔOI +2586张) | ΔOI/Volume 71.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2586张（+137.8% vs前日OI），连续性待观察（方向未知）
12-04 93.0P — Vol 2,047 | 最新价 $4.15 | OI 41→1133 (ΔOI +1092张) | ΔOI/Volume 53.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1092张（+2663.4% vs前日OI），连续性待观察（方向未知）
12-04 120.0C — Vol 3,625 | 最新价 $0.30 | OI 2245→3174 (ΔOI +929张) | ΔOI/Volume 25.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增929张（+41.4% vs前日OI），连续性待观察（方向未知）
12-04 101.0C — Vol 1,271 | 最新价 $3.05 | OI 107→928 (ΔOI +821张) | ΔOI/Volume 64.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增821张（+767.3% vs前日OI），连续性待观察（方向未知）
12-04 96.0P — Vol 1,895 | 最新价 $5.60 | OI 97→841 (ΔOI +744张) | ΔOI/Volume 39.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增744张（+767.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 6,172 张（Put 1,836 / Call 4,336），跨 2 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +7.5k / P +7.6k ｜ Activity HIGH ｜ 3D
12-11  C +2.2k / P +1.8k ｜ Activity HIGH ｜ 10D
12-18  C +2.9k / P +0.5k ｜ Activity HIGH ｜ 17D
12-24  C +0.5k / P +79 ｜ Activity HIGH ｜ 23D

📆 12-04 Forward Structure
存量OI: C 60.3k / P 36.6k，今日变化ΔOI: C +7.5k / P +7.6k，平值价格ATM: C $5.00 / P $5.34 ｜ ATM IV 134.6%，净 delta 敞口 246k shares
Top ΔOI: C 125 -2,577 ｜ P 93 +1,092 ｜ C 120 +929
仓位参考: Max Pain 93 ｜ Call Wall 100（-3.8%，弱）（OI 4.8k） ｜ Put Wall 95（-8.6%，弱）（OI 1.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 134.6%｜历史 Rank 80%（近端代理）｜IV/RV 0.89×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 245,578 股

📆 12-11 Forward Structure
存量OI: C 16.2k / P 18.0k，今日变化ΔOI: C +2.2k / P +1.8k，平值价格ATM: C $7.95 / P $8.25 ｜ ATM IV 118.5%，净 delta 敞口 51k shares
Top ΔOI: C 100 +491 ｜ C 130 +433
仓位参考: Max Pain 100 ｜ Call Wall 100（-3.8%，弱）（OI 1.3k） ｜ Put Wall 100（-3.8%，弱）（OI 1.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 118.5%｜历史 Rank 80%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 50,811 股

📆 12-18 Forward Structure
存量OI: C 154.3k / P 113.5k，今日变化ΔOI: C +2.9k / P +0.5k，平值价格ATM: C $9.82 / P $10.90 ｜ ATM IV 114.3%，净 delta 敞口 102k shares
Top ΔOI: C 125 +2,586 ｜ C 135 +543 ｜ P 80 -480
仓位参考: Max Pain 135 ｜ Call Wall 100（-3.8%，弱）（OI 4.2k） ｜ Put Wall 100（-3.8%，弱）（OI 3.8k）
量化解读： 存量 Call 重｜ATM IV 114.3%｜历史 Rank 80%（近端代理）｜IV/RV 0.75×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 101,961 股

📆 12-24 Forward Structure
存量OI: C 9.2k / P 5.0k，今日变化ΔOI: C +0.5k / P +79，平值价格ATM: C $11.65 / P $11.16 ｜ ATM IV 107.5%，净 delta 敞口 16k shares
Top ΔOI: C 125 +463
仓位参考: Max Pain 110 ｜ Call Wall 110（+5.9%，弱）（OI 0.4k） ｜ Put Wall 100（-3.8%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 107.5%｜历史 Rank 80%（近端代理）｜IV/RV 0.71×（近似）｜净 delta 敞口 正 15,625 股

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 134.6% vs 12-11 118.5%（差 +16.1pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/NBIS_morning.json