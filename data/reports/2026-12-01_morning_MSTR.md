# 期权晨报 2026-12-01（快照 10:20 ET）

📊 市场环境

SPY $736.62 ｜ QQQ $665.26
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
🟡 **事件差分**: 12-04 ATM IV 108.3% vs 12-11 95.7%（差 +12.6pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-04 88C ΔOI +4,610（距现价 +2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 79.55 → 今开 85.02（+6.9%） | 较昨收变动（含盘初走势） ｜ 今日高 87.41 ｜ 低 84.20

Options: P/C成交量 1.32 | OI比 0.57 | ATM IV 108.3% | Skew 7.8pp | Term 0.82 | ExpMove ±8.2%（近端） | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜保护溢价显著（Skew 7.8pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.57）+ 当日成交偏 Put（P/C量 1.32）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.32×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±8.2% ｜ 12-11（10D）±13.4% ｜ 12-18（17D）±15.7% ｜ 12-24（23D）±17.9%
   ⇒ IV–VIX Spread: +87.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 60,454,219 | GEX Change vs 上次快照 35,644,653 | Flip: Primary Flip: 76.05（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 452 / LOW 195 / INVALID 297
结构观察区: Primary Flip 76.05（全链重定价，覆盖 100%）
Call Wall 85（弱结构｜现价高于该位 0.6%）
最近结构参考: Call Wall 85（现价高于该位 0.6%）
量化视角： 正 Gamma（6045万，无历史分位）｜正 Gamma 增强（+3564万）｜现价位于 Flip 上方 12.43%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 81（MaxPain，仅结算参考） / 85（Call Wall，弱结构）。
• Gamma 区域：切换参考 76（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 88.0C — Vol 5,658 | 最新价 $1.22 | OI 17150→21760 (ΔOI +4610张) | ΔOI/Volume 81.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4610张（+26.9% vs前日OI），连续性待观察（方向未知）
12-04 83.0C — Vol 5,410 | 最新价 $2.62 | OI 17213→21145 (ΔOI +3932张) | ΔOI/Volume 72.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3932张（+22.8% vs前日OI），连续性待观察（方向未知）
12-04 77.0P — Vol 10,365 | 最新价 $2.88 | OI 5912→9001 (ΔOI +3089张) | ΔOI/Volume 29.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3089张（+52.2% vs前日OI），连续性待观察（方向未知）
12-04 71.0P — Vol 10,758 | 最新价 $1.19 | OI 2581→5325 (ΔOI +2744张) | ΔOI/Volume 25.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2744张（+106.3% vs前日OI），连续性待观察（方向未知）
12-04 91.0C — Vol 5,779 | 最新价 $0.73 | OI 17334→19367 (ΔOI +2033张) | ΔOI/Volume 35.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2033张（+11.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 16,408 张（Put 5,833 / Call 10,575），跨 1 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +21.8k / P +12.5k ｜ Activity HIGH ｜ 3D
12-11  C +3.0k / P +8.6k ｜ Activity HIGH ｜ 10D
12-18  C +2.5k / P +4.0k ｜ Activity HIGH ｜ 17D
12-24  C +0.6k / P +4.8k ｜ Activity HIGH ｜ 23D

📆 12-04 Forward Structure
存量OI: C 283.5k / P 161.2k，今日变化ΔOI: C +21.8k / P +12.5k，平值价格ATM: C $3.20 / P $3.85 ｜ ATM IV 108.3%，净 delta 敞口 835k shares
Top ΔOI: C 88 +4,610 ｜ C 83 +3,932 ｜ P 77 +3,089
仓位参考: Max Pain 81 ｜ Call Wall 90（+5.3%，弱）（OI 38.7k） ｜ Put Wall 77（-9.9%，弱）（OI 9.0k）
量化解读： 存量 Call 重｜ATM IV 108.3%｜历史 Rank 85%（近端代理）｜IV/RV 1.50×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 835,488 股

📆 12-11 Forward Structure
存量OI: C 23.3k / P 61.7k，今日变化ΔOI: C +3.0k / P +8.6k，平值价格ATM: C $5.82 / P $5.65 ｜ ATM IV 95.7%，净 delta 敞口 104k shares
Top ΔOI: P 66 +2,017 ｜ P 76 +1,050
仓位参考: Max Pain 85 ｜ Call Wall 90（+5.3%，弱）（OI 2.3k） ｜ Put Wall 80（-6.4%，弱）（OI 3.8k）
量化解读： 存量 Put 重｜ATM IV 95.7%｜历史 Rank 85%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 104,444 股

📆 12-18 Forward Structure
存量OI: C 266.9k / P 208.6k，今日变化ΔOI: C +2.5k / P +4.0k，平值价格ATM: C $6.70 / P $6.70 ｜ ATM IV 91.5%，净 delta 敞口 87k shares
Top ΔOI: P 50 +1,538 ｜ P 70 +781
仓位参考: Max Pain 100 ｜ Call Wall 85（-0.6%，弱）（OI 9.7k） ｜ Put Wall 77（-9.9%，弱）（OI 13.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 91.5%｜历史 Rank 85%（近端代理）｜IV/RV 1.27×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 86,775 股

📆 12-24 Forward Structure
存量OI: C 9.4k / P 20.0k，今日变化ΔOI: C +0.6k / P +4.8k，平值价格ATM: C $8.00 / P $7.30 ｜ ATM IV 88.6%，净 delta 敞口 -49k shares
Top ΔOI: P 75 +1,165 ｜ P 60 +1,081
仓位参考: Max Pain 105 ｜ Call Wall 90（+5.3%，弱）（OI 0.5k） ｜ Put Wall 90（+5.3%，弱）（OI 1.3k）
量化解读： 存量 Put 重｜ATM IV 88.6%｜历史 Rank 85%（近端代理）｜IV/RV 1.23×（近似）｜净 delta 敞口 负 48,741 股

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 108.3% vs 12-11 95.7%（差 +12.6pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/MSTR_morning.json