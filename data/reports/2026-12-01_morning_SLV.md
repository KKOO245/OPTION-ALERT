# 期权晨报 2026-12-01（快照 10:20 ET）

📊 市场环境

SPY $736.62 ｜ QQQ $665.30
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
🔴 **事件差分**: 12-02（1D）ATM IV 53.7% vs 12-04 0.0%（差 +53.7pp），覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-02 37P ΔOI +1,229（距现价 -4.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-09 41C ΔOI +662 占该期限总 OI 10.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SLV

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 38.80 → 今开 39.33（+1.4%） | 较昨收变动（含盘初走势） ｜ 今日高 39.65 ｜ 低 38.87

Options: P/C成交量 0.47 | OI比 0.57 | ATM IV 53.7% | Skew 4.7pp | Term 0.88 | ExpMove ±2.7%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.88，近月 IV 高于远月）｜保护溢价中性（Skew 4.7pp）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-02（1D）±2.7% ｜ 12-04（3D）±0.0% ｜ 12-07（6D）±4.6% ｜ 12-09（8D）±6.3%
   ⇒ IV–VIX Spread: +33.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 34,385,850 | GEX Change vs 上次快照 16,863,570 | Flip: Primary Flip: 37.81（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 716 / LOW 285 / INVALID 767
结构观察区: Primary Flip 37.81（全链重定价，覆盖 99%）
Put Wall 40（弱结构｜现价低于该位 1.9%）
最近结构参考: Put Wall 40（现价低于该位 1.9%）
量化视角： 正 Gamma（3439万，无历史分位）｜正 Gamma 增强（+1686万）｜现价位于 Flip 上方 3.82%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 38（MaxPain，仅结算参考）；上方 40（Put Wall，弱结构）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 40.0C — Vol 48,575 | 最新价 $0.45 | OI 3827→13574 (ΔOI +9747张) | ΔOI/Volume 20.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9747张（+254.7% vs前日OI），连续性待观察（方向未知）
12-18 36.5P — Vol 4,295 | 最新价 $0.84 | OI 222→4372 (ΔOI +4150张) | ΔOI/Volume 96.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4150张（+1869.4% vs前日OI），连续性待观察（方向未知）
12-18 34.5P — Vol 4,161 | 最新价 $0.44 | OI 267→4182 (ΔOI +3915张) | ΔOI/Volume 94.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3915张（+1466.3% vs前日OI），连续性待观察（方向未知）
12-04 20.0P — Vol 3,100 | 最新价 $0.01 | OI 44→3100 (ΔOI +3056张) | ΔOI/Volume 98.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3056张（+6945.4% vs前日OI），连续性待观察（方向未知）
12-04 36.0P — Vol 3,586 | 最新价 $0.15 | OI 1975→4886 (ΔOI +2911张) | ΔOI/Volume 81.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2911张（+147.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 23,779 张（Put 14,032 / Call 9,747），跨 2 个期限｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-02  C +5.9k / P +5.6k ｜ Activity HIGH ｜ 1D
12-04  C +13.7k / P +12.3k ｜ Activity HIGH ｜ 3D
12-07  C +2.3k / P +1.3k ｜ Activity HIGH ｜ 6D
12-09  C +1.4k / P +0.7k ｜ Activity HIGH ｜ 8D

📆 12-02 Forward Structure
存量OI: C 25.0k / P 14.2k，今日变化ΔOI: C +5.9k / P +5.6k，平值价格ATM: C $0.67 / P $0.39 ｜ ATM IV 53.7%，净 delta 敞口 39k shares
Top ΔOI: P 37 +1,229 ｜ C 39 +1,067 ｜ P 37 +911
仓位参考: Max Pain 38 ｜ Call Wall 42（+7.0%）（OI 5.4k） ｜ Put Wall 37.5（-4.5%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 53.7%｜历史 Rank 86%（近端代理）｜IV/RV 1.03×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 39,221 股

📆 12-04 Forward Structure
存量OI: C 140.3k / P 37.1k，今日变化ΔOI: C +13.7k / P +12.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 335k shares
Top ΔOI: C 40 +9,747 ｜ P 36 +2,911
仓位参考: Max Pain 40 ｜ Call Wall 40（+1.9%，弱）（OI 13.6k） ｜ Put Wall 36（-8.3%，弱）（OI 4.9k）
量化解读： 存量 Call 重｜净 delta 敞口 正 335,180 股

📆 12-07 Forward Structure
存量OI: C 8.3k / P 3.8k，今日变化ΔOI: C +2.3k / P +1.3k，平值价格ATM: C $1.08 / P $0.74 ｜ ATM IV 46.6%，净 delta 敞口 20k shares
Top ΔOI: C 42 +1,090 ｜ P 37 +555 ｜ C 41 +322
仓位参考: Max Pain 34 ｜ Call Wall 42（+7.0%，弱）（OI 2.3k） ｜ Put Wall 37.5（-4.5%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 46.6%｜历史 Rank 86%（近端代理）｜IV/RV 0.89×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 19,838 股

📆 12-09 Forward Structure
存量OI: C 4.2k / P 2.1k，今日变化ΔOI: C +1.4k / P +0.7k，平值价格ATM: C $1.50 / P $0.97 ｜ ATM IV 50.5%，净 delta 敞口 43k shares
Top ΔOI: C 41 +662 ｜ P 36 +234
仓位参考: Max Pain 36 ｜ Call Wall 41（+4.5%，弱）（OI 0.7k） ｜ Put Wall 36.5（-7.0%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 50.5%｜历史 Rank 86%（近端代理）｜IV/RV 0.97×（近似）｜净 delta 敞口 正 43,274 股

📅 事件差分（观察，非因果）: 12-02（1D）ATM IV 53.7% vs 12-04 0.0%（差 +53.7pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_put_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/SLV_morning.json