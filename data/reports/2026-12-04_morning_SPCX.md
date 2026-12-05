# 期权晨报 2026-12-04（快照 10:20 ET）

📊 市场环境

SPY $723.78 ｜ QQQ $654.41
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
🟡 **近现价集中开仓**: 12-07 138C ΔOI +1,120（距现价 +4.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SPCX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 138.74 → 今开 136.03（-2.0%） | 较昨收变动（含盘初走势） ｜ 今日高 137.68 ｜ 低 131.20

Options: P/C成交量 0.71 | OI比 0.74 | ATM IV 91.4% | Skew 9.5pp | Term 0.78 | ExpMove ±3.8%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价显著（Skew 9.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.74）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.71×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.74×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±3.8% ｜ 12-09（5D）±5.6% ｜ 12-11（7D）±0.0% ｜ 12-14（10D）±7.4%
   ⇒ IV–VIX Spread: +70.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 19,321,442 | GEX Change vs 上次快照 -85,779,770 | Flip: Primary Flip: 130.71（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 765 / LOW 195 / INVALID 1486
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 130.71（全链重定价，覆盖 94%）
最近结构参考: Flip 131（现价高于该位 1.0%）
量化视角： 正 Gamma（1932万，无历史分位）｜正 Gamma 减弱（8578万）｜现价位于 Flip 上方 1.01%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 137（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 131（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 142.0P — Vol 4,810 | 最新价 $3.92 | OI 505→4638 (ΔOI +4133张) | ΔOI/Volume 85.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4133张（+818.4% vs前日OI），连续性待观察（方向未知）
12-04 90.0P — Vol 3,004 | 最新价 $0.01 | OI 1155→4156 (ΔOI +3001张) | ΔOI/Volume 99.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3001张（+259.8% vs前日OI），连续性待观察（方向未知）
12-11 130.0P — Vol 4,816 | 最新价 $1.58 | OI 4139→7129 (ΔOI +2990张) | ΔOI/Volume 62.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2990张（+72.2% vs前日OI），连续性待观察（方向未知）
12-11 90.0P — Vol 3,099 | 最新价 $0.04 | OI 520→3093 (ΔOI +2573张) | ΔOI/Volume 83.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2573张（+494.8% vs前日OI），连续性待观察（方向未知）
12-18 126.0P — Vol 2,850 | 最新价 $1.98 | OI 498→2893 (ΔOI +2395张) | ΔOI/Volume 84.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2395张（+480.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 15,092 张（Put 15,092 / Call 0），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 242.8k / P 180.6k，今日成交量: C 56.9k / P 40.1k，平值价格ATM: C $0.46 / P $0.54 ｜ ATM IV 91.4%，预期波动 ±0.8%，Max Pain 137
Top ΔOI: P 142 +4,133 ｜ P 90 +3,001 ｜ C 130 -2,296

📆 Forward Expiration Structure

12-07  C +4.3k / P +3.1k ｜ Activity HIGH ｜ 3D
12-09  C +1.6k / P +4.7k ｜ Activity HIGH ｜ 5D
12-11  C +7.2k / P +14.2k ｜ Activity HIGH ｜ 7D
12-14  C +0.6k / P +0.4k ｜ Activity HIGH ｜ 10D

📆 12-07 Forward Structure
存量OI: C 26.2k / P 14.4k，今日变化ΔOI: C +4.3k / P +3.1k，平值价格ATM: C $2.36 / P $2.63 ｜ ATM IV 49.3%，净 delta 敞口 -186k shares
Top ΔOI: C 138 +1,120 ｜ P 130 +947 ｜ C 130 -720
仓位参考: Max Pain 135 ｜ Call Wall 145（+9.8%）（OI 5.3k） ｜ Put Wall 130（-1.5%）（OI 2.8k）
量化解读： 存量 Call 重｜ATM IV 49.3%｜历史 Rank 95%（近端代理）｜IV/RV 1.26×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 186,459 股

📆 12-09 Forward Structure
存量OI: C 13.4k / P 11.8k，今日变化ΔOI: C +1.6k / P +4.7k，平值价格ATM: C $3.55 / P $3.80 ｜ ATM IV 58.3%，净 delta 敞口 -161k shares
Top ΔOI: P 125 +1,802 ｜ P 130 +1,615
仓位参考: Max Pain 135 ｜ Call Wall 140（+6.0%，弱）（OI 1.8k） ｜ Put Wall 125（-5.3%，弱）（OI 2.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 58.3%｜历史 Rank 95%（近端代理）｜IV/RV 1.49×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 161,089 股

📆 12-11 Forward Structure
存量OI: C 93.8k / P 90.1k，今日变化ΔOI: C +7.2k / P +14.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 83.7%，净 delta 敞口 -441k shares
Top ΔOI: P 130 +2,990 ｜ P 135 +1,965
仓位参考: Max Pain 135 ｜ Call Wall 145（+9.8%，弱）（OI 14.0k） ｜ Put Wall 130（-1.5%，弱）（OI 7.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 83.7%｜历史 Rank 95%（近端代理）｜IV/RV 2.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 441,292 股

📆 12-14 Forward Structure
存量OI: C 2.3k / P 2.0k，今日变化ΔOI: C +0.6k / P +0.4k，平值价格ATM: C $5.00 / P $4.80 ｜ ATM IV 56.3%，净 delta 敞口 -5k shares
Top ΔOI: P 130 +117 ｜ P 129 +100
仓位参考: Max Pain 140 ｜ Call Wall 140（+6.0%，弱）（OI 0.3k） ｜ Put Wall 140（+6.0%）（OI 0.7k）
量化解读： 存量两侧均衡｜ATM IV 56.3%｜历史 Rank 95%（近端代理）｜IV/RV 1.44×（近似）｜净 delta 敞口 负 4,946 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SPCX_morning.json