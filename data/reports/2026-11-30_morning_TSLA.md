# 期权晨报 2026-11-30（快照 10:20 ET）

📊 市场环境

SPY $733.02 ｜ QQQ $658.15
VIX 23.20 ↓2.6%（5D -12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 29.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-11-30

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 待公布 ｜ 前值 55.5
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 待公布 ｜ 前值 7.523
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-02 420C ΔOI +2,424（距现价 +2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-04 140P ΔOI +72,295 占该期限总 OI 22.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 400.00 → 今开 415.23（+3.8%） | 较昨收变动（含盘初走势） ｜ 今日高 417.00 ｜ 低 404.11

Options: P/C成交量 0.64 | OI比 1.15 | ATM IV 80.6% | Skew 3.1pp | Term 0.76 | ExpMove ±3.9%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价中性（Skew 3.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.64×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.15×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-02（2D）±3.9% ｜ 12-04（4D）±0.0% ｜ 12-07（7D）±6.0% ｜ 12-09（9D）±7.3%
   ⇒ IV–VIX Spread: +57.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 97,613,423 | GEX Change vs 上次快照 37,075,625 | Flip: Primary Flip: 374.35（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1314 / LOW 197 / INVALID 807
结构观察区: Primary Flip 374.35（全链重定价，覆盖 99%）
Call Wall 400（弱结构｜现价高于该位 2.2%）
最近结构参考: Call Wall 400（现价高于该位 2.2%）
量化视角： 正 Gamma（9761万，无历史分位）｜正 Gamma 增强（+3708万）｜现价位于 Flip 上方 9.21%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 390（MaxPain，仅结算参考） / 400（Call Wall，弱结构）。
• Gamma 区域：切换参考 374（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 140.0P — Vol 72,308 | 最新价 $0.01 | OI 472→72767 (ΔOI +72295张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增72295张（+15316.7% vs前日OI），连续性待观察（方向未知）
12-04 150.0P — Vol 12,726 | 最新价 $0.01 | OI 2407→14538 (ΔOI +12131张) | ΔOI/Volume 95.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12131张（+504.0% vs前日OI），连续性待观察（方向未知）
11-30 250.0P — Vol 9,988 | 最新价 $0.02 | OI 655→10574 (ΔOI +9919张) | ΔOI/Volume 99.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9919张（+1514.3% vs前日OI），连续性待观察（方向未知）
12-04 200.0P — Vol 9,509 | 最新价 $0.05 | OI 3460→12086 (ΔOI +8626张) | ΔOI/Volume 90.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8626张（+249.3% vs前日OI），连续性待观察（方向未知）
11-30 440.0C — Vol 8,869 | 最新价 $0.08 | OI 136→8365 (ΔOI +8229张) | ΔOI/Volume 92.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8229张（+6050.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 111,200 张（Put 102,971 / Call 8,229），跨 2 个期限｜远端彩票/名义（4 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 62.5k / P 72.1k，今日成交量: C 256.0k / P 162.6k，平值价格ATM: C $2.78 / P $4.45 ｜ ATM IV 80.6%，预期波动 ±1.8%，Max Pain 390
Top ΔOI: P 250 +9,919 ｜ C 440 +8,229 ｜ P 255 +7,143

📆 Forward Expiration Structure

12-02  C +8.4k / P +8.9k ｜ Activity HIGH ｜ 2D
12-04  C +39.2k / P +116.7k ｜ Activity HIGH ｜ 4D
12-07  C +3.3k / P +4.8k ｜ Activity HIGH ｜ 7D
12-09  C +1.4k / P +0.4k ｜ Activity HIGH ｜ 9D

📆 12-02 Forward Structure
存量OI: C 19.8k / P 20.3k，今日变化ΔOI: C +8.4k / P +8.9k，平值价格ATM: C $7.16 / P $8.85 ｜ ATM IV 61.5%，净 delta 敞口 81k shares
Top ΔOI: C 420 +2,424 ｜ P 407 +1,031
仓位参考: Max Pain 388 ｜ Call Wall 420（+2.7%）（OI 3.2k） ｜ Put Wall 407.5（-0.3%，弱）（OI 1.0k）
量化解读： 存量两侧均衡｜ATM IV 61.5%｜历史 Rank 89%（近端代理）｜IV/RV 1.02×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 80,546 股

📆 12-04 Forward Structure
存量OI: C 120.6k / P 205.4k，今日变化ΔOI: C +39.2k / P +116.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 58.3%，净 delta 敞口 1.4M shares
Top ΔOI: P 140 +72,295
仓位参考: Max Pain 380 ｜ Call Wall 400（-2.2%）（OI 13.9k）
量化解读： 存量 Put 重｜ATM IV 58.3%｜历史 Rank 89%（近端代理）｜IV/RV 0.96×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,367,300 股

📆 12-07 Forward Structure
存量OI: C 7.0k / P 6.5k，今日变化ΔOI: C +3.3k / P +4.8k，平值价格ATM: C $11.40 / P $13.08 ｜ ATM IV 52.8%，净 delta 敞口 73k shares
Top ΔOI: P 370 +2,075 ｜ C 410 +715 ｜ P 387 +556
仓位参考: Max Pain 390 ｜ Call Wall 410（+0.3%）（OI 0.9k） ｜ Put Wall 370（-9.5%）（OI 2.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 52.8%｜历史 Rank 89%（近端代理）｜IV/RV 0.87×（近似）｜净 delta 敞口 正 73,235 股

📆 12-09 Forward Structure
存量OI: C 3.9k / P 1.3k，今日变化ΔOI: C +1.4k / P +0.4k，平值价格ATM: C $13.81 / P $16.10 ｜ ATM IV 55.2%，净 delta 敞口 57k shares
Top ΔOI: C 352 +271 ｜ C 430 +130
仓位参考: Max Pain 360 ｜ Call Wall 410（+0.3%，弱）（OI 0.3k） ｜ Put Wall 392.5（-4.0%，弱）（OI 88）
量化解读： 存量 Call 重｜ATM IV 55.2%｜历史 Rank 89%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 正 56,871 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/TSLA_morning.json