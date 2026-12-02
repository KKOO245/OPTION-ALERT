# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $739.01 ｜ QQQ $663.66
VIX 18.99 ↓1.4%（5D -32.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 33.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-02

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-03 661P ΔOI +4,450（距现价 -0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-08 595P ΔOI +7,630 占该期限总 OI 15.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 670.01 → 今开 665.44（-0.7%） | 较昨收变动（含盘初走势） ｜ 今日高 669.61 ｜ 低 663.27

Options: P/C成交量 1.01 | OI比 1.77 | ATM IV 32.3% | Skew 4.0pp | Term 0.73 | ExpMove ±1.3%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价中性（Skew 4.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.01×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.77×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 59% ｜ P/C OI(近端) 61%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 59%）｜近端持仓结构中性（P/C OI 分位 61%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-03（1D）±1.3% ｜ 12-04（2D）±1.8% ｜ 12-07（5D）±2.2% ｜ 12-08（6D）±2.4%
   ⇒ IV–VIX Spread: +13.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 73,606,148 | GEX Change vs 上次快照 -180,967,037 | Flip: Primary Flip: 665.07（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 3236 / LOW 406 / INVALID 1544
结构观察区: Primary Flip 665.07（全链重定价，覆盖 99%）
最近结构参考: Flip 665（现价高于该位 0.3%）
量化视角： 正 Gamma（7361万，历史分位 59%，中性区）｜正 Gamma 减弱（1.81亿）｜现价位于 Flip 上方 0.27%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 663（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 665（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 715.0C — Vol 87,326 | 最新价 $2.85 | OI 42036→118643 (ΔOI +76607张) | ΔOI/Volume 87.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增76607张（+182.2% vs前日OI），连续性待观察（方向未知）
12-18 660.0P — Vol 36,604 | 最新价 $10.75 | OI 45709→65074 (ΔOI +19365张) | ΔOI/Volume 52.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19365张（+42.4% vs前日OI），连续性待观察（方向未知）
12-31 630.0P — Vol 17,698 | 最新价 $6.87 | OI 8082→23957 (ΔOI +15875张) | ΔOI/Volume 89.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15875张（+196.4% vs前日OI），连续性待观察（方向未知）
12-18 650.0P — Vol 24,652 | 最新价 $7.89 | OI 53846→67959 (ΔOI +14113张) | ΔOI/Volume 57.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14113张（+26.2% vs前日OI），连续性待观察（方向未知）
12-18 620.0P — Vol 26,893 | 最新价 $3.17 | OI 49587→61588 (ΔOI +12001张) | ΔOI/Volume 44.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12001张（+24.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 137,961 张（Put 61,354 / Call 76,607），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $47M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 104.0k / P 183.8k，今日成交量: C 484.6k / P 489.4k，平值价格ATM: C $2.27 / P $2.39 ｜ ATM IV 32.3%，预期波动 ±0.7%，Max Pain 663
Top ΔOI: P 660 +5,935 ｜ C 678 +5,102 ｜ P 650 +4,504

📆 Forward Expiration Structure

12-03  C +15.0k / P +29.4k ｜ Activity HIGH ｜ 1D
12-04  C +19.8k / P +54.5k ｜ Activity HIGH ｜ 2D
12-07  C +3.4k / P +14.8k ｜ Activity HIGH ｜ 5D
12-08  C +5.0k / P +18.0k ｜ Activity HIGH ｜ 6D

📆 12-03 Forward Structure
存量OI: C 50.7k / P 150.6k，今日变化ΔOI: C +15.0k / P +29.4k，平值价格ATM: C $4.30 / P $4.45 ｜ ATM IV 27.8%，净 delta 敞口 -264k shares
Top ΔOI: P 661 +4,450 ｜ P 648 -3,769
仓位参考: Max Pain 661 ｜ Call Wall 665（-0.3%，弱）（OI 4.4k） ｜ Put Wall 648（-2.8%，弱）（OI 5.3k）
量化解读： 存量 Put 重｜ATM IV 27.8%｜历史 Rank 88%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 264,443 股

📆 12-04 Forward Structure
存量OI: C 216.6k / P 475.6k，今日变化ΔOI: C +19.8k / P +54.5k，平值价格ATM: C $6.05 / P $5.95 ｜ ATM IV 28.5%，净 delta 敞口 -662k shares
Top ΔOI: P 650 +5,007 ｜ P 660 +4,426
仓位参考: Max Pain 655 ｜ Call Wall 670（+0.5%，弱）（OI 14.7k） ｜ Put Wall 650（-2.5%，弱）（OI 15.4k）
量化解读： 存量 Put 重｜ATM IV 28.5%｜历史 Rank 88%（近端代理）｜IV/RV 0.73×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 662,102 股

📆 12-07 Forward Structure
存量OI: C 27.1k / P 50.4k，今日变化ΔOI: C +3.4k / P +14.8k，平值价格ATM: C $7.20 / P $7.47 ｜ ATM IV 22.4%，净 delta 敞口 -132k shares
Top ΔOI: P 635 +2,042 ｜ P 640 +1,720
仓位参考: Max Pain 653 ｜ Call Wall 670（+0.5%，弱）（OI 1.6k） ｜ Put Wall 650（-2.5%，弱）（OI 2.1k）
量化解读： 存量 Put 重｜ATM IV 22.4%｜历史 Rank 88%（近端代理）｜IV/RV 0.57×（近似）｜净 delta 敞口 负 132,269 股

📆 12-08 Forward Structure
存量OI: C 14.9k / P 34.8k，今日变化ΔOI: C +5.0k / P +18.0k，平值价格ATM: C $8.18 / P $7.88 ｜ ATM IV 23.0%，净 delta 敞口 -69k shares
Top ΔOI: P 595 +7,630 ｜ P 664 +744
仓位参考: Max Pain 656 ｜ Call Wall 670（+0.5%，弱）（OI 1.1k）
量化解读： 存量 Put 重｜ATM IV 23.0%｜历史 Rank 88%（近端代理）｜IV/RV 0.59×（近似）｜净 delta 敞口 负 69,109 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/QQQ_morning.json