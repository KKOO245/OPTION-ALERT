# 期权晨报 2026-12-01（快照 10:20 ET）

📊 市场环境

SPY $736.62 ｜ QQQ $665.22
VIX 20.39 ↓7.2%（5D -22.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 35.1（fear）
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
🟡 **近现价集中开仓**: 12-02 160C ΔOI +9,835（距现价 +1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 152.55 → 今开 157.10（+3.0%） | 较昨收变动（含盘初走势） ｜ 今日高 159.98 ｜ 低 155.83

Options: P/C成交量 0.54 | OI比 0.43 | ATM IV 90.6% | Skew 1.7pp | Term 0.67 | ExpMove ±4.3%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.67，近月 IV 高于远月）｜保护溢价薄（Skew 1.7pp）｜存量 Call 偏重（OI比 0.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.54×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.43×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-02（1D）±4.3% ｜ 12-04（3D）±6.4% ｜ 12-07（6D）±7.1% ｜ 12-09（8D）±7.9%
   ⇒ IV–VIX Spread: +70.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 219,836,980 | GEX Change vs 上次快照 101,127,573 | Flip: Primary Flip: 143.87（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1345 / LOW 298 / INVALID 709
结构观察区: Primary Flip 143.87（全链重定价，覆盖 99%）
最近结构参考: Flip 144（现价高于该位 9.5%）
量化视角： 正 Gamma（2.20亿，无历史分位）｜正 Gamma 增强（+1.01亿）｜现价位于 Flip 上方 9.52%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 148（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 144（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-02 215.0C — Vol 23,529 | 最新价 $0.01 | OI 571→24083 (ΔOI +23512张) | ΔOI/Volume 99.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23512张（+4117.7% vs前日OI），连续性待观察（方向未知）
12-02 160.0C — Vol 38,756 | 最新价 $1.36 | OI 6793→16628 (ΔOI +9835张) | ΔOI/Volume 25.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9835张（+144.8% vs前日OI），连续性待观察（方向未知）
12-02 167.5C — Vol 19,601 | 最新价 $0.40 | OI 11192→20792 (ΔOI +9600张) | ΔOI/Volume 49.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9600张（+85.8% vs前日OI），连续性待观察（方向未知）
12-04 170.0C — Vol 35,728 | 最新价 $0.88 | OI 25805→34894 (ΔOI +9089张) | ΔOI/Volume 25.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9089张（+35.2% vs前日OI），连续性待观察（方向未知）
12-04 160.0C — Vol 45,634 | 最新价 $2.65 | OI 53743→62288 (ΔOI +8545张) | ΔOI/Volume 18.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8545张（+15.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 60,581 张（Put 0 / Call 60,581），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-02  C +116.3k / P +42.5k ｜ Activity HIGH ｜ 1D
12-04  C +82.1k / P +39.8k ｜ Activity HIGH ｜ 3D
12-07  C +21.0k / P +7.1k ｜ Activity HIGH ｜ 6D
12-09  C +6.0k / P +2.1k ｜ Activity HIGH ｜ 8D

📆 12-02 Forward Structure
存量OI: C 214.9k / P 92.0k，今日变化ΔOI: C +116.3k / P +42.5k，平值价格ATM: C $3.45 / P $3.28 ｜ ATM IV 90.6%，净 delta 敞口 3.8M shares
Top ΔOI: C 160 +9,835 ｜ C 167 +9,600
仓位参考: Max Pain 148 ｜ Call Wall 167.5（+6.3%，弱）（OI 20.8k） ｜ Put Wall 145（-8.0%，弱）（OI 7.0k）
量化解读： 存量 Call 重｜ATM IV 90.6%｜历史 Rank 94%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,826,644 股

📆 12-04 Forward Structure
存量OI: C 543.8k / P 367.0k，今日变化ΔOI: C +82.1k / P +39.8k，平值价格ATM: C $5.20 / P $4.94 ｜ ATM IV 84.8%，净 delta 敞口 1.7M shares
Top ΔOI: C 170 +9,089 ｜ C 160 +8,545 ｜ C 172 +8,288
仓位参考: Max Pain 150 ｜ Call Wall 160（+1.5%）（OI 62.3k） ｜ Put Wall 150（-4.8%，弱）（OI 11.9k）
量化解读： 存量 Call 重｜ATM IV 84.8%｜历史 Rank 94%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,727,019 股

📆 12-07 Forward Structure
存量OI: C 47.6k / P 19.9k，今日变化ΔOI: C +21.0k / P +7.1k，平值价格ATM: C $5.50 / P $5.65 ｜ ATM IV 68.4%，净 delta 敞口 450k shares
Top ΔOI: C 180 +5,299 ｜ C 160 +2,252 ｜ C 155 +2,134
仓位参考: Max Pain 150 ｜ Call Wall 160（+1.5%，弱）（OI 4.9k） ｜ Put Wall 150（-4.8%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 68.4%｜历史 Rank 94%（近端代理）｜IV/RV 0.56×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 450,129 股

📆 12-09 Forward Structure
存量OI: C 13.5k / P 7.9k，今日变化ΔOI: C +6.0k / P +2.1k，平值价格ATM: C $6.60 / P $5.85 ｜ ATM IV 66.7%，净 delta 敞口 162k shares
Top ΔOI: C 160 +1,771 ｜ C 165 +1,124
仓位参考: Max Pain 152 ｜ Call Wall 160（+1.5%，弱）（OI 2.1k） ｜ Put Wall 142（-9.9%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 66.7%｜历史 Rank 94%（近端代理）｜IV/RV 0.54×（近似）｜净 delta 敞口 正 161,508 股

📅 事件差分（观察，非因果）: 12-02（1D）ATM IV 90.6% vs 12-04 84.8%（差 +5.8pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/NVDA_morning.json