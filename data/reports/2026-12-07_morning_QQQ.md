# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $723.28 ｜ QQQ $646.58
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
🟡 **近现价集中开仓**: 12-08 645P ΔOI +10,131（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 654.41 → 今开 646.80（-1.2%） | 较昨收变动（含盘初走势） ｜ 今日高 648.66 ｜ 低 642.15

Options: P/C成交量 1.25 | OI比 1.66 | ATM IV 39.4% | Skew 3.2pp | Term 0.70 | ExpMove ±1.7%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价中性（Skew 3.2pp）｜当日成交偏 Put（P/C量 1.25）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.25×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.66×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 13% ｜ P/C OI(近端) 52%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 13%）｜近端持仓结构中性（P/C OI 分位 52%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-08（1D）±1.7% ｜ 12-09（2D）±2.4% ｜ 12-10（3D）±2.9% ｜ 12-11（4D）±3.2%
   ⇒ IV–VIX Spread: +16.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -695,848,885 | GEX Change vs 上次快照 -290,247,060 | Flip: Primary Flip: 664.50（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 3653 / LOW 403 / INVALID 2938
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 664.50（全链重定价，覆盖 99%）
最近结构参考: Flip 664（现价低于该位 2.8%）
量化视角： 负 Gamma（6.96亿，历史分位偏负区，比 87% 的交易日更负）｜负 Gamma 加深（2.90亿）｜现价位于 Flip 下方 2.76%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 660（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 664（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 700.0C — Vol 11,979 | 最新价 $0.95 | OI 100472→113163 (ΔOI +12691张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增12691张（+12.6% vs前日OI），值得跟踪（方向未知）
12-18 540.0P — Vol 17,073 | 最新价 $0.75 | OI 48879→59730 (ΔOI +10851张) | ΔOI/Volume 63.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10851张（+22.2% vs前日OI），连续性待观察（方向未知）
12-08 645.0P — Vol 11,858 | 最新价 $3.94 | OI 265→10396 (ΔOI +10131张) | ΔOI/Volume 85.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10131张（+3823.0% vs前日OI），连续性待观察（方向未知）
12-31 680.0C — Vol 16,771 | 最新价 $7.17 | OI 14454→24466 (ΔOI +10012张) | ΔOI/Volume 59.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10012张（+69.3% vs前日OI），连续性待观察（方向未知）
12-18 635.0P — Vol 18,357 | 最新价 $8.24 | OI 63067→72285 (ΔOI +9218张) | ΔOI/Volume 50.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9218张（+14.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 52,903 张（Put 30,200 / Call 22,703），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $12M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 128.6k / P 212.8k，今日成交量: C 372.9k / P 465.4k，平值价格ATM: C $3.10 / P $2.43 ｜ ATM IV 39.4%，预期波动 ±0.9%，Max Pain 660
Top ΔOI: P 505 +4,634 ｜ C 665 +4,463 ｜ P 642 +4,407

📆 Forward Expiration Structure

12-08  C +15.3k / P +28.3k ｜ Activity HIGH ｜ 1D
12-09  C +10.5k / P +14.4k ｜ Activity HIGH ｜ 2D
12-10  C +16.7k / P +15.3k ｜ Activity HIGH ｜ 3D
12-11  C +28.9k / P +42.4k ｜ Activity HIGH ｜ 4D

📆 12-08 Forward Structure
存量OI: C 41.5k / P 98.0k，今日变化ΔOI: C +15.3k / P +28.3k，平值价格ATM: C $5.86 / P $5.13 ｜ ATM IV 36.1%，净 delta 敞口 -670k shares
Top ΔOI: P 645 +10,131 ｜ C 655 +1,543
仓位参考: Max Pain 660 ｜ Call Wall 655（+1.4%，弱）（OI 1.8k） ｜ Put Wall 645（-0.2%，弱）（OI 10.4k）
量化解读： 存量 Put 重｜ATM IV 36.1%｜历史 Rank 94%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 负 669,608 股

📆 12-09 Forward Structure
存量OI: C 38.8k / P 62.8k，今日变化ΔOI: C +10.5k / P +14.4k，平值价格ATM: C $8.11 / P $7.41 ｜ ATM IV 37.5%，净 delta 敞口 -391k shares
Top ΔOI: P 659 +2,787 ｜ C 680 +2,074 ｜ C 690 +1,408
仓位参考: Max Pain 665 ｜ Call Wall 665（+2.9%，弱）（OI 4.0k） ｜ Put Wall 659（+2.0%，弱）（OI 2.9k）
量化解读： 存量 Put 重｜ATM IV 37.5%｜历史 Rank 94%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 391,059 股

📆 12-10 Forward Structure
存量OI: C 32.1k / P 48.8k，今日变化ΔOI: C +16.7k / P +15.3k，平值价格ATM: C $9.74 / P $8.92 ｜ ATM IV 37.7%，净 delta 敞口 109k shares
Top ΔOI: C 670 +4,648 ｜ P 565 +2,931 ｜ C 680 +2,522
仓位参考: Max Pain 665 ｜ Put Wall 640（-1.0%，弱）（OI 2.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 37.7%｜历史 Rank 94%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 108,696 股

📆 12-11 Forward Structure
存量OI: C 160.3k / P 238.2k，今日变化ΔOI: C +28.9k / P +42.4k，平值价格ATM: C $10.75 / P $10.27 ｜ ATM IV 36.9%，净 delta 敞口 -34k shares
Top ΔOI: P 555 +7,555 ｜ C 670 +7,056 ｜ C 680 +4,999
仓位参考: Max Pain 663 ｜ Call Wall 660（+2.1%，弱）（OI 5.8k） ｜ Put Wall 650（+0.6%，弱）（OI 14.9k）
量化解读： 存量 Put 重｜ATM IV 36.9%｜历史 Rank 94%（近端代理）｜IV/RV 0.93×（近似）｜净 delta 敞口 负 33,803 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/QQQ_morning.json