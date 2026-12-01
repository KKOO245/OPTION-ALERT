# 期权晨报 2026-12-01（快照 12:03 ET）

📊 市场环境

SPY $739.09 ｜ QQQ $670.01
VIX 19.90 ↓9.4%（5D -24.5%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 35.0（fear）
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
🟡 **近现价集中开仓**: 12-04 187C ΔOI +7,830（距现价 +4.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 168.39 → 今开 170.76（+1.4%） | 较昨收变动（含盘初走势） ｜ 今日高 180.79 ｜ 低 170.76

Options: P/C成交量 0.49 | OI比 0.61 | ATM IV 57.6% | Skew 5.2pp | Term 0.83 | ExpMove ±4.4%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构倒挂（Term 0.83，近月 IV 高于远月）｜保护溢价中性（Skew 5.2pp）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.49×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±4.4% ｜ 12-11（10D）±7.1% ｜ 12-18（17D）±8.8% ｜ 12-24（23D）±10.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 66,352,776 | GEX Change vs 上次快照 25,786,946 | Flip: Primary Flip: 160.20（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 462 / LOW 174 / INVALID 186
结构观察区: Primary Flip 160.20（全链重定价，覆盖 100%）
Call Wall 170（弱结构｜现价高于该位 5.3%）
最近结构参考: Call Wall 170（现价高于该位 5.3%）
量化视角： 正 Gamma（6635万，无历史分位）｜正 Gamma 增强（+2579万）｜现价位于 Flip 上方 11.73%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 165（MaxPain，仅结算参考） / 170（Call Wall，弱结构）。
• Gamma 区域：切换参考 160（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 187.5C — Vol 9,241 | 最新价 $0.18 | OI 1097→8927 (ΔOI +7830张) | ΔOI/Volume 84.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7830张（+713.8% vs前日OI），连续性待观察（方向未知）
12-04 190.0C — Vol 13,465 | 最新价 $0.12 | OI 3031→10498 (ΔOI +7467张) | ΔOI/Volume 55.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7467张（+246.3% vs前日OI），连续性待观察（方向未知）
12-04 160.0P — Vol 5,375 | 最新价 $1.66 | OI 1636→3140 (ΔOI +1504张) | ΔOI/Volume 28.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1504张（+91.9% vs前日OI），连续性待观察（方向未知）
12-04 182.5C — Vol 3,129 | 最新价 $0.52 | OI 1692→2968 (ΔOI +1276张) | ΔOI/Volume 40.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1276张（+75.4% vs前日OI），连续性待观察（方向未知）
12-04 170.0P — Vol 5,293 | 最新价 $5.30 | OI 809→2040 (ΔOI +1231张) | ΔOI/Volume 23.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1231张（+152.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 19,308 张（Put 2,735 / Call 16,573），跨 1 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +20.6k / P +9.5k ｜ Activity HIGH ｜ 3D
12-11  C +2.4k / P +3.8k ｜ Activity HIGH ｜ 10D
12-18  C +0.2k / P +3.4k ｜ Activity HIGH ｜ 17D
12-24  C +0.6k / P +1.5k ｜ Activity HIGH ｜ 23D

📆 12-04 Forward Structure
存量OI: C 108.3k / P 66.4k，今日变化ΔOI: C +20.6k / P +9.5k，平值价格ATM: C $3.45 / P $4.40 ｜ ATM IV 57.6%，净 delta 敞口 341k shares
Top ΔOI: C 187 +7,830 ｜ C 190 +7,467
仓位参考: Max Pain 165 ｜ Call Wall 170（-5.0%，弱）（OI 16.6k）
量化解读： 存量 Call 重｜ATM IV 57.6%｜历史 Rank 60%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 340,968 股

📆 12-11 Forward Structure
存量OI: C 20.6k / P 23.3k，今日变化ΔOI: C +2.4k / P +3.8k，平值价格ATM: C $5.80 / P $6.83 ｜ ATM IV 52.4%，净 delta 敞口 80k shares
Top ΔOI: C 177 +752 ｜ P 165 +446
仓位参考: Max Pain 170 ｜ Call Wall 185（+3.4%，弱）（OI 1.9k） ｜ Put Wall 170（-5.0%，弱）（OI 1.9k）
量化解读： 存量两侧均衡｜ATM IV 52.4%｜历史 Rank 60%（近端代理）｜IV/RV 0.89×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 80,087 股

📆 12-18 Forward Structure
存量OI: C 269.5k / P 267.7k，今日变化ΔOI: C +0.2k / P +3.4k，平值价格ATM: C $7.50 / P $8.29 ｜ ATM IV 50.7%，净 delta 敞口 -58k shares
Top ΔOI: P 150 +1,097 ｜ P 155 +909
仓位参考: Max Pain 140 ｜ Call Wall 185（+3.4%，弱）（OI 16.3k） ｜ Put Wall 170（-5.0%，弱）（OI 5.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 50.7%｜历史 Rank 60%（近端代理）｜IV/RV 0.87×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 57,603 股

📆 12-24 Forward Structure
存量OI: C 8.7k / P 6.0k，今日变化ΔOI: C +0.6k / P +1.5k，平值价格ATM: C $8.70 / P $9.29 ｜ ATM IV 49.3%，净 delta 敞口 16k shares
仓位参考: Max Pain 160 ｜ Call Wall 190（+6.1%，弱）（OI 1.1k） ｜ Put Wall 165（-7.8%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 49.3%｜历史 Rank 60%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 正 15,531 股

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 57.6% vs 12-11 52.4%（差 +5.2pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/PLTR_morning.json