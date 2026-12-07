# 期权晚报 2026-12-07（快照 16:40 ET）

📊 市场环境

SPY $721.14 ｜ QQQ $644.16
VIX 23.26 ↑7.3%（5D +5.9%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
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
🟡 **近现价集中开仓**: 12-08 710P ΔOI +7,336（距现价 -1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 724.86 → 收盘 721.14（-0.5%） ｜ 今日高 725.64 ｜ 低 718.92 ｜ 昨收 728.08 → 收盘 721.14（-1.0%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-10，窗口结束前不做对错判定）

Options: P/C成交量 1.34 | OI比 1.09 | ATM IV 17.3% | Skew 0.8pp | Term 1.08 | ExpMove ±0.9%（近端） | Rank 73%
量化视角： IV 中性（Rank 73%）｜期限结构正常（Term 1.08）｜保护溢价薄（Skew 0.8pp）｜当日成交偏 Put（P/C量 1.34）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.34×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.09×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 30% ｜ P/C OI(近端) 4%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 30%）｜近端持仓极端 Call 重（P/C OI 分位 4%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-08（1D）±0.9% ｜ 12-09（2D）±1.4% ｜ 12-10（3D）±1.8% ｜ 12-11（4D）±2.1%
   ⇒ IV–VIX Spread: -5.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,178,039,972 | GEX Change vs 上次快照 -139,033,791 | Flip: Primary Flip: 736.47（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 3121 / LOW 598 / INVALID 2647
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 736.47（全链重定价，覆盖 95%）
Put Wall 700（弱结构｜现价高于该位 3.0%）
最近结构参考: Flip 736（现价低于该位 2.1%）
量化视角： 负 Gamma（11.78亿，历史分位 30%，中性区）｜负 Gamma 加深（1.39亿）｜现价位于 Flip 下方 2.08%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 700（Put Wall，弱结构）；上方 732（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 736（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 750.0C — Vol 8,355 | 最新价 $0.86 | OI 44652→57118 (ΔOI +12466张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12466张（+27.9% vs前日OI），连续性待观察（方向未知）
12-18 695.0P — Vol 21,232 | 最新价 $4.08 | OI 33804→44183 (ΔOI +10379张) | ΔOI/Volume 48.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10379张（+30.7% vs前日OI），连续性待观察（方向未知）
12-18 702.0P — Vol 1,034 | 最新价 $5.42 | OI 17287→24708 (ΔOI +7421张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7421张（+42.9% vs前日OI），连续性待观察（方向未知）
12-08 710.0P — Vol 35,104 | 最新价 $0.48 | OI 5832→13168 (ΔOI +7336张) | ΔOI/Volume 20.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7336张（+125.8% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 37,602 张（Put 25,136 / Call 12,466），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $8M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-08  C +33.4k / P +30.3k ｜ Activity HIGH ｜ 1D
12-09  C +28.6k / P +9.7k ｜ Activity HIGH ｜ 2D
12-10  C +20.4k / P +24.3k ｜ Activity HIGH ｜ 3D
12-11  C +28.7k / P +47.5k ｜ Activity HIGH ｜ 4D

📆 12-08 Forward Structure
存量OI: C 82.5k / P 111.6k，今日变化ΔOI: C +33.4k / P +30.3k，平值价格ATM: C $3.12 / P $3.11 ｜ ATM IV 20.6%，净 delta 敞口 -374k shares
Top ΔOI: P 710 +7,336 ｜ C 737 +4,310 ｜ C 742 +3,748
仓位参考: Max Pain 730 ｜ Call Wall 742（+2.9%，弱）（OI 5.4k） ｜ Put Wall 710（-1.5%，弱）（OI 13.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 20.6%｜历史 Rank 73%（近端代理）｜IV/RV 0.81×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 373,931 股

📆 12-09 Forward Structure
存量OI: C 121.8k / P 163.0k，今日变化ΔOI: C +28.6k / P +9.7k，平值价格ATM: C $5.13 / P $5.06 ｜ ATM IV 23.8%，净 delta 敞口 -99k shares
Top ΔOI: C 744 +4,243 ｜ C 739 +3,779 ｜ C 743 +3,683
仓位参考: Max Pain 735 ｜ Call Wall 739（+2.5%，弱）（OI 4.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 23.8%｜历史 Rank 73%（近端代理）｜IV/RV 0.93×（近似）｜净 delta 敞口 负 99,125 股

📆 12-10 Forward Structure
存量OI: C 106.1k / P 165.2k，今日变化ΔOI: C +20.4k / P +24.3k，平值价格ATM: C $6.60 / P $6.36 ｜ ATM IV 24.9%，净 delta 敞口 -52k shares
Top ΔOI: P 708 +4,435 ｜ C 740 +4,249 ｜ P 691 +4,037
仓位参考: Max Pain 733 ｜ Call Wall 740（+2.6%，弱）（OI 6.7k） ｜ Put Wall 730（+1.2%，弱）（OI 40.4k）
量化解读： 存量 Put 重｜ATM IV 24.9%｜历史 Rank 73%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 51,762 股

📆 12-11 Forward Structure
存量OI: C 283.0k / P 468.3k，今日变化ΔOI: C +28.7k / P +47.5k，平值价格ATM: C $7.65 / P $7.19 ｜ ATM IV 24.5%，净 delta 敞口 -363k shares
Top ΔOI: P 725 +5,955 ｜ P 713 +4,931 ｜ P 723 +3,872
仓位参考: Max Pain 737 ｜ Call Wall 740（+2.6%，弱）（OI 8.7k） ｜ Put Wall 725（+0.5%，弱）（OI 27.4k）
量化解读： 存量 Put 重｜ATM IV 24.5%｜历史 Rank 73%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 负 362,600 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/SPY_evening.json