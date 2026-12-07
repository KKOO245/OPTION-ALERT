# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $723.28 ｜ QQQ $646.45
VIX 22.86 ↑5.5%（5D +4.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-07

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-08 710P ΔOI +7,336（距现价 -1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 728.08 → 今开 724.86（-0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 725.64 ｜ 低 722.08

Options: P/C成交量 1.58 | OI比 1.09 | ATM IV 25.9% | Skew 2.1pp | Term 0.70 | ExpMove ±1.1%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价中性（Skew 2.1pp）｜当日成交偏 Put（P/C量 1.58）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.58×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.09×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 33% ｜ P/C OI(近端) 4%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 33%）｜近端持仓极端 Call 重（P/C OI 分位 4%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-08（1D）±1.1% ｜ 12-09（2D）±1.5% ｜ 12-10（3D）±1.8% ｜ 12-11（4D）±2.0%
   ⇒ IV–VIX Spread: +3.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,039,006,181 | GEX Change vs 上次快照 -251,874,328 | Flip: Primary Flip: 734.68（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 3352 / LOW 431 / INVALID 2583
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 734.68（全链重定价，覆盖 97%）
最近结构参考: Flip 735（现价低于该位 1.5%）
量化视角： 负 Gamma（10.39亿，历史分位 33%，中性区）｜负 Gamma 加深（2.52亿）｜现价位于 Flip 下方 1.50%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 732（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 735（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 750.0C — Vol 20,312 | 最新价 $1.59 | OI 44652→57118 (ΔOI +12466张) | ΔOI/Volume 61.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12466张（+27.9% vs前日OI），连续性待观察（方向未知）
12-07 740.0C — Vol 54,721 | 最新价 $0.21 | OI 6683→19078 (ΔOI +12395张) | ΔOI/Volume 22.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12395张（+185.5% vs前日OI），连续性待观察（方向未知）
12-18 695.0P — Vol 20,701 | 最新价 $3.45 | OI 33804→44183 (ΔOI +10379张) | ΔOI/Volume 50.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10379张（+30.7% vs前日OI），连续性待观察（方向未知）
12-18 702.0P — Vol 41,383 | 最新价 $4.40 | OI 17287→24708 (ΔOI +7421张) | ΔOI/Volume 17.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7421张（+42.9% vs前日OI），连续性待观察（方向未知）
12-08 710.0P — Vol 9,758 | 最新价 $0.80 | OI 5832→13168 (ΔOI +7336张) | ΔOI/Volume 75.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7336张（+125.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 49,997 张（Put 25,136 / Call 24,861），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $7M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 208.1k / P 227.1k，今日成交量: C 429.0k / P 675.9k，平值价格ATM: C $1.65 / P $2.45 ｜ ATM IV 25.9%，预期波动 ±0.6%，Max Pain 732
Top ΔOI: C 740 +12,395 ｜ P 720 +5,841 ｜ P 713 +5,818

📆 Forward Expiration Structure

12-08  C +33.4k / P +30.3k ｜ Activity HIGH ｜ 1D
12-09  C +28.6k / P +9.7k ｜ Activity HIGH ｜ 2D
12-10  C +20.4k / P +24.3k ｜ Activity HIGH ｜ 3D
12-11  C +28.7k / P +47.5k ｜ Activity MEDIUM △ ｜ 4D

📆 12-08 Forward Structure
存量OI: C 82.5k / P 111.6k，今日变化ΔOI: C +33.4k / P +30.3k，平值价格ATM: C $3.51 / P $4.09 ｜ ATM IV 22.3%，净 delta 敞口 -150k shares
Top ΔOI: P 710 +7,336 ｜ C 737 +4,310 ｜ C 742 +3,748
仓位参考: Max Pain 730 ｜ Call Wall 742（+2.5%，弱）（OI 5.4k） ｜ Put Wall 710（-1.9%，弱）（OI 13.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 22.3%｜历史 Rank 92%（近端代理）｜IV/RV 0.87×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 150,391 股

📆 12-09 Forward Structure
存量OI: C 121.8k / P 163.0k，今日变化ΔOI: C +28.6k / P +9.7k，平值价格ATM: C $5.20 / P $5.66 ｜ ATM IV 23.8%，净 delta 敞口 24k shares
Top ΔOI: C 744 +4,243 ｜ C 739 +3,779 ｜ C 743 +3,683
仓位参考: Max Pain 735 ｜ Call Wall 743（+2.7%，弱）（OI 4.9k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 23.8%｜历史 Rank 92%（近端代理）｜IV/RV 0.93×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 23,704 股

📆 12-10 Forward Structure
存量OI: C 106.1k / P 165.2k，今日变化ΔOI: C +20.4k / P +24.3k，平值价格ATM: C $6.36 / P $6.82 ｜ ATM IV 24.1%，净 delta 敞口 98k shares
Top ΔOI: P 708 +4,435 ｜ C 740 +4,249 ｜ P 691 +4,037
仓位参考: Max Pain 733 ｜ Call Wall 745（+2.9%，弱）（OI 8.0k） ｜ Put Wall 730（+0.9%，弱）（OI 40.4k）
量化解读： 存量 Put 重｜ATM IV 24.1%｜历史 Rank 92%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 98,334 股

12-11（MEDIUM △）Top ΔOI: 725P +5,955 ｜ 713P +4,931
12-11（MEDIUM △）仓位参考: Max Pain 737 ｜ Call Wall 745（+2.9%，弱）（OI 12.5k） ｜ Put Wall 725（+0.2%，弱）（OI 27.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/SPY_morning.json