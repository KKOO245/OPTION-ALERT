# 期权晨报 2026-11-30（快照 10:20 ET）

📊 市场环境

SPY $731.27 ｜ QQQ $655.30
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
🟡 **近现价集中开仓**: 12-04 172C ΔOI +8,348（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 172.17 → 今开 173.38（+0.7%） | 较昨收变动（含盘初走势） ｜ 今日高 174.17 ｜ 低 169.91

Options: P/C成交量 0.67 | OI比 0.65 | ATM IV 64.6% | Skew 9.6pp | Term 0.80 | ExpMove ±5.6%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价显著（Skew 9.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.65）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.67×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（4D）±5.6% ｜ 12-11（11D）±8.2% ｜ 12-18（18D）±10.0% ｜ 12-24（24D）±10.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 42,754,185 | GEX Change vs 上次快照 16,919,128 | Flip: Primary Flip: 157.21（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 477 / LOW 144 / INVALID 201
结构观察区: Primary Flip 157.21（全链重定价，覆盖 100%）
Call Wall 170（弱结构｜现价高于该位 0.4%）
最近结构参考: Call Wall 170（现价高于该位 0.4%）
量化视角： 正 Gamma（4275万，无历史分位）｜正 Gamma 增强（+1692万）｜现价位于 Flip 上方 8.61%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 160（MaxPain，仅结算参考） / 170（Call Wall，弱结构）。
• Gamma 区域：切换参考 157（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 172.5C — Vol 9,747 | 最新价 $5.85 | OI 918→9266 (ΔOI +8348张) | ΔOI/Volume 85.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8348张（+909.4% vs前日OI），连续性待观察（方向未知）
12-04 170.0C — Vol 9,908 | 最新价 $6.77 | OI 9299→16333 (ΔOI +7034张) | ΔOI/Volume 71.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7034张（+75.6% vs前日OI），连续性待观察（方向未知）
12-04 177.5C — Vol 6,838 | 最新价 $3.20 | OI 783→6412 (ΔOI +5629张) | ΔOI/Volume 82.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5629张（+718.9% vs前日OI），连续性待观察（方向未知）
12-04 175.0C — Vol 9,577 | 最新价 $4.20 | OI 9441→14694 (ΔOI +5253张) | ΔOI/Volume 54.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5253张（+55.6% vs前日OI），连续性待观察（方向未知）
12-04 180.0C — Vol 5,201 | 最新价 $2.45 | OI 7224→9394 (ΔOI +2170张) | ΔOI/Volume 41.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2170张（+30.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 28,434 张（Put 0 / Call 28,434），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +33.4k / P +8.9k ｜ Activity HIGH ｜ 4D
12-11  C +4.3k / P +3.2k ｜ Activity HIGH ｜ 11D
12-18  C +1.8k / P +1.5k ｜ Activity HIGH ｜ 18D
12-24  C +0.6k / P +0.1k ｜ Activity MEDIUM △ ｜ 24D

📆 12-04 Forward Structure
存量OI: C 87.7k / P 56.9k，今日变化ΔOI: C +33.4k / P +8.9k，平值价格ATM: C $5.30 / P $4.22 ｜ ATM IV 64.6%，净 delta 敞口 1.1M shares
Top ΔOI: C 172 +8,348 ｜ C 170 +7,034 ｜ C 177 +5,629
仓位参考: Max Pain 160 ｜ Call Wall 170（-0.4%，弱）（OI 16.3k） ｜ Put Wall 155（-9.2%，弱）（OI 4.2k）
量化解读： 存量 Call 重｜ATM IV 64.6%｜历史 Rank 74%（近端代理）｜IV/RV 1.10×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,124,942 股

📆 12-11 Forward Structure
存量OI: C 18.2k / P 19.5k，今日变化ΔOI: C +4.3k / P +3.2k，平值价格ATM: C $7.75 / P $6.16 ｜ ATM IV 57.5%，净 delta 敞口 8k shares
Top ΔOI: P 170 +927 ｜ P 172 +721
仓位参考: Max Pain 165 ｜ Call Wall 185（+8.3%，弱）（OI 1.7k） ｜ Put Wall 170（-0.4%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 57.5%｜历史 Rank 74%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 8,024 股

📆 12-18 Forward Structure
存量OI: C 269.3k / P 264.3k，今日变化ΔOI: C +1.8k / P +1.5k，平值价格ATM: C $9.15 / P $7.85 ｜ ATM IV 55.7%，净 delta 敞口 52k shares
Top ΔOI: C 175 +724
仓位参考: Max Pain 140 ｜ Call Wall 185（+8.3%，弱）（OI 16.2k） ｜ Put Wall 160（-6.3%，弱）（OI 18.4k）
量化解读： 存量两侧均衡｜ATM IV 55.7%｜历史 Rank 74%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 51,850 股

12-24（MEDIUM △）仓位参考: Max Pain 160 ｜ Call Wall 180（+5.4%，弱）（OI 0.8k） ｜ Put Wall 155（-9.2%，弱）（OI 0.5k）

📅 事件差分（观察，非因果）: 12-04（4D）ATM IV 64.6% vs 12-11 57.5%（差 +7.0pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/PLTR_morning.json