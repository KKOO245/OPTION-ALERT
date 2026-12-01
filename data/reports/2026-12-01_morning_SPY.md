# 期权晨报 2026-12-01（快照 10:20 ET）

📊 市场环境

SPY $734.87 ｜ QQQ $662.00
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
🟡 **近现价集中开仓**: 12-02 745C ΔOI +8,671（距现价 +1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 732.92 → 今开 735.52（+0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 738.60 ｜ 低 733.44

Options: P/C成交量 0.80 | OI比 0.93 | ATM IV 23.7% | Skew 3.3pp | Term 0.69 | ExpMove ±0.9%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.69，近月 IV 高于远月）｜保护溢价中性（Skew 3.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.80×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 61% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 61%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-02（1D）±0.9% ｜ 12-03（2D）±1.2% ｜ 12-04（3D）±1.5% ｜ 12-07（6D）±1.7%
   ⇒ IV–VIX Spread: +3.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 249,387,482 | GEX Change vs 上次快照 197,731,061 | Flip: Primary Flip: 733.09（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 3016 / LOW 436 / INVALID 1574
结构观察区: Primary Flip 733.09（全链重定价，覆盖 98%）
最近结构参考: Flip 733（现价高于该位 0.4%）
量化视角： 正 Gamma（2.49亿，历史分位 61%，中性区）｜正 Gamma 增强（+1.98亿）｜现价位于 Flip 上方 0.41%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 730（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 733（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 775.0C — Vol 88,880 | 最新价 $1.09 | OI 96439→159307 (ΔOI +62868张) | ΔOI/Volume 70.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增62868张（+65.2% vs前日OI），连续性待观察（方向未知）
12-18 698.0P — Vol 33,400 | 最新价 $3.91 | OI 1321→22771 (ΔOI +21450张) | ΔOI/Volume 64.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21450张（+1623.8% vs前日OI），连续性待观察（方向未知）
12-01 718.0P — Vol 21,808 | 最新价 $0.27 | OI 625→13526 (ΔOI +12901张) | ΔOI/Volume 59.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12901张（+2064.2% vs前日OI），连续性待观察（方向未知）
12-04 717.0P — Vol 11,608 | 最新价 $1.97 | OI 1240→10688 (ΔOI +9448张) | ΔOI/Volume 81.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9448张（+761.9% vs前日OI），连续性待观察（方向未知）
12-02 745.0C — Vol 14,326 | 最新价 $0.34 | OI 1989→10660 (ΔOI +8671张) | ΔOI/Volume 60.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8671张（+435.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 115,338 张（Put 43,799 / Call 71,539），跨 5 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $10M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 198.0k / P 183.6k，今日成交量: C 719.1k / P 574.3k，平值价格ATM: C $2.16 / P $1.63 ｜ ATM IV 23.7%，预期波动 ±0.5%，Max Pain 730
Top ΔOI: P 718 +12,901 ｜ C 735 +7,673 ｜ P 719 +7,205

📆 Forward Expiration Structure

12-02  C +45.2k / P +25.7k ｜ Activity HIGH ｜ 1D
12-03  C +14.0k / P +10.3k ｜ Activity HIGH ｜ 2D
12-04  C +44.8k / P +79.1k ｜ Activity HIGH ｜ 3D
12-07  C +8.3k / P +15.0k ｜ Activity HIGH ｜ 6D

📆 12-02 Forward Structure
存量OI: C 136.2k / P 121.7k，今日变化ΔOI: C +45.2k / P +25.7k，平值价格ATM: C $3.58 / P $2.98 ｜ ATM IV 19.0%，净 delta 敞口 330k shares
Top ΔOI: C 745 +8,671 ｜ C 740 +7,627 ｜ P 730 +3,406
仓位参考: Max Pain 718 ｜ Call Wall 740（+0.5%，弱）（OI 11.0k） ｜ Put Wall 730（-0.8%，弱）（OI 3.9k）
量化解读： 存量两侧均衡｜ATM IV 19.0%｜历史 Rank 90%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 329,991 股

📆 12-03 Forward Structure
存量OI: C 44.8k / P 67.6k，今日变化ΔOI: C +14.0k / P +10.3k，平值价格ATM: C $4.77 / P $4.25 ｜ ATM IV 19.1%，净 delta 敞口 90k shares
Top ΔOI: C 752 +1,571 ｜ C 795 +1,569 ｜ C 751 +1,387
仓位参考: Max Pain 724 ｜ Call Wall 740（+0.5%，弱）（OI 2.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 19.1%｜历史 Rank 90%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 90,158 股

📆 12-04 Forward Structure
存量OI: C 355.0k / P 394.2k，今日变化ΔOI: C +44.8k / P +79.1k，平值价格ATM: C $5.84 / P $4.93 ｜ ATM IV 19.4%，净 delta 敞口 169k shares
Top ΔOI: P 717 +9,448 ｜ P 725 +5,822 ｜ C 745 +5,091
仓位参考: Max Pain 725 ｜ Call Wall 740（+0.5%，弱）（OI 17.5k） ｜ Put Wall 720（-2.2%，弱）（OI 17.2k）
量化解读： 存量两侧均衡｜ATM IV 19.4%｜历史 Rank 90%（近端代理）｜IV/RV 0.72×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 168,710 股

📆 12-07 Forward Structure
存量OI: C 47.9k / P 58.5k，今日变化ΔOI: C +8.3k / P +15.0k，平值价格ATM: C $6.71 / P $5.80 ｜ ATM IV 16.2%，净 delta 敞口 -210k shares
Top ΔOI: P 735 +3,114 ｜ P 740 +2,816 ｜ C 745 +939
仓位参考: Max Pain 727 ｜ Call Wall 733（-0.4%，弱）（OI 4.0k） ｜ Put Wall 735（-0.2%，弱）（OI 3.2k）
量化解读： 存量 Put 重｜ATM IV 16.2%｜历史 Rank 90%（近端代理）｜IV/RV 0.60×（近似）｜净 delta 敞口 负 210,134 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/SPY_morning.json