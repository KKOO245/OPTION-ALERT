# 期权晚报 2026-12-24（快照 21:01 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-25 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 98C ΔOI +8,595（距现价 -3.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-31 98C ΔOI +8,595 占该期限总 OI 11.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 101.21 → 收盘 101.72（+0.5%） ｜ 今日高 102.96 ｜ 低 99.06 ｜ 昨收 98.23 → 收盘 101.72（+3.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.36 | OI比 0.55 | ATM IV 60.5% | Skew -0.2pp | Term 1.13 | ExpMove ±6.7%（近端） | Rank 11%
量化视角： IV 历史低位（Rank 11%，期权偏便宜）｜期限结构正常（Term 1.13）｜Put 保护异常便宜（Skew -0.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.55）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.36×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.55×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±6.7% ｜ 01-08（15D）±10.4% ｜ 01-15（22D）±13.4% ｜ 01-22（29D）±15.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 14,522,593 | GEX Change vs 上次快照 -9,880,574 | Flip: Primary Flip: 90.84（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 365 / LOW 149 / INVALID 188
结构观察区: Primary Flip 90.84（全链重定价，覆盖 100%）
最近结构参考: Flip 91（现价高于该位 12.0%）
量化视角： 正 Gamma（1452万，无历史分位）｜正 Gamma 减弱（988万）｜现价位于 Flip 上方 11.97%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 98.0C — Vol 102 | 最新价 $5.50 | OI 201→8796 (ΔOI +8595张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8595张（+4276.1% vs前日OI），连续性待观察（方向未知）
12-31 96.5C — Vol 304 | 最新价 $6.60 | OI 70→6041 (ΔOI +5971张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5971张（+8530.0% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 1,574 | 最新价 $4.32 | OI 1730→7409 (ΔOI +5679张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5679张（+328.3% vs前日OI），连续性待观察（方向未知）
12-31 95.0P — Vol 1,330 | 最新价 $1.04 | OI 336→5369 (ΔOI +5033张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5033张（+1497.9% vs前日OI），连续性待观察（方向未知）
12-31 91.0P — Vol 1,138 | 最新价 $0.45 | OI 542→5391 (ΔOI +4849张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4849张（+894.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 30,127 张（Put 9,882 / Call 20,245），跨 1 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +29.9k / P +12.2k ｜ Activity HIGH ｜ 7D
01-08  C +0.7k / P +1.6k ｜ Activity HIGH ｜ 15D
01-15  C +0.4k / P +0.2k ｜ Activity MEDIUM △ ｜ 22D
01-22  C +0.1k / P +0.1k ｜ Activity MEDIUM △ ｜ 29D

📆 12-31 Forward Structure
存量OI: C 50.0k / P 27.6k，今日变化ΔOI: C +29.9k / P +12.2k，平值价格ATM: C $3.28 / P $3.55 ｜ ATM IV 60.6%，净 delta 敞口 1.7M shares
Top ΔOI: C 98 +8,595 ｜ C 96 +5,971 ｜ C 100 +5,679
仓位参考: Max Pain 95 ｜ Call Wall 98（-3.7%，弱）（OI 8.8k） ｜ Put Wall 95（-6.6%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜ATM IV 60.6%｜历史 Rank 11%（近端代理）｜IV/RV 0.80×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 1,670,228 股

📆 01-08 Forward Structure
存量OI: C 7.5k / P 9.8k，今日变化ΔOI: C +0.7k / P +1.6k，平值价格ATM: C $5.50 / P $5.10 ｜ ATM IV 64.9%，净 delta 敞口 25k shares
Top ΔOI: C 105 +103
仓位参考: Max Pain 95 ｜ Call Wall 95（-6.6%）（OI 1.5k）
量化解读： 存量 Put 重｜ATM IV 64.9%｜历史 Rank 11%（近端代理）｜IV/RV 0.86×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 25,085 股

01-15（MEDIUM △）Top ΔOI: 85P -536 ｜ 98P +223
01-15（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 100（-1.7%，弱）（OI 4.1k） ｜ Put Wall 100（-1.7%，弱）（OI 4.3k）

01-22（MEDIUM △）Top ΔOI: 110C +68
01-22（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 105（+3.2%，弱）（OI 1.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/COIN_evening.json