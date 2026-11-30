# 期权晚报 2026-11-30（快照 16:40 ET）

📊 市场环境

SPY $732.92 ｜ QQQ $658.15
VIX 21.96 ↓7.8%（5D -17.5%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 29.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-11-30

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 待公布 ｜ 前值 55.5
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 待公布 ｜ 前值 7.523
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-01 745C ΔOI +7,828（距现价 +1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 731.83 → 收盘 732.92（+0.1%） ｜ 今日高 735.74 ｜ 低 728.83 ｜ 昨收 728.32 → 收盘 732.92（+0.6%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-07，窗口结束前不做对错判定）

Options: P/C成交量 0.91 | OI比 1.64 | ATM IV 26.1% | Skew 10.9pp | Term 0.65 | ExpMove ±0.8%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.65，近月 IV 高于远月）｜保护溢价显著（Skew 10.9pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.91×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.64×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 56% ｜ P/C OI(近端) 33%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 56%）｜近端持仓结构中性（P/C OI 分位 33%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-01（1D）±0.8% ｜ 12-02（2D）±1.1% ｜ 12-03（3D）±1.5% ｜ 12-04（4D）±1.7%
   ⇒ IV–VIX Spread: +4.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,028,103 | GEX Change vs 上次快照 58,681,241 | Flip: Primary Flip: 732.88（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 89%（带内） ｜ IV 有效性: VALID 3015 / LOW 589 / INVALID 1930
结构观察区: Primary Flip 732.88（全链重定价，覆盖 89%）
最近结构参考: Flip 733（现价高于该位 0.0%）
量化视角： 正 Gamma（203万，历史分位 56%，中性区）｜由负转正（+5868万）｜现价位于 Flip 上方 0.01%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 727（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 733（全链重定价，覆盖 89%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 690.0P — Vol 30,367 | 最新价 $3.03 | OI 43863→57240 (ΔOI +13377张) | ΔOI/Volume 44.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13377张（+30.5% vs前日OI），连续性待观察（方向未知）
12-01 745.0C — Vol 39,819 | 最新价 $0.07 | OI 1921→9749 (ΔOI +7828张) | ΔOI/Volume 19.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7828张（+407.5% vs前日OI），连续性待观察（方向未知）
12-04 700.0P — Vol 17,171 | 最新价 $0.61 | OI 21685→27966 (ΔOI +6281张) | ΔOI/Volume 36.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6281张（+29.0% vs前日OI），连续性待观察（方向未知）
12-01 705.0P — Vol 3,894 | 最新价 $0.04 | OI 1173→6926 (ΔOI +5753张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5753张（+490.4% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 33,239 张（Put 25,411 / Call 7,828），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $4M，买/卖方向不可观测）｜彩票/名义 1 档（价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-01  C +24.3k / P +14.5k ｜ Activity HIGH ｜ 1D
12-02  C +23.6k / P +6.1k ｜ Activity HIGH ｜ 2D
12-03  C +3.4k / P +4.4k ｜ Activity HIGH ｜ 3D
12-04  C +4.2k / P +43.0k ｜ Activity HIGH ｜ 4D

📆 12-01 Forward Structure
存量OI: C 109.3k / P 74.7k，今日变化ΔOI: C +24.3k / P +14.5k，平值价格ATM: C $2.51 / P $3.22 ｜ ATM IV 18.6%，净 delta 敞口 293k shares
Top ΔOI: C 745 +7,828 ｜ P 705 +5,753 ｜ C 734 +3,749
仓位参考: Max Pain 719 ｜ Call Wall 745（+1.6%）（OI 9.7k） ｜ Put Wall 720（-1.8%，弱）（OI 2.8k）
量化解读： 存量 Call 重｜ATM IV 18.6%｜历史 Rank 92%（近端代理）｜IV/RV 0.69×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 292,658 股

📆 12-02 Forward Structure
存量OI: C 91.0k / P 96.1k，今日变化ΔOI: C +23.6k / P +6.1k，平值价格ATM: C $4.05 / P $4.39 ｜ ATM IV 19.3%，净 delta 敞口 498k shares
Top ΔOI: C 749 +2,197 ｜ C 734 +2,006 ｜ C 740 +1,595
仓位参考: Max Pain 713 ｜ Call Wall 715（-2.4%）（OI 9.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 19.3%｜历史 Rank 92%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 498,415 股

📆 12-03 Forward Structure
存量OI: C 30.8k / P 57.3k，今日变化ΔOI: C +3.4k / P +4.4k，平值价格ATM: C $5.36 / P $5.40 ｜ ATM IV 19.9%，净 delta 敞口 32k shares
Top ΔOI: P 724 +577 ｜ C 763 +451
仓位参考: Max Pain 718 ｜ Call Wall 725（-1.1%，弱）（OI 1.4k）
量化解读： 存量 Put 重｜ATM IV 19.9%｜历史 Rank 92%（近端代理）｜IV/RV 0.74×（近似）｜净 delta 敞口 正 31,573 股

📆 12-04 Forward Structure
存量OI: C 310.2k / P 315.1k，今日变化ΔOI: C +4.2k / P +43.0k，平值价格ATM: C $6.33 / P $6.36 ｜ ATM IV 20.5%，净 delta 敞口 -389k shares
Top ΔOI: C 740 -8,223 ｜ P 700 +6,281
仓位参考: Max Pain 720 ｜ Call Wall 740（+1.0%，弱）（OI 17.8k） ｜ Put Wall 720（-1.8%，弱）（OI 12.8k）
量化解读： 存量两侧均衡｜ATM IV 20.5%｜历史 Rank 92%（近端代理）｜IV/RV 0.76×（近似）｜净 delta 敞口 负 389,088 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/SPY_evening.json