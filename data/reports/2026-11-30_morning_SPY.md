# 期权晨报 2026-11-30（快照 10:20 ET）

📊 市场环境

SPY $731.27 ｜ QQQ $654.62
VIX 23.20 ↓2.6%（5D -12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.2（fear）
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
🟡 **近现价集中开仓**: 12-01 745C ΔOI +7,828（距现价 +1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 728.32 → 今开 731.83（+0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 733.47 ｜ 低 729.72

Options: P/C成交量 0.83 | OI比 1.64 | ATM IV 28.4% | Skew 4.5pp | Term 0.66 | ExpMove ±1.1%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.66，近月 IV 高于远月）｜保护溢价中性（Skew 4.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.83×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.64×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 55% ｜ P/C OI(近端) 33%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 55%）｜近端持仓结构中性（P/C OI 分位 33%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-01（1D）±1.1% ｜ 12-02（2D）±1.4% ｜ 12-03（3D）±1.7% ｜ 12-04（4D）±1.9%
   ⇒ IV–VIX Spread: +5.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -56,653,138 | GEX Change vs 上次快照 282,539,897 | Flip: Primary Flip: 732.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 3303 / LOW 459 / INVALID 1772
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 732.73（全链重定价，覆盖 94%）
最近结构参考: Flip 733（现价低于该位 0.1%）
量化视角： 负 Gamma（5665万，历史分位 55%，中性区）｜负 Gamma 缓解（+2.83亿）｜现价位于 Flip 下方 0.12%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 727（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 733（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 690.0P — Vol 20,784 | 最新价 $4.93 | OI 43863→57240 (ΔOI +13377张) | ΔOI/Volume 64.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13377张（+30.5% vs前日OI），连续性待观察（方向未知）
11-30 671.0P — Vol 10,514 | 最新价 $0.05 | OI 1212→10823 (ΔOI +9611张) | ΔOI/Volume 91.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9611张（+793.0% vs前日OI），连续性待观察（方向未知）
12-01 745.0C — Vol 11,572 | 最新价 $0.47 | OI 1921→9749 (ΔOI +7828张) | ΔOI/Volume 67.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7828张（+407.5% vs前日OI），连续性待观察（方向未知）
12-04 700.0P — Vol 16,692 | 最新价 $1.98 | OI 21685→27966 (ΔOI +6281张) | ΔOI/Volume 37.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6281张（+29.0% vs前日OI），连续性待观察（方向未知）
12-01 705.0P — Vol 7,125 | 最新价 $0.91 | OI 1173→6926 (ΔOI +5753张) | ΔOI/Volume 80.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5753张（+490.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 42,850 张（Put 35,022 / Call 7,828），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $8M，买/卖方向不可观测）｜彩票/名义 1 档（价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 477.1k / P 782.5k，今日成交量: C 613.6k / P 508.9k，平值价格ATM: C $1.73 / P $2.89 ｜ ATM IV 28.4%，预期波动 ±0.6%，Max Pain 727
Top ΔOI: P 671 +9,611 ｜ P 720 +5,119 ｜ C 750 +5,030

📆 Forward Expiration Structure

12-01  C +24.3k / P +14.5k ｜ Activity HIGH ｜ 1D
12-02  C +23.6k / P +6.1k ｜ Activity HIGH ｜ 2D
12-03  C +3.4k / P +4.4k ｜ Activity HIGH ｜ 3D
12-04  C +4.2k / P +43.0k ｜ Activity MEDIUM △ ｜ 4D

📆 12-01 Forward Structure
存量OI: C 109.3k / P 74.7k，今日变化ΔOI: C +24.3k / P +14.5k，平值价格ATM: C $3.50 / P $4.53 ｜ ATM IV 23.4%，净 delta 敞口 267k shares
Top ΔOI: C 745 +7,828 ｜ P 705 +5,753 ｜ C 734 +3,749
仓位参考: Max Pain 719 ｜ Call Wall 745（+1.8%）（OI 9.7k） ｜ Put Wall 720（-1.6%，弱）（OI 2.8k）
量化解读： 存量 Call 重｜ATM IV 23.4%｜历史 Rank 94%（近端代理）｜IV/RV 0.87×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 267,412 股

📆 12-02 Forward Structure
存量OI: C 91.0k / P 96.1k，今日变化ΔOI: C +23.6k / P +6.1k，平值价格ATM: C $4.80 / P $5.80 ｜ ATM IV 22.8%，净 delta 敞口 454k shares
Top ΔOI: C 749 +2,197 ｜ C 734 +2,006 ｜ C 740 +1,595
仓位参考: Max Pain 713 ｜ Call Wall 715（-2.3%）（OI 9.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 22.8%｜历史 Rank 94%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 454,400 股

📆 12-03 Forward Structure
存量OI: C 30.8k / P 57.3k，今日变化ΔOI: C +3.4k / P +4.4k，平值价格ATM: C $5.70 / P $6.71 ｜ ATM IV 22.5%，净 delta 敞口 14k shares
Top ΔOI: P 724 +577 ｜ C 763 +451
仓位参考: Max Pain 718 ｜ Call Wall 725（-0.9%，弱）（OI 1.4k）
量化解读： 存量 Put 重｜ATM IV 22.5%｜历史 Rank 94%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 正 13,927 股

12-04（MEDIUM △）Top ΔOI: 740C -8,223 ｜ 700P +6,281
12-04（MEDIUM △）仓位参考: Max Pain 720 ｜ Call Wall 740（+1.1%，弱）（OI 17.8k） ｜ Put Wall 720（-1.6%，弱）（OI 12.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/SPY_morning.json