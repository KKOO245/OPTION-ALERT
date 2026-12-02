# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $739.01 ｜ QQQ $664.04
VIX 18.99 ↓1.4%（5D -32.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 33.1（fear）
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
🟡 **近现价集中开仓**: 12-04 139C ΔOI +9,484（距现价 +0.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-11 155C ΔOI -23,576 占该期限总 OI 15.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 137.50 → 今开 135.27（-1.6%） | 较昨收变动（含盘初走势） ｜ 今日高 138.78 ｜ 低 135.27

Options: P/C成交量 0.47 | OI比 0.81 | ATM IV 62.6% | Skew 1.2pp | Term 1.10 | ExpMove ±0.0%（近端） | Rank 58%
量化视角： IV 中性（Rank 58%）｜期限结构正常（Term 1.10）｜保护溢价薄（Skew 1.2pp）｜存量 Call 偏重（OI比 0.81）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.81×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（2D）±0.0% ｜ 12-07（5D）±4.6% ｜ 12-09（7D）±5.9% ｜ 12-11（9D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 91,411,678 | GEX Change vs 上次快照 8,139,967 | Flip: Primary Flip: 131.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 768 / LOW 277 / INVALID 949
结构观察区: Primary Flip 131.73（全链重定价，覆盖 98%）
Call Wall 150（弱结构｜现价低于该位 8.1%）
最近结构参考: Flip 132（现价高于该位 4.7%）
量化视角： 正 Gamma（9141万，无历史分位）｜正 Gamma 增强（+814万）｜现价位于 Flip 上方 4.65%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 137（MaxPain，仅结算参考）；上方 150（Call Wall，弱结构）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 139.0C — Vol 13,146 | 最新价 $2.26 | OI 1068→10552 (ΔOI +9484张) | ΔOI/Volume 72.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9484张（+888.0% vs前日OI），连续性待观察（方向未知）
12-18 10.0P — Vol 9,550 | 最新价 $0.01 | OI 175→9617 (ΔOI +9442张) | ΔOI/Volume 98.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9442张（+5395.4% vs前日OI），连续性待观察（方向未知）
12-02 142.0P — Vol 8,515 | 最新价 $4.30 | OI 90→7520 (ΔOI +7430张) | ΔOI/Volume 87.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7430张（+8255.6% vs前日OI），连续性待观察（方向未知）
12-02 137.0C — Vol 15,507 | 最新价 $1.85 | OI 1647→7220 (ΔOI +5573张) | ΔOI/Volume 35.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5573张（+338.4% vs前日OI），连续性待观察（方向未知）
12-24 125.0P — Vol 4,287 | 最新价 $2.75 | OI 1014→4444 (ΔOI +3430张) | ΔOI/Volume 80.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3430张（+338.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 35,359 张（Put 20,302 / Call 15,057），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $4M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 58.9k / P 47.8k，今日成交量: C 44.5k / P 20.9k，平值价格ATM: C $0.84 / P $1.02 ｜ ATM IV 62.6%，预期波动 ±1.3%，Max Pain 137
Top ΔOI: P 142 +7,430 ｜ C 137 +5,573 ｜ P 138 +3,036

📆 Forward Expiration Structure

12-04  C +21.8k / P +10.9k ｜ Activity MEDIUM △ ｜ 2D
12-07  C +5.8k / P +3.2k ｜ Activity HIGH ｜ 5D
12-09  C +2.8k / P +3.1k ｜ Activity HIGH ｜ 7D
12-11  C -15.7k / P +4.4k ｜ Activity MEDIUM △ ｜ 9D

📆 12-04 Forward Structure
存量OI: C 224.0k / P 144.8k，今日变化ΔOI: C +21.8k / P +10.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 23.1%，净 delta 敞口 593k shares
Top ΔOI: C 139 +9,484 ｜ C 144 +2,884 ｜ C 140 +2,380
仓位参考: Max Pain 135 ｜ Call Wall 150（+8.8%）（OI 37.1k） ｜ Put Wall 140（+1.6%，弱）（OI 12.4k）
量化解读： 存量 Call 重｜ATM IV 23.1%｜历史 Rank 58%（近端代理）｜IV/RV 0.53×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 592,671 股

📆 12-07 Forward Structure
存量OI: C 18.5k / P 9.5k，今日变化ΔOI: C +5.8k / P +3.2k，平值价格ATM: C $3.09 / P $3.25 ｜ ATM IV 48.0%，净 delta 敞口 176k shares
Top ΔOI: C 140 +1,326 ｜ P 130 +1,203 ｜ C 135 +987
仓位参考: Max Pain 130 ｜ Call Wall 145（+5.2%）（OI 4.9k） ｜ Put Wall 125（-9.3%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 48.0%｜历史 Rank 58%（近端代理）｜IV/RV 1.10×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 176,181 股

📆 12-09 Forward Structure
存量OI: C 7.8k / P 5.5k，今日变化ΔOI: C +2.8k / P +3.1k，平值价格ATM: C $4.00 / P $4.15 ｜ ATM IV 52.1%，净 delta 敞口 42k shares
Top ΔOI: P 124 +884 ｜ C 138 +661 ｜ C 140 +485
仓位参考: Max Pain 131 ｜ Call Wall 140（+1.6%，弱）（OI 0.8k） ｜ Put Wall 135（-2.1%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 52.1%｜历史 Rank 58%（近端代理）｜IV/RV 1.19×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 42,081 股

12-11（MEDIUM △）Top ΔOI: 155C -23,576 ｜ 140C +1,151
12-11（MEDIUM △）仓位参考: Max Pain 131 ｜ Call Wall 145（+5.2%，弱）（OI 12.2k） ｜ Put Wall 140（+1.6%，弱）（OI 3.9k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/SPCX_morning.json