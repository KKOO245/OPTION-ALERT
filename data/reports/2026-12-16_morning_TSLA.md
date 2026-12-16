# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.02 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **近现价集中开仓**: 12-21 355P ΔOI +345（距现价 -4.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 366.18 → 今开 375.69（+2.6%） | 较昨收变动（含盘初走势） ｜ 今日高 379.02 ｜ 低 365.65

Options: P/C成交量 0.56 | OI比 0.60 | ATM IV 84.6% | Skew 6.2pp | Term 0.55 | ExpMove ±0.0%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.55，近月 IV 高于远月）｜保护溢价显著（Skew 6.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.56×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±0.0% ｜ 12-21（5D）±4.9% ｜ 12-23（7D）±6.1% ｜ 12-24（8D）±0.0%
   ⇒ IV–VIX Spread: +60.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 86,737,524 | GEX Change vs 上次快照 33,620,399 | Flip: Primary Flip: 356.14（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 888 / LOW 747 / INVALID 1489
结构观察区: Primary Flip 356.14（全链重定价，覆盖 98%）
最近结构参考: Flip 356（现价高于该位 4.2%）
量化视角： 正 Gamma（8674万，无历史分位）｜正 Gamma 增强（+3362万）｜现价位于 Flip 上方 4.24%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 368（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 356（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-16 375.0C — Vol 51,376 | 最新价 $1.26 | OI 2065→9164 (ΔOI +7099张) | ΔOI/Volume 13.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7099张（+343.8% vs前日OI），连续性待观察（方向未知）
12-16 400.0C — Vol 28,496 | 最新价 $0.03 | OI 3711→8438 (ΔOI +4727张) | ΔOI/Volume 16.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4727张（+127.4% vs前日OI），连续性待观察（方向未知）
12-16 377.5C — Vol 28,579 | 最新价 $0.82 | OI 862→5419 (ΔOI +4557张) | ΔOI/Volume 15.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4557张（+528.6% vs前日OI），连续性待观察（方向未知）
01-15 425.0C — Vol 5,277 | 最新价 $3.31 | OI 4463→8971 (ΔOI +4508张) | ΔOI/Volume 85.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4508张（+101.0% vs前日OI），连续性待观察（方向未知）
12-16 380.0C — Vol 65,508 | 最新价 $0.53 | OI 5841→10280 (ΔOI +4439张) | ΔOI/Volume 6.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4439张（+76.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 25,330 张（Put 0 / Call 25,330），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 83.9k / P 50.6k，今日成交量: C 400.9k / P 223.5k，平值价格ATM: C $4.08 / P $3.35 ｜ ATM IV 84.6%，预期波动 ±2.0%，Max Pain 368
Top ΔOI: C 375 +7,099 ｜ C 400 +4,727 ｜ C 377 +4,557

📆 Forward Expiration Structure

12-18  C +5.2k / P +12.3k ｜ Activity MEDIUM △ ｜ 2D
12-21  C +3.5k / P +2.3k ｜ Activity HIGH ｜ 5D
12-23  C +1.4k / P +2.3k ｜ Activity HIGH ｜ 7D
12-24  C +4.2k / P +6.2k ｜ Activity HIGH ｜ 8D

📆 12-18 Forward Structure
存量OI: C 589.8k / P 542.2k，今日变化ΔOI: C +5.2k / P +12.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 -145k shares
Top ΔOI: P 337 +2,650 ｜ P 330 +1,761 ｜ C 400 +1,413
仓位参考: Max Pain 352 ｜ Call Wall 400（+7.7%，弱）（OI 23.8k） ｜ Put Wall 350（-5.7%，弱）（OI 16.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜净 delta 敞口 负 145,200 股

📆 12-21 Forward Structure
存量OI: C 11.6k / P 7.8k，今日变化ΔOI: C +3.5k / P +2.3k，平值价格ATM: C $7.30 / P $10.80 ｜ ATM IV 44.0%，净 delta 敞口 61k shares
Top ΔOI: C 400 +1,050 ｜ P 355 +345
仓位参考: Max Pain 362 ｜ Call Wall 400（+7.7%）（OI 2.1k） ｜ Put Wall 360（-3.0%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 44.0%｜历史 Rank 91%（近端代理）｜IV/RV 0.85×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 60,948 股

📆 12-23 Forward Structure
存量OI: C 5.8k / P 5.6k，今日变化ΔOI: C +1.4k / P +2.3k，平值价格ATM: C $10.00 / P $12.78 ｜ ATM IV 50.7%，净 delta 敞口 15k shares
仓位参考: Max Pain 365 ｜ Call Wall 400（+7.7%）（OI 1.5k） ｜ Put Wall 365（-1.7%，弱）（OI 0.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 50.7%｜历史 Rank 91%（近端代理）｜IV/RV 0.98×（近似）｜净 delta 敞口 正 15,456 股

📆 12-24 Forward Structure
存量OI: C 69.2k / P 66.6k，今日变化ΔOI: C +4.2k / P +6.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 101k shares
Top ΔOI: C 400 +1,103
仓位参考: Max Pain 370 ｜ Call Wall 380（+2.4%）（OI 11.8k） ｜ Put Wall 370（-0.3%，弱）（OI 3.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜净 delta 敞口 正 101,088 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/TSLA_morning.json