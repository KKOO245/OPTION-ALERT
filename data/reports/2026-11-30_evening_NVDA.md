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
🟡 **近现价集中开仓**: 12-04 160C ΔOI +14,460（距现价 +4.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 147.34 → 收盘 152.55（+3.5%） ｜ 今日高 153.47 ｜ 低 146.88 ｜ 昨收 150.49 → 收盘 152.55（+1.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.58 | OI比 0.53 | ATM IV 55.7% | Skew -12.6pp | Term 0.98 | ExpMove ±5.4%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构正常（Term 0.98）｜Put 保护异常便宜（Skew -12.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-02（2D）±5.4% ｜ 12-04（4D）±7.3% ｜ 12-07（7D）±8.4% ｜ 12-09（9D）±10.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 137,639,918 | GEX Change vs 上次快照 43,656,314 | Flip: Primary Flip: 140.75（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 1327 / LOW 278 / INVALID 871
结构观察区: Primary Flip 140.75（全链重定价，覆盖 96%）
最近结构参考: Flip 141（现价高于该位 8.4%）
量化视角： 正 Gamma（1.38亿，无历史分位）｜正 Gamma 增强（+4366万）｜现价位于 Flip 上方 8.38%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 141（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 45.0P — Vol 17,246（Yahoo补） | 最新价 $0.01 | OI 71→17310 (ΔOI +17239张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17239张（+24280.3% vs前日OI），连续性待观察（方向未知）
12-04 160.0C — Vol 45,634 | 最新价 $2.65 | OI 39283→53743 (ΔOI +14460张) | ΔOI/Volume 31.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14460张（+36.8% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 31,699 张（Put 17,239 / Call 14,460），跨 1 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-02  C +18.0k / P +16.1k ｜ Activity HIGH ｜ 2D
12-04  C +76.8k / P +76.5k ｜ Activity HIGH ｜ 4D
12-07  C +4.3k / P +4.0k ｜ Activity HIGH ｜ 7D
12-09  C +1.6k / P +1.2k ｜ Activity HIGH ｜ 9D

📆 12-02 Forward Structure
存量OI: C 98.6k / P 49.5k，今日变化ΔOI: C +18.0k / P +16.1k，平值价格ATM: C $3.97 / P $4.25 ｜ ATM IV 91.2%，净 delta 敞口 215k shares
Top ΔOI: C 165 +2,561 ｜ C 167 +2,499
仓位参考: Max Pain 150 ｜ Call Wall 167.5（+9.8%，弱）（OI 11.2k） ｜ Put Wall 145（-4.9%，弱）（OI 3.4k）
量化解读： 存量 Call 重｜ATM IV 91.2%｜历史 Rank 78%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 215,075 股

📆 12-04 Forward Structure
存量OI: C 461.7k / P 327.2k，今日变化ΔOI: C +76.8k / P +76.5k，平值价格ATM: C $5.50 / P $5.70 ｜ ATM IV 87.7%，净 delta 敞口 2.0M shares
Top ΔOI: C 160 +14,460
仓位参考: Max Pain 150 ｜ Call Wall 160（+4.9%，弱）（OI 53.7k） ｜ Put Wall 160（+4.9%，弱）（OI 10.6k）
量化解读： 存量 Call 重｜ATM IV 87.7%｜历史 Rank 78%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,012,459 股

📆 12-07 Forward Structure
存量OI: C 26.6k / P 12.7k，今日变化ΔOI: C +4.3k / P +4.0k，平值价格ATM: C $6.20 / P $6.55 ｜ ATM IV 74.2%，净 delta 敞口 18k shares
Top ΔOI: P 145 +1,182 ｜ C 165 +463
仓位参考: Max Pain 150 ｜ Call Wall 160（+4.9%，弱）（OI 2.6k） ｜ Put Wall 145（-4.9%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 74.2%｜历史 Rank 78%（近端代理）｜IV/RV 0.60×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 17,887 股

📆 12-09 Forward Structure
存量OI: C 7.5k / P 5.7k，今日变化ΔOI: C +1.6k / P +1.2k，平值价格ATM: C $7.35 / P $8.35 ｜ ATM IV 71.5%，净 delta 敞口 10k shares
仓位参考: Max Pain 152 ｜ Call Wall 155（+1.6%）（OI 1.6k） ｜ Put Wall 142（-6.9%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 71.5%｜历史 Rank 78%（近端代理）｜IV/RV 0.58×（近似）｜净 delta 敞口 正 10,113 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/NVDA_evening.json