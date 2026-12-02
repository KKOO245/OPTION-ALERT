# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $739.01 ｜ QQQ $663.75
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
🟡 **近现价集中开仓**: 12-03 748C ΔOI +3,378（距现价 +1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 739.05 → 今开 737.95（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 741.32 ｜ 低 736.75

Options: P/C成交量 0.90 | OI比 1.02 | ATM IV 20.8% | Skew 3.0pp | Term 1.06 | ExpMove ±0.8%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构正常（Term 1.06）｜保护溢价中性（Skew 3.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.90×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.02×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 65% ｜ P/C OI(近端) 2%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 65%）｜近端持仓极端 Call 重（P/C OI 分位 2%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-03（1D）±0.8% ｜ 12-04（2D）±0.0% ｜ 12-07（5D）±1.3% ｜ 12-08（6D）±1.5%
   ⇒ IV–VIX Spread: +1.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 463,191,859 | GEX Change vs 上次快照 130,395,525 | Flip: Primary Flip: 735.86（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 3005 / LOW 453 / INVALID 1306
结构观察区: Primary Flip 735.86（全链重定价，覆盖 98%）
最近结构参考: Flip 736（现价高于该位 0.6%）
量化视角： 正 Gamma（4.63亿，历史分位 65%，中性区）｜正 Gamma 增强（+1.30亿）｜现价位于 Flip 上方 0.58%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 733（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 736（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 702.0P — Vol 29,377 | 最新价 $2.42 | OI 7960→32983 (ΔOI +25023张) | ΔOI/Volume 85.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25023张（+314.4% vs前日OI），连续性待观察（方向未知）
12-04 748.0C — Vol 25,572 | 最新价 $1.15 | OI 5498→17038 (ΔOI +11540张) | ΔOI/Volume 45.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11540张（+209.9% vs前日OI），连续性待观察（方向未知）
12-04 750.0C — Vol 29,617 | 最新价 $0.77 | OI 12057→23238 (ΔOI +11181张) | ΔOI/Volume 37.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11181张（+92.7% vs前日OI），连续性待观察（方向未知）
12-04 747.0C — Vol 22,760 | 最新价 $1.38 | OI 2000→11298 (ΔOI +9298张) | ΔOI/Volume 40.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9298张（+464.9% vs前日OI），连续性待观察（方向未知）
12-02 750.0C — Vol 25,980 | 最新价 $0.05 | OI 3957→13233 (ΔOI +9276张) | ΔOI/Volume 35.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9276张（+234.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 66,318 张（Put 25,023 / Call 41,295），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 196.5k / P 200.8k，今日成交量: C 767.2k / P 691.2k，平值价格ATM: C $1.67 / P $1.67 ｜ ATM IV 20.8%，预期波动 ±0.5%，Max Pain 733
Top ΔOI: C 750 +9,276 ｜ P 736 +6,597 ｜ C 747 +6,315

📆 Forward Expiration Structure

12-03  C +26.7k / P +24.8k ｜ Activity HIGH ｜ 1D
12-04  C +57.8k / P +38.5k ｜ Activity HIGH ｜ 2D
12-07  C +23.6k / P +14.9k ｜ Activity HIGH ｜ 5D
12-08  C +15.9k / P +10.5k ｜ Activity HIGH ｜ 6D

📆 12-03 Forward Structure
存量OI: C 71.5k / P 92.4k，今日变化ΔOI: C +26.7k / P +24.8k，平值价格ATM: C $3.07 / P $3.02 ｜ ATM IV 17.6%，净 delta 敞口 81k shares
Top ΔOI: C 748 +3,378 ｜ C 752 +2,837 ｜ P 720 +2,560
仓位参考: Max Pain 732 ｜ Call Wall 752（+1.6%，弱）（OI 4.8k） ｜ Put Wall 720（-2.7%，弱）（OI 3.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 17.6%｜历史 Rank 84%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 80,920 股

📆 12-04 Forward Structure
存量OI: C 412.9k / P 432.7k，今日变化ΔOI: C +57.8k / P +38.5k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 67.4%，净 delta 敞口 290k shares
Top ΔOI: C 748 +11,540 ｜ C 750 +11,181 ｜ C 747 +9,298
仓位参考: Max Pain 727 ｜ Call Wall 750（+1.3%，弱）（OI 23.2k） ｜ Put Wall 720（-2.7%，弱）（OI 22.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 67.4%｜历史 Rank 84%（近端代理）｜IV/RV 2.63×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 289,841 股

📆 12-07 Forward Structure
存量OI: C 71.6k / P 73.4k，今日变化ΔOI: C +23.6k / P +14.9k，平值价格ATM: C $5.13 / P $4.68 ｜ ATM IV 13.7%，净 delta 敞口 12k shares
Top ΔOI: C 755 +3,906 ｜ C 747 +3,749 ｜ C 750 +3,566
仓位参考: Max Pain 733 ｜ Call Wall 745（+0.7%，弱）（OI 4.8k） ｜ Put Wall 740（-0.0%，弱）（OI 6.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 13.7%｜历史 Rank 84%（近端代理）｜IV/RV 0.54×（近似）｜净 delta 敞口 正 12,257 股

📆 12-08 Forward Structure
存量OI: C 31.9k / P 36.6k，今日变化ΔOI: C +15.9k / P +10.5k，平值价格ATM: C $5.76 / P $5.26 ｜ ATM IV 14.2%，净 delta 敞口 196k shares
Top ΔOI: C 757 +3,735 ｜ C 749 +3,697
仓位参考: Max Pain 728 ｜ Call Wall 757（+2.3%，弱）（OI 3.9k） ｜ Put Wall 720（-2.7%，弱）（OI 1.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 14.2%｜历史 Rank 84%（近端代理）｜IV/RV 0.55×（近似）｜净 delta 敞口 正 195,650 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/SPY_morning.json