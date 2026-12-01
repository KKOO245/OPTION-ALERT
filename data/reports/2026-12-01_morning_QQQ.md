# 期权晨报 2026-12-01（快照 10:20 ET）

📊 市场环境

SPY $734.87 ｜ QQQ $661.95
VIX 20.39 ↓7.2%（5D -22.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.9（fear）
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
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-02 640P ΔOI -11,390（距现价 -3.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 658.15 → 今开 661.37（+0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 666.66 ｜ 低 659.50

Options: P/C成交量 0.88 | OI比 1.52 | ATM IV 34.1% | Skew 4.4pp | Term 0.72 | ExpMove ±1.4%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价中性（Skew 4.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.88×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.52×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 59% ｜ P/C OI(近端) 40%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 59%）｜近端持仓结构中性（P/C OI 分位 40%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-02（1D）±1.4% ｜ 12-03（2D）±1.9% ｜ 12-04（3D）±2.2% ｜ 12-07（6D）±2.6%
   ⇒ IV–VIX Spread: +13.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 77,402,869 | GEX Change vs 上次快照 40,906,259 | Flip: Primary Flip: 660.66（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 3294 / LOW 348 / INVALID 1996
结构观察区: Primary Flip 660.66（全链重定价，覆盖 99%）
最近结构参考: Flip 661（现价高于该位 0.3%）
量化视角： 正 Gamma（7740万，历史分位 59%，中性区）｜正 Gamma 增强（+4091万）｜现价位于 Flip 上方 0.31%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 655（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 661（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 555.0P — Vol 29,377 | 最新价 $0.08 | OI 2129→29107 (ΔOI +26978张) | ΔOI/Volume 91.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增26978张（+1267.2% vs前日OI），连续性待观察（方向未知）
12-11 620.0P — Vol 25,271 | 最新价 $3.74 | OI 4411→24491 (ΔOI +20080张) | ΔOI/Volume 79.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20080张（+455.2% vs前日OI），连续性待观察（方向未知）
12-18 590.0P — Vol 19,344 | 最新价 $2.70 | OI 63865→77679 (ΔOI +13814张) | ΔOI/Volume 71.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13814张（+21.6% vs前日OI），连续性待观察（方向未知）
12-03 629.0P — Vol 12,760 | 最新价 $1.11 | OI 42→12574 (ΔOI +12532张) | ΔOI/Volume 98.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12532张（+29838.1% vs前日OI），连续性待观察（方向未知）
12-03 625.0P — Vol 20,517 | 最新价 $0.85 | OI 552→11874 (ΔOI +11322张) | ΔOI/Volume 55.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11322张（+2051.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 84,726 张（Put 84,726 / Call 0），跨 4 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 120.2k / P 182.1k，今日成交量: C 536.4k / P 471.8k，平值价格ATM: C $2.65 / P $2.20 ｜ ATM IV 34.1%，预期波动 ±0.7%，Max Pain 655
Top ΔOI: C 665 +7,838 ｜ C 670 +5,906 ｜ P 651 +5,686

📆 Forward Expiration Structure

12-02  C +11.1k / P +36.2k ｜ Activity HIGH ｜ 1D
12-03  C +8.3k / P +49.5k ｜ Activity HIGH ｜ 2D
12-04  C +9.1k / P +62.7k ｜ Activity HIGH ｜ 3D
12-07  C +7.2k / P +14.0k ｜ Activity HIGH ｜ 6D

📆 12-02 Forward Structure
存量OI: C 46.5k / P 110.3k，今日变化ΔOI: C +11.1k / P +36.2k，平值价格ATM: C $4.80 / P $4.26 ｜ ATM IV 28.9%，净 delta 敞口 -20k shares
Top ΔOI: P 640 -11,390
仓位参考: Max Pain 650 ｜ Call Wall 650（-1.9%）（OI 4.3k） ｜ Put Wall 650（-1.9%，弱）（OI 5.0k）
量化解读： 存量 Put 重｜ATM IV 28.9%｜历史 Rank 90%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 19,911 股

📆 12-03 Forward Structure
存量OI: C 35.8k / P 121.2k，今日变化ΔOI: C +8.3k / P +49.5k，平值价格ATM: C $6.45 / P $6.17 ｜ ATM IV 29.5%，净 delta 敞口 -173k shares
Top ΔOI: P 629 +12,532 ｜ P 625 +11,322 ｜ P 648 +8,814
仓位参考: Max Pain 650 ｜ Call Wall 665（+0.3%，弱）（OI 4.5k） ｜ Put Wall 648（-2.2%，弱）（OI 9.0k）
量化解读： 存量 Put 重｜ATM IV 29.5%｜历史 Rank 90%（近端代理）｜IV/RV 0.72×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 173,120 股

📆 12-04 Forward Structure
存量OI: C 196.8k / P 421.1k，今日变化ΔOI: C +9.1k / P +62.7k，平值价格ATM: C $7.72 / P $7.12 ｜ ATM IV 29.9%，净 delta 敞口 -781k shares
Top ΔOI: P 555 +26,978 ｜ P 640 +8,601 ｜ P 621 +4,259
仓位参考: Max Pain 650 ｜ Call Wall 670（+1.1%，弱）（OI 11.8k） ｜ Put Wall 650（-1.9%，弱）（OI 10.4k）
量化解读： 存量 Put 重｜ATM IV 29.9%｜历史 Rank 90%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 780,884 股

📆 12-07 Forward Structure
存量OI: C 23.8k / P 35.6k，今日变化ΔOI: C +7.2k / P +14.0k，平值价格ATM: C $8.78 / P $8.50 ｜ ATM IV 24.9%，净 delta 敞口 -50k shares
Top ΔOI: P 632 +3,235 ｜ C 690 +1,380 ｜ P 642 +1,060
仓位参考: Max Pain 647 ｜ Call Wall 680（+2.6%，弱）（OI 1.2k） ｜ Put Wall 650（-1.9%，弱）（OI 1.1k）
量化解读： 存量 Put 重｜ATM IV 24.9%｜历史 Rank 90%（近端代理）｜IV/RV 0.61×（近似）｜净 delta 敞口 负 50,500 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/QQQ_morning.json