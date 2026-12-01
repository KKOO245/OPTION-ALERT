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
🟡 **近现价集中开仓**: 12-02 420C ΔOI +4,129（距现价 -0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 413.73 → 今开 417.69（+1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 425.66 ｜ 低 413.13

Options: P/C成交量 0.37 | OI比 0.76 | ATM IV 48.1% | Skew 3.9pp | Term 0.89 | ExpMove ±2.2%（近端） | Rank 36%
量化视角： IV 中性（Rank 36%）｜期限结构倒挂（Term 0.89，近月 IV 高于远月）｜保护溢价中性（Skew 3.9pp）｜存量 Call 偏重（OI比 0.76）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.37×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-02（1D）±2.2% ｜ 12-04（3D）±3.8% ｜ 12-07（6D）±4.5% ｜ 12-09（8D）±5.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 139,866,979 | GEX Change vs 上次快照 44,555,600 | Flip: Primary Flip: 381.33（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1261 / LOW 232 / INVALID 807
结构观察区: Primary Flip 381.33（全链重定价，覆盖 100%）
Call Wall 450（弱结构｜现价低于该位 6.0%）
最近结构参考: Call Wall 450（现价低于该位 6.0%）
量化视角： 正 Gamma（1.40亿，无历史分位）｜正 Gamma 增强（+4456万）｜现价位于 Flip 上方 10.93%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 400（MaxPain，仅结算参考）；上方 450（Call Wall，弱结构）。
• Gamma 区域：切换参考 381（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 250.0P — Vol 13,189 | 最新价 $0.04 | OI 2029→14729 (ΔOI +12700张) | ΔOI/Volume 96.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12700张（+625.9% vs前日OI），连续性待观察（方向未知）
12-02 450.0C — Vol 7,111 | 最新价 $0.20 | OI 1142→6109 (ΔOI +4967张) | ΔOI/Volume 69.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4967张（+434.9% vs前日OI），连续性待观察（方向未知）
12-04 450.0C — Vol 14,516 | 最新价 $0.66 | OI 4956→9158 (ΔOI +4202张) | ΔOI/Volume 28.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4202张（+84.8% vs前日OI），连续性待观察（方向未知）
12-02 420.0C — Vol 20,684 | 最新价 $3.80 | OI 3186→7315 (ΔOI +4129张) | ΔOI/Volume 20.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4129张（+129.6% vs前日OI），连续性待观察（方向未知）
12-04 430.0C — Vol 11,945 | 最新价 $2.90 | OI 4443→8415 (ΔOI +3972张) | ΔOI/Volume 33.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3972张（+89.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 29,970 张（Put 12,700 / Call 17,270），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-02  C +35.7k / P +22.0k ｜ Activity HIGH ｜ 1D
12-04  C +29.5k / P +40.4k ｜ Activity HIGH ｜ 3D
12-07  C +4.5k / P +3.1k ｜ Activity HIGH ｜ 6D
12-09  C +3.2k / P +2.0k ｜ Activity HIGH ｜ 8D

📆 12-02 Forward Structure
存量OI: C 55.5k / P 42.2k，今日变化ΔOI: C +35.7k / P +22.0k，平值价格ATM: C $4.82 / P $4.40 ｜ ATM IV 48.1%，净 delta 敞口 1.2M shares
Top ΔOI: C 450 +4,967 ｜ C 420 +4,129 ｜ C 425 +2,517
仓位参考: Max Pain 400 ｜ Call Wall 420（-0.7%，弱）（OI 7.3k） ｜ Put Wall 410（-3.1%，弱）（OI 2.4k）
量化解读： 存量 Call 重｜ATM IV 48.1%｜历史 Rank 36%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,224,534 股

📆 12-04 Forward Structure
存量OI: C 150.1k / P 245.8k，今日变化ΔOI: C +29.5k / P +40.4k，平值价格ATM: C $8.46 / P $7.75 ｜ ATM IV 51.4%，净 delta 敞口 530k shares
Top ΔOI: C 450 +4,202 ｜ C 430 +3,972
仓位参考: Max Pain 385 ｜ Call Wall 400（-5.4%）（OI 13.9k）
量化解读： 存量 Put 重｜ATM IV 51.4%｜历史 Rank 36%（近端代理）｜IV/RV 0.86×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 529,764 股

📆 12-07 Forward Structure
存量OI: C 11.5k / P 9.6k，今日变化ΔOI: C +4.5k / P +3.1k，平值价格ATM: C $9.85 / P $9.00 ｜ ATM IV 43.1%，净 delta 敞口 80k shares
Top ΔOI: C 415 +588 ｜ P 397 +469
仓位参考: Max Pain 398 ｜ Call Wall 450（+6.4%，弱）（OI 0.9k） ｜ Put Wall 400（-5.4%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 43.1%｜历史 Rank 36%（近端代理）｜IV/RV 0.72×（近似）｜净 delta 敞口 正 79,701 股

📆 12-09 Forward Structure
存量OI: C 7.1k / P 3.3k，今日变化ΔOI: C +3.2k / P +2.0k，平值价格ATM: C $11.75 / P $11.50 ｜ ATM IV 44.9%，净 delta 敞口 106k shares
Top ΔOI: C 425 +732 ｜ C 420 +567 ｜ P 385 +306
仓位参考: Max Pain 390 ｜ Call Wall 450（+6.4%，弱）（OI 0.8k） ｜ Put Wall 390（-7.8%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 44.9%｜历史 Rank 36%（近端代理）｜IV/RV 0.75×（近似）｜净 delta 敞口 正 106,421 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/TSLA_morning.json