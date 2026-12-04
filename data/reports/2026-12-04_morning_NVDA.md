# 期权晨报 2026-12-04（快照 10:20 ET）

📊 市场环境

SPY $727.91 ｜ QQQ $654.41
VIX 21.16 ↑14.6%（5D -11.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 39.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-04

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 -6 ｜ 前值 144　✅ 今日已公布
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 4 ｜ 前值 4.1　✅ 今日已公布
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 55.7 ｜ 前值 51　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🔴 **Vol Regime 升档**: NORMAL → ELEVATED（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-09 145P ΔOI +1,865（距现价 +4.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## NVDA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 150.57 → 今开 140.05（-7.0%） | 较昨收变动（含盘初走势） ｜ 今日高 141.18 ｜ 低 137.48

Options: P/C成交量 0.65 | OI比 0.60 | ATM IV 119.6% | Skew 7.7pp | Term 0.66 | ExpMove ±4.9%（近端） | Rank 97%
量化视角： IV 历史高位（Rank 97%，期权偏贵）｜期限结构倒挂（Term 0.66，近月 IV 高于远月）｜保护溢价显著（Skew 7.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±4.9% ｜ 12-09（5D）±7.1% ｜ 12-11（7D）±0.0% ｜ 12-14（10D）±9.6%
   ⇒ IV–VIX Spread: +98.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -59,619,422 | GEX Change vs 上次快照 -176,215,284 | Flip: Primary Flip: 141.74（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1238 / LOW 305 / INVALID 1537
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 141.74（全链重定价，覆盖 99%）
最近结构参考: Flip 142（现价低于该位 2.3%）
量化视角： 负 Gamma（5962万，无历史分位）｜由正转负（1.76亿）｜现价位于 Flip 下方 2.32%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 150（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 142（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-07 125.0P — Vol 22,374 | 最新价 $0.10 | OI 5762→27271 (ΔOI +21509张) | ΔOI/Volume 96.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21509张（+373.3% vs前日OI），连续性待观察（方向未知）
12-04 155.0C — Vol 173,312 | 最新价 $1.03 | OI 30392→48369 (ΔOI +17977张) | ΔOI/Volume 10.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17977张（+59.1% vs前日OI），连续性待观察（方向未知）
12-04 160.0C — Vol 150,957 | 最新价 $0.35 | OI 66553→82374 (ΔOI +15821张) | ΔOI/Volume 10.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15821张（+23.8% vs前日OI），连续性待观察（方向未知）
12-04 150.0C — Vol 191,793 | 最新价 $2.78 | OI 25681→37087 (ΔOI +11406张) | ΔOI/Volume 6.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11406张（+44.4% vs前日OI），连续性待观察（方向未知）
12-04 145.0P — Vol 73,538 | 最新价 $0.75 | OI 16856→28085 (ΔOI +11229张) | ΔOI/Volume 15.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11229张（+66.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 77,942 张（Put 32,738 / Call 45,204），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 870.2k / P 521.0k，今日成交量: C 448.4k / P 291.0k，平值价格ATM: C $1.89 / P $1.67 ｜ ATM IV 119.6%，预期波动 ±2.6%，Max Pain 150
Top ΔOI: C 155 +17,977 ｜ C 160 +15,821 ｜ C 150 +11,406

📆 Forward Expiration Structure

12-07  C +50.0k / P +50.1k ｜ Activity HIGH ｜ 3D
12-09  C +18.5k / P +9.6k ｜ Activity HIGH ｜ 5D
12-11  C +22.1k / P +26.8k ｜ Activity HIGH ｜ 7D
12-14  C +8.8k / P +3.0k ｜ Activity HIGH ｜ 10D

📆 12-07 Forward Structure
存量OI: C 129.1k / P 101.9k，今日变化ΔOI: C +50.0k / P +50.1k，平值价格ATM: C $3.55 / P $3.26 ｜ ATM IV 65.4%，净 delta 敞口 -1.1M shares
Top ΔOI: P 125 +21,509 ｜ C 160 +10,286 ｜ C 157 +5,098
仓位参考: Max Pain 150 ｜ Call Wall 150（+8.3%，弱）（OI 6.9k） ｜ Put Wall 125（-9.7%）（OI 27.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 65.4%｜历史 Rank 97%（近端代理）｜IV/RV 0.54×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,111,937 股

📆 12-09 Forward Structure
存量OI: C 54.7k / P 29.7k，今日变化ΔOI: C +18.5k / P +9.6k，平值价格ATM: C $5.06 / P $4.75 ｜ ATM IV 74.7%，净 delta 敞口 -349k shares
Top ΔOI: C 170 +6,002 ｜ C 160 +3,601 ｜ P 145 +1,865
仓位参考: Max Pain 150 ｜ Call Wall 150（+8.3%，弱）（OI 2.2k） ｜ Put Wall 145（+4.7%，弱）（OI 2.7k）
量化解读： 存量 Call 重｜ATM IV 74.7%｜历史 Rank 97%（近端代理）｜IV/RV 0.62×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 348,501 股

📆 12-11 Forward Structure
存量OI: C 231.9k / P 175.6k，今日变化ΔOI: C +22.1k / P +26.8k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 90.2%，净 delta 敞口 -258k shares
Top ΔOI: C 160 +5,470
仓位参考: Max Pain 152 ｜ Call Wall 150（+8.3%，弱）（OI 6.5k） ｜ Put Wall 150（+8.3%，弱）（OI 7.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 90.2%｜历史 Rank 97%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 258,153 股

📆 12-14 Forward Structure
存量OI: C 21.6k / P 9.7k，今日变化ΔOI: C +8.8k / P +3.0k，平值价格ATM: C $7.20 / P $6.15 ｜ ATM IV 70.9%，净 delta 敞口 -8k shares
Top ΔOI: C 160 +2,690 ｜ C 155 +1,467 ｜ C 157 +1,119
仓位参考: Max Pain 150 ｜ Call Wall 150（+8.3%，弱）（OI 1.3k） ｜ Put Wall 150（+8.3%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 70.9%｜历史 Rank 97%（近端代理）｜IV/RV 0.58×（近似）｜净 delta 敞口 负 8,389 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/NVDA_morning.json