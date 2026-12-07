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
🟡 **近现价集中开仓**: 12-08 268P ΔOI +3,342（距现价 -1.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 274.90 → 收盘 271.44（-1.3%） ｜ 今日高 275.58 ｜ 低 270.89 ｜ 昨收 275.80 → 收盘 271.44（-1.6%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-10，窗口结束前不做对错判定）

Options: P/C成交量 1.52 | OI比 1.20 | ATM IV 21.1% | Skew -3.0pp | Term 1.00 | ExpMove ±0.9%（近端） | Rank 33%
量化视角： IV 中性（Rank 33%）｜期限结构正常（Term 1.00）｜Put 保护异常便宜（Skew -3.0pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 1.52）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.52×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.20×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-08（1D）±0.9% ｜ 12-09（2D）±1.6% ｜ 12-10（3D）±2.1% ｜ 12-11（4D）±2.4%
   ⇒ IV–VIX Spread: -2.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -926,019,606 | GEX Change vs 上次快照 -169,721,366 | Flip: Primary Flip: 283.31（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1342 / LOW 207 / INVALID 1383
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 283.31（全链重定价，覆盖 97%）
Put Wall 250（弱结构｜现价高于该位 8.6%）
最近结构参考: Flip 283（现价低于该位 4.2%）
量化视角： 负 Gamma（9.26亿，无历史分位）｜负 Gamma 加深（1.70亿）｜现价位于 Flip 下方 4.19%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构）；上方 276（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 283（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 270.0P — Vol 6,287 | 最新价 $4.37 | OI 114218→125311 (ΔOI +11093张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增11093张（+9.7% vs前日OI），值得跟踪（方向未知）
12-18 257.0P — Vol 9,504 | 最新价 $1.18 | OI 41592→49263 (ΔOI +7671张) | ΔOI/Volume 80.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7671张（+18.4% vs前日OI），连续性待观察（方向未知）
12-11 275.0P — Vol 3,310 | 最新价 $5.18 | OI 4491→11229 (ΔOI +6738张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6738张（+150.0% vs前日OI），连续性待观察（方向未知）
12-18 265.0P — Vol 7,204 | 最新价 $2.69 | OI 68410→75006 (ΔOI +6596张) | ΔOI/Volume 91.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6596张（+9.6% vs前日OI），连续性待观察（方向未知）
12-11 264.0P — Vol 4,345 | 最新价 $0.92 | OI 3621→10119 (ΔOI +6498张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6498张（+179.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 38,596 张（Put 38,596 / Call 0），跨 2 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $11M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-08  C +2.0k / P +11.3k ｜ Activity HIGH ｜ 1D
12-09  C +4.8k / P +7.4k ｜ Activity HIGH ｜ 2D
12-10  C +11.3k / P +7.1k ｜ Activity HIGH ｜ 3D
12-11  C +9.4k / P +23.2k ｜ Activity HIGH ｜ 4D

📆 12-08 Forward Structure
存量OI: C 17.9k / P 23.2k，今日变化ΔOI: C +2.0k / P +11.3k，平值价格ATM: C $1.38 / P $1.15 ｜ ATM IV 22.1%，净 delta 敞口 -447k shares
Top ΔOI: P 268 +3,342 ｜ P 267 +2,377 ｜ P 271 +1,841
仓位参考: Max Pain 275 ｜ Call Wall 285（+5.0%，弱）（OI 2.1k） ｜ Put Wall 268（-1.3%）（OI 4.0k）
量化解读： 存量 Put 重｜ATM IV 22.1%｜历史 Rank 33%（近端代理）｜IV/RV 1.02×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 446,668 股

📆 12-09 Forward Structure
存量OI: C 15.1k / P 14.8k，今日变化ΔOI: C +4.8k / P +7.4k，平值价格ATM: C $2.34 / P $2.07 ｜ ATM IV 27.5%，净 delta 敞口 -318k shares
Top ΔOI: C 279 +1,483 ｜ P 266 +1,328 ｜ P 270 +800
仓位参考: Max Pain 276 ｜ Call Wall 286（+5.4%）（OI 2.5k） ｜ Put Wall 270（-0.5%，弱）（OI 2.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 27.5%｜历史 Rank 33%（近端代理）｜IV/RV 1.26×（近似）｜净 delta 敞口 负 317,824 股

📆 12-10 Forward Structure
存量OI: C 22.1k / P 54.6k，今日变化ΔOI: C +11.3k / P +7.1k，平值价格ATM: C $3.03 / P $2.59 ｜ ATM IV 28.8%，净 delta 敞口 -135k shares
Top ΔOI: C 287 +4,744 ｜ C 278 +1,767 ｜ C 276 +1,540
仓位参考: Max Pain 276 ｜ Call Wall 287（+5.7%）（OI 10.4k） ｜ Put Wall 268（-1.3%，弱）（OI 16.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 28.8%｜历史 Rank 33%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 135,351 股

📆 12-11 Forward Structure
存量OI: C 75.2k / P 146.7k，今日变化ΔOI: C +9.4k / P +23.2k，平值价格ATM: C $3.39 / P $3.01 ｜ ATM IV 28.2%，净 delta 敞口 -868k shares
Top ΔOI: P 275 +6,738 ｜ P 264 +6,498 ｜ C 278 +4,108
仓位参考: Max Pain 275 ｜ Call Wall 278（+2.4%，弱）（OI 5.5k） ｜ Put Wall 275（+1.3%，弱）（OI 11.2k）
量化解读： 存量 Put 重｜ATM IV 28.2%｜历史 Rank 33%（近端代理）｜IV/RV 1.30×（近似）｜净 delta 敞口 负 867,887 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/IWM_evening.json