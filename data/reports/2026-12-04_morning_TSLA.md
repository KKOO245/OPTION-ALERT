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
🔴 **Vol Regime 升档**: NORMAL → ELEVATED（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-09 410P ΔOI +1,127（距现价 -0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## TSLA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 424.76 → 今开 420.12（-1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 424.57 ｜ 低 409.30

Options: P/C成交量 1.06 | OI比 1.52 | ATM IV 120.8% | Skew 5.3pp | Term 0.45 | ExpMove ±2.9%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.45，近月 IV 高于远月）｜保护溢价中性（Skew 5.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.06×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.52×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±2.9% ｜ 12-09（5D）±4.6% ｜ 12-11（7D）±0.0% ｜ 12-14（10D）±6.2%
   ⇒ IV–VIX Spread: +99.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 75,899,534 | GEX Change vs 上次快照 -46,190,332 | Flip: Primary Flip: 390.94（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1234 / LOW 310 / INVALID 1202
结构观察区: Primary Flip 390.94（全链重定价，覆盖 97%）
Call Wall 440（弱结构｜现价低于该位 6.7%）
最近结构参考: Flip 391（现价高于该位 5.0%）
量化视角： 正 Gamma（7590万，无历史分位）｜正 Gamma 减弱（4619万）｜现价位于 Flip 上方 5.01%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 400（MaxPain，仅结算参考）；上方 440（Call Wall，弱结构）。
• Gamma 区域：切换参考 391（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 440.0C — Vol 21,961 | 最新价 $14.61 | OI 1213→17882 (ΔOI +16669张) | ΔOI/Volume 75.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16669张（+1374.2% vs前日OI），连续性待观察（方向未知）
12-11 150.0P — Vol 14,347 | 最新价 $0.01 | OI 304→13621 (ΔOI +13317张) | ΔOI/Volume 92.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13317张（+4380.6% vs前日OI），连续性待观察（方向未知）
12-11 240.0P — Vol 9,041 | 最新价 $0.03 | OI 1451→8690 (ΔOI +7239张) | ΔOI/Volume 80.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7239张（+498.9% vs前日OI），连续性待观察（方向未知）
12-11 140.0P — Vol 4,800 | 最新价 $0.01 | OI 1545→5974 (ΔOI +4429张) | ΔOI/Volume 92.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4429张（+286.7% vs前日OI），连续性待观察（方向未知）
12-04 450.0C — Vol 28,836 | 最新价 $0.37 | OI 12938→16265 (ΔOI +3327张) | ΔOI/Volume 11.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3327张（+25.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 44,981 张（Put 24,985 / Call 19,996），跨 3 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 204.9k / P 312.1k，今日成交量: C 159.1k / P 168.3k，平值价格ATM: C $0.50 / P $0.50 ｜ ATM IV 120.8%，预期波动 ±0.2%，Max Pain 400
Top ΔOI: C 450 +3,327 ｜ C 460 +3,184 ｜ C 480 +2,618

📆 Forward Expiration Structure

12-07  C +9.3k / P +5.9k ｜ Activity HIGH ｜ 3D
12-09  C +3.8k / P +2.8k ｜ Activity HIGH ｜ 5D
12-11  C +13.5k / P +29.2k ｜ Activity HIGH ｜ 7D
12-14  C +1.0k / P +0.6k ｜ Activity HIGH ｜ 10D

📆 12-07 Forward Structure
存量OI: C 29.9k / P 29.3k，今日变化ΔOI: C +9.3k / P +5.9k，平值价格ATM: C $6.23 / P $5.79 ｜ ATM IV 38.7%，净 delta 敞口 -143k shares
Top ΔOI: C 435 +1,283 ｜ C 450 +1,165
仓位参考: Max Pain 415 ｜ Call Wall 450（+9.6%）（OI 3.1k） ｜ Put Wall 400（-2.6%，弱）（OI 2.4k）
量化解读： 存量两侧均衡｜ATM IV 38.7%｜历史 Rank 98%（近端代理）｜IV/RV 0.67×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 142,984 股

📆 12-09 Forward Structure
存量OI: C 15.5k / P 11.7k，今日变化ΔOI: C +3.8k / P +2.8k，平值价格ATM: C $10.15 / P $8.80 ｜ ATM IV 46.0%，净 delta 敞口 -93k shares
Top ΔOI: P 410 +1,127 ｜ C 440 +646
仓位参考: Max Pain 415 ｜ Call Wall 450（+9.6%，弱）（OI 2.2k） ｜ Put Wall 410（-0.1%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 46.0%｜历史 Rank 98%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 负 92,842 股

📆 12-11 Forward Structure
存量OI: C 70.7k / P 93.0k，今日变化ΔOI: C +13.5k / P +29.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 65.9%，净 delta 敞口 23k shares
Top ΔOI: P 240 +7,239
仓位参考: Max Pain 400 ｜ Call Wall 420（+2.3%，弱）（OI 5.8k）
量化解读： 存量 Put 重｜ATM IV 65.9%｜历史 Rank 98%（近端代理）｜IV/RV 1.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 22,952 股

📆 12-14 Forward Structure
存量OI: C 2.7k / P 2.6k，今日变化ΔOI: C +1.0k / P +0.6k，平值价格ATM: C $13.25 / P $12.02 ｜ ATM IV 46.1%，净 delta 敞口 -4k shares
仓位参考: Max Pain 415 ｜ Call Wall 430（+4.7%）（OI 0.5k） ｜ Put Wall 410（-0.1%）（OI 0.4k）
量化解读： 存量两侧均衡｜ATM IV 46.1%｜历史 Rank 98%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 负 4,217 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/TSLA_morning.json