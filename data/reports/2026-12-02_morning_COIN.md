# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $738.32 ｜ QQQ $666.26
VIX 18.99 ↓1.4%（5D -32.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 32.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-02

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **事件差分**: 12-04 ATM IV 86.5% vs 12-11 75.2%（差 +11.2pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-04 107P ΔOI +1,948（距现价 -1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 55P ΔOI +1,077 占该期限总 OI 10.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## COIN

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 109.59 → 今开 107.34（-2.1%） | 较昨收变动（含盘初走势） ｜ 今日高 110.99 ｜ 低 106.82

Options: P/C成交量 0.38 | OI比 0.76 | ATM IV 86.5% | Skew 2.8pp | Term 0.83 | ExpMove ±5.4%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构倒挂（Term 0.83，近月 IV 高于远月）｜保护溢价中性（Skew 2.8pp）｜存量 Call 偏重（OI比 0.76）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.38×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±5.4% ｜ 12-11（9D）±9.7% ｜ 12-18（16D）±13.1% ｜ 12-24（22D）±13.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 15,807,602 | GEX Change vs 上次快照 -2,942,210 | Flip: Primary Flip: 100.86（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 406 / LOW 222 / INVALID 298
结构观察区: Primary Flip 100.86（全链重定价，覆盖 100%）
Put Wall 110（弱结构｜现价低于该位 1.0%）
最近结构参考: Put Wall 110（现价低于该位 1.0%）
量化视角： 正 Gamma（1581万，无历史分位）｜正 Gamma 减弱（294万）｜现价位于 Flip 上方 8.01%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 105（MaxPain，仅结算参考）；上方 110（Put Wall，弱结构）。
• Gamma 区域：切换参考 101（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 116.0P — Vol 2,802 | 最新价 $5.80 | OI 33→2820 (ΔOI +2787张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2787张（+8445.5% vs前日OI），连续性待观察（方向未知）
12-11 120.0C — Vol 7,558 | 最新价 $2.00 | OI 341→2557 (ΔOI +2216张) | ΔOI/Volume 29.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2216张（+649.9% vs前日OI），连续性待观察（方向未知）
12-04 107.0P — Vol 2,964 | 最新价 $2.26 | OI 3323→5271 (ΔOI +1948张) | ΔOI/Volume 65.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1948张（+58.6% vs前日OI），连续性待观察（方向未知）
12-11 130.0C — Vol 2,179 | 最新价 $0.62 | OI 518→2286 (ΔOI +1768张) | ΔOI/Volume 81.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1768张（+341.3% vs前日OI），连续性待观察（方向未知）
12-18 150.0C — Vol 2,223 | 最新价 $0.25 | OI 4365→5973 (ΔOI +1608张) | ΔOI/Volume 72.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1608张（+36.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,327 张（Put 4,735 / Call 5,592），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +1.4k / P +6.2k ｜ Activity HIGH ｜ 2D
12-11  C +5.4k / P +1.4k ｜ Activity HIGH ｜ 9D
12-18  C +2.7k / P +2.7k ｜ Activity MEDIUM △ ｜ 16D
12-24  C +0.3k / P +2.1k ｜ Activity HIGH ｜ 22D

📆 12-04 Forward Structure
存量OI: C 67.0k / P 50.6k，今日变化ΔOI: C +1.4k / P +6.2k，平值价格ATM: C $2.79 / P $3.07 ｜ ATM IV 86.5%，净 delta 敞口 -379k shares
Top ΔOI: P 116 +2,787 ｜ P 107 +1,948 ｜ P 105 +735
仓位参考: Max Pain 105 ｜ Call Wall 105（-3.6%，弱）（OI 7.4k） ｜ Put Wall 107（-1.8%，弱）（OI 5.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 86.5%｜历史 Rank 74%（近端代理）｜IV/RV 1.46×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 379,326 股

📆 12-11 Forward Structure
存量OI: C 13.3k / P 10.4k，今日变化ΔOI: C +5.4k / P +1.4k，平值价格ATM: C $5.28 / P $5.23 ｜ ATM IV 75.2%，净 delta 敞口 66k shares
Top ΔOI: C 120 +2,216 ｜ C 130 +1,768
仓位参考: Max Pain 110
量化解读： 存量 Call 重｜ATM IV 75.2%｜历史 Rank 74%（近端代理）｜IV/RV 1.27×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 66,428 股

12-18（MEDIUM △）Top ΔOI: 90P +622
12-18（MEDIUM △）仓位参考: Max Pain 130 ｜ Put Wall 110（+1.0%）（OI 8.1k）

📆 12-24 Forward Structure
存量OI: C 5.6k / P 4.8k，今日变化ΔOI: C +0.3k / P +2.1k，平值价格ATM: C $7.30 / P $7.85 ｜ ATM IV 70.9%，净 delta 敞口 6k shares
仓位参考: Max Pain 105 ｜ Call Wall 110（+1.0%，弱）（OI 0.6k） ｜ Put Wall 105（-3.6%，弱）（OI 0.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 70.9%｜历史 Rank 74%（近端代理）｜IV/RV 1.20×（近似）｜净 delta 敞口 正 5,913 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 86.5% vs 12-11 75.2%（差 +11.2pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/COIN_morning.json