# 期权晨报 2026-11-30（快照 10:20 ET）

📊 市场环境

SPY $731.27 ｜ QQQ $654.84
VIX 23.20 ↓2.6%（5D -12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.2（fear）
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
🟡 **近现价集中开仓**: 12-02 140C ΔOI +782（距现价 +2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-07 145C ΔOI +3,962 占该期限总 OI 38.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 133.59 → 今开 131.43（-1.6%） | 较昨收变动（含盘初走势） ｜ 今日高 137.22 ｜ 低 130.06

Options: P/C成交量 0.51 | OI比 1.06 | ATM IV 84.0% | Skew 5.1pp | Term 0.66 | ExpMove ±4.3%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.66，近月 IV 高于远月）｜保护溢价中性（Skew 5.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.51×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.06×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-02（2D）±4.3% ｜ 12-04（4D）±5.9% ｜ 12-07（7D）±6.6% ｜ 12-09（9D）±9.8%
   ⇒ IV–VIX Spread: +60.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 50,526,132 | GEX Change vs 上次快照 34,259,571 | Flip: Primary Flip: 130.53（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 804 / LOW 204 / INVALID 884
结构观察区: Primary Flip 130.53（全链重定价，覆盖 98%）
最近结构参考: Flip 131（现价高于该位 4.8%）
量化视角： 正 Gamma（5053万，无历史分位）｜正 Gamma 增强（+3426万）｜现价位于 Flip 上方 4.84%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 128（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 131（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 115.0P — Vol 4,886 | 最新价 $0.56 | OI 12648→16887 (ΔOI +4239张) | ΔOI/Volume 86.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4239张（+33.5% vs前日OI），连续性待观察（方向未知）
12-04 114.0P — Vol 4,318 | 最新价 $0.49 | OI 881→5007 (ΔOI +4126张) | ΔOI/Volume 95.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4126张（+468.3% vs前日OI），连续性待观察（方向未知）
12-07 145.0C — Vol 4,587 | 最新价 $1.16 | OI 137→4099 (ΔOI +3962张) | ΔOI/Volume 86.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3962张（+2892.0% vs前日OI），连续性待观察（方向未知）
12-04 140.0C — Vol 7,048 | 最新价 $2.02 | OI 8272→11350 (ΔOI +3078张) | ΔOI/Volume 43.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3078张（+37.2% vs前日OI），连续性待观察（方向未知）
11-30 135.0C — Vol 11,971 | 最新价 $1.61 | OI 847→3809 (ΔOI +2962张) | ΔOI/Volume 24.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2962张（+349.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 18,367 张（Put 8,365 / Call 10,002），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 53.8k / P 57.0k，今日成交量: C 81.4k / P 41.1k，平值价格ATM: C $1.07 / P $1.43 ｜ ATM IV 84.0%，预期波动 ±1.8%，Max Pain 128
Top ΔOI: C 135 +2,962 ｜ C 130 +1,900 ｜ C 132 +1,744

📆 Forward Expiration Structure

12-02  C +4.4k / P +1.6k ｜ Activity HIGH ｜ 2D
12-04  C +17.9k / P +23.7k ｜ Activity HIGH ｜ 4D
12-07  C +4.9k / P +0.8k ｜ Activity HIGH ｜ 7D
12-09  C +1.0k / P +0.2k ｜ Activity HIGH ｜ 9D

📆 12-02 Forward Structure
存量OI: C 22.2k / P 9.2k，今日变化ΔOI: C +4.4k / P +1.6k，平值价格ATM: C $2.81 / P $3.05 ｜ ATM IV 68.0%，净 delta 敞口 121k shares
Top ΔOI: C 150 +959 ｜ C 140 +782 ｜ C 134 +459
仓位参考: Max Pain 126 ｜ Call Wall 150（+9.6%）（OI 3.1k） ｜ Put Wall 130（-5.0%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 68.0%｜历史 Rank 92%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 121,104 股

📆 12-04 Forward Structure
存量OI: C 142.2k / P 123.2k，今日变化ΔOI: C +17.9k / P +23.7k，平值价格ATM: C $3.87 / P $4.20 ｜ ATM IV 68.3%，净 delta 敞口 475k shares
Top ΔOI: P 115 +4,239 ｜ P 114 +4,126 ｜ C 140 +3,078
仓位参考: Max Pain 135 ｜ Call Wall 140（+2.3%，弱）（OI 11.3k） ｜ Put Wall 140（+2.3%，弱）（OI 11.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 68.3%｜历史 Rank 92%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 475,173 股

📆 12-07 Forward Structure
存量OI: C 7.8k / P 2.4k，今日变化ΔOI: C +4.9k / P +0.8k，平值价格ATM: C $4.50 / P $4.50 ｜ ATM IV 59.1%，净 delta 敞口 111k shares
Top ΔOI: C 145 +3,962 ｜ C 150 +255
仓位参考: Max Pain 127 ｜ Call Wall 145（+6.0%）（OI 4.1k） ｜ Put Wall 130（-5.0%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 59.1%｜历史 Rank 92%（近端代理）｜IV/RV 0.94×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 111,348 股

📆 12-09 Forward Structure
存量OI: C 3.5k / P 1.4k，今日变化ΔOI: C +1.0k / P +0.2k，平值价格ATM: C $4.50 / P $8.85 ｜ ATM IV 64.4%，净 delta 敞口 18k shares
Top ΔOI: C 131 +167 ｜ C 150 +139
仓位参考: Max Pain 123 ｜ Call Wall 146（+6.7%）（OI 0.7k） ｜ Put Wall 125（-8.7%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 64.4%｜历史 Rank 92%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 18,126 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/SPCX_morning.json