# 期权晨报 2026-12-01（快照 10:20 ET）

📊 市场环境

SPY $734.87 ｜ QQQ $662.28
VIX 20.39 ↓7.2%（5D -22.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.9（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-01

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 55.4 ｜ 前值 55.5　✅ 今日已公布
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 7.739 ｜ 前值 7.525　✅ 今日已公布
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（3D）ATM IV 125.8% vs 12-11 107.4%（差 +18.4pp），覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 230C ΔOI +1,772（距现价 +2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 192.42 → 今开 211.07（+9.7%） | 较昨收变动（含盘初走势） ｜ 今日高 229.82 ｜ 低 209.00

Options: P/C成交量 0.43 | OI比 0.81 | ATM IV 125.8% | Skew 1.9pp | Term 0.74 | ExpMove ±9.5%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价薄（Skew 1.9pp）｜存量 Call 偏重（OI比 0.81）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.43×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.81×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（3D）±9.5% ｜ 12-11（10D）±14.4% ｜ 12-18（17D）±17.5% ｜ 12-24（23D）±19.3%
   ⇒ IV–VIX Spread: +105.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,578,012 | GEX Change vs 上次快照 6,447,471 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 479 / LOW 125 / INVALID 266
结构观察区: NO_CROSS
量化视角： 正 Gamma（758万，无历史分位）｜正 Gamma 增强（+645万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 172（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 200.0C — Vol 9,303 | 最新价 $8.40 | OI 2214→4112 (ΔOI +1898张) | ΔOI/Volume 20.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1898张（+85.7% vs前日OI），连续性待观察（方向未知）
12-04 230.0C — Vol 2,427 | 最新价 $2.10 | OI 326→2098 (ΔOI +1772张) | ΔOI/Volume 73.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1772张（+543.6% vs前日OI），连续性待观察（方向未知）
12-04 220.0C — Vol 3,087 | 最新价 $3.34 | OI 765→2529 (ΔOI +1764张) | ΔOI/Volume 57.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1764张（+230.6% vs前日OI），连续性待观察（方向未知）
12-18 200.0C — Vol 4,779 | 最新价 $15.85 | OI 4831→6477 (ΔOI +1646张) | ΔOI/Volume 34.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1646张（+34.1% vs前日OI），连续性待观察（方向未知）
12-04 150.0P — Vol 3,370 | 最新价 $0.53 | OI 2730→4293 (ΔOI +1563张) | ΔOI/Volume 46.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1563张（+57.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,643 张（Put 1,563 / Call 7,080），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +14.6k / P +8.6k ｜ Activity HIGH ｜ 3D
12-11  C +3.8k / P +1.8k ｜ Activity HIGH ｜ 10D
12-18  C +1.2k / P +1.5k ｜ Activity MEDIUM △ ｜ 17D
12-24  C +0.7k / P +0.5k ｜ Activity HIGH ｜ 23D

📆 12-04 Forward Structure
存量OI: C 39.1k / P 31.8k，今日变化ΔOI: C +14.6k / P +8.6k，平值价格ATM: C $11.40 / P $9.80 ｜ ATM IV 125.8%，净 delta 敞口 1.0M shares
Top ΔOI: C 200 +1,898 ｜ C 230 +1,772 ｜ C 220 +1,764
仓位参考: Max Pain 172 ｜ Call Wall 220（-1.6%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 125.8%｜历史 Rank 80%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,040,413 股

📆 12-11 Forward Structure
存量OI: C 11.5k / P 8.2k，今日变化ΔOI: C +3.8k / P +1.8k，平值价格ATM: C $15.75 / P $16.50 ｜ ATM IV 107.4%，净 delta 敞口 258k shares
Top ΔOI: C 200 +786 ｜ C 175 +471 ｜ P 175 +397
仓位参考: Max Pain 175 ｜ Call Wall 230（+2.9%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 107.4%｜历史 Rank 80%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 257,734 股

12-18（MEDIUM △）Top ΔOI: 200C +1,646 ｜ 210C -1,083
12-18（MEDIUM △）仓位参考: Max Pain 200 ｜ Call Wall 220（-1.6%，弱）（OI 4.0k） ｜ Put Wall 210（-6.0%，弱）（OI 4.2k）

📆 12-24 Forward Structure
存量OI: C 5.7k / P 5.3k，今日变化ΔOI: C +0.7k / P +0.5k，平值价格ATM: C $21.67 / P $21.41 ｜ ATM IV 97.7%，净 delta 敞口 42k shares
Top ΔOI: P 155 +391 ｜ C 185 +209
仓位参考: Max Pain 170 ｜ Call Wall 215（-3.8%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜ATM IV 97.7%｜历史 Rank 80%（近端代理）｜IV/RV 0.74×（近似）｜净 delta 敞口 正 42,493 股

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 125.8% vs 12-11 107.4%（差 +18.4pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/BE_morning.json