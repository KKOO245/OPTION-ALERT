# 期权晚报 2026-11-30（快照 16:40 ET）

📊 市场环境

SPY $732.92 ｜ QQQ $658.15
VIX 21.96 ↓7.8%（5D -17.5%） ｜ Vol Regime: ELEVATED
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
🟡 **近现价集中开仓**: 12-02 140C ΔOI +782（距现价 +1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-07 145C ΔOI +3,962 占该期限总 OI 38.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 131.43 → 收盘 137.92（+4.9%） ｜ 今日高 138.50 ｜ 低 130.06 ｜ 昨收 133.59 → 收盘 137.92（+3.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.70 | OI比 1.06 | ATM IV 65.9% | Skew 18.6pp | Term 0.79 | ExpMove ±3.7%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价显著（Skew 18.6pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.70×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.06×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-02（2D）±3.7% ｜ 12-04（4D）±5.3% ｜ 12-07（7D）±6.6% ｜ 12-09（9D）±7.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 50,141,545 | GEX Change vs 上次快照 -384,587 | Flip: Primary Flip: 131.08（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 739 / LOW 215 / INVALID 938
结构观察区: Primary Flip 131.08（全链重定价，覆盖 94%）
最近结构参考: Flip 131（现价高于该位 5.2%）
量化视角： 正 Gamma（5014万，无历史分位）｜正 Gamma 减弱（38万）｜现价位于 Flip 上方 5.22%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 128（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 131（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 115.0P — Vol 9,311 | 最新价 $0.12 | OI 12648→16887 (ΔOI +4239张) | ΔOI/Volume 45.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4239张（+33.5% vs前日OI），连续性待观察（方向未知）
12-04 114.0P — Vol 4,246 | 最新价 $0.12 | OI 881→5007 (ΔOI +4126张) | ΔOI/Volume 97.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4126张（+468.3% vs前日OI），连续性待观察（方向未知）
12-07 145.0C — Vol 841 | 最新价 $1.35 | OI 137→4099 (ΔOI +3962张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3962张（+2892.0% vs前日OI），连续性待观察（方向未知）
12-04 140.0C — Vol 15,280 | 最新价 $2.62 | OI 8272→11350 (ΔOI +3078张) | ΔOI/Volume 20.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3078张（+37.2% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 15,405 张（Put 8,365 / Call 7,040），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-02  C +4.4k / P +1.6k ｜ Activity HIGH ｜ 2D
12-04  C +17.9k / P +23.7k ｜ Activity HIGH ｜ 4D
12-07  C +4.9k / P +0.8k ｜ Activity HIGH ｜ 7D
12-09  C +1.0k / P +0.2k ｜ Activity HIGH ｜ 9D

📆 12-02 Forward Structure
存量OI: C 22.2k / P 9.2k，今日变化ΔOI: C +4.4k / P +1.6k，平值价格ATM: C $2.50 / P $2.55 ｜ ATM IV 61.6%，净 delta 敞口 140k shares
Top ΔOI: C 150 +959 ｜ C 140 +782 ｜ C 134 +459
仓位参考: Max Pain 126 ｜ Call Wall 150（+8.8%）（OI 3.1k） ｜ Put Wall 130（-5.7%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 61.6%｜历史 Rank 62%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 140,378 股

📆 12-04 Forward Structure
存量OI: C 142.2k / P 123.2k，今日变化ΔOI: C +17.9k / P +23.7k，平值价格ATM: C $3.60 / P $3.74 ｜ ATM IV 62.9%，净 delta 敞口 546k shares
Top ΔOI: P 115 +4,239 ｜ C 140 +3,078
仓位参考: Max Pain 135 ｜ Call Wall 140（+1.5%，弱）（OI 11.3k） ｜ Put Wall 140（+1.5%，弱）（OI 11.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 62.9%｜历史 Rank 62%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 545,992 股

📆 12-07 Forward Structure
存量OI: C 7.8k / P 2.4k，今日变化ΔOI: C +4.9k / P +0.8k，平值价格ATM: C $4.15 / P $5.01 ｜ ATM IV 53.6%，净 delta 敞口 118k shares
Top ΔOI: C 145 +3,962 ｜ C 150 +255
仓位参考: Max Pain 127 ｜ Call Wall 145（+5.1%）（OI 4.1k） ｜ Put Wall 130（-5.7%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 53.6%｜历史 Rank 62%（近端代理）｜IV/RV 0.85×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 117,568 股

📆 12-09 Forward Structure
存量OI: C 3.5k / P 1.4k，今日变化ΔOI: C +1.0k / P +0.2k，平值价格ATM: C $5.00 / P $5.09 ｜ ATM IV 57.1%，净 delta 敞口 20k shares
Top ΔOI: C 131 +167 ｜ C 150 +139
仓位参考: Max Pain 123 ｜ Call Wall 146（+5.9%）（OI 0.7k） ｜ Put Wall 125（-9.4%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 57.1%｜历史 Rank 62%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 正 19,912 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/SPCX_evening.json