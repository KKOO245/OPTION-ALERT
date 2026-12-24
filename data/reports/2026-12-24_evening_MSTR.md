# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 66C ΔOI +11,385（距现价 +0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 63.83 → 收盘 65.90（+3.2%） ｜ 今日高 66.32 ｜ 低 62.51 ｜ 昨收 61.41 → 收盘 65.90（+7.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.13 | OI比 0.57 | ATM IV 75.2% | Skew -9.5pp | Term 1.14 | ExpMove ±8.5%（近端） | Rank 36%
量化视角： IV 中性（Rank 36%）｜期限结构正常（Term 1.14）｜Put 保护异常便宜（Skew -9.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.13×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±8.5% ｜ 01-08（15D）±13.8% ｜ 01-15（22D）±17.1% ｜ 01-22（29D）±19.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 36,479,687 | GEX Change vs 上次快照 -17,945,287 | Flip: Primary Flip: 58.08（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 84%（带内） ｜ IV 有效性: VALID 438 / LOW 172 / INVALID 382
结构观察区: Primary Flip 58.08（全链重定价，覆盖 84%）
Call Wall 60（弱结构｜现价高于该位 9.8%）
最近结构参考: Call Wall 60（现价高于该位 9.8%）
量化视角： 正 Gamma（3648万，无历史分位）｜正 Gamma 减弱（1795万）｜现价位于 Flip 上方 13.47%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 57（MaxPain，仅结算参考） / 60（Call Wall，弱结构）。
• Gamma 区域：切换参考 58（全链重定价，覆盖 84%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 61.0C — Vol 3,454 | 最新价 $3.25 | OI 367→10481 (ΔOI +10114张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10114张（+2755.9% vs前日OI），连续性待观察（方向未知）
12-31 54.0P — Vol 5,565 | 最新价 $0.62 | OI 320→6465 (ΔOI +6145张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6145张（+1920.3% vs前日OI），连续性待观察（方向未知）
01-15 70.0C — Vol 1,723 | 最新价 $2.47 | OI 8930→14612 (ΔOI +5682张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5682张（+63.6% vs前日OI），连续性待观察（方向未知）
12-31 64.0C — Vol 837 | 最新价 $1.86 | OI 164→5102 (ΔOI +4938张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4938张（+3011.0% vs前日OI），连续性待观察（方向未知）
01-15 45.0P — Vol 1,374 | 最新价 $0.78 | OI 16266→21073 (ΔOI +4807张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4807张（+29.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 31,686 张（Put 10,952 / Call 20,734），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +58.9k / P +37.6k ｜ Activity HIGH ｜ 7D
01-08  C +1.4k / P +5.7k ｜ Activity HIGH ｜ 15D
01-15  C +7.0k / P +2.2k ｜ Activity HIGH ｜ 22D
01-22  C +1.0k / P +2.0k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 136.0k / P 176.2k，今日变化ΔOI: C +58.9k / P +37.6k，平值价格ATM: C $2.80 / P $2.82 ｜ ATM IV 77.4%，净 delta 敞口 3.2M shares
Top ΔOI: C 66 +11,385 ｜ C 62 +9,646 ｜ C 66 +7,484
仓位参考: Max Pain 61 ｜ Call Wall 65（-1.4%）（OI 20.5k） ｜ Put Wall 60（-9.0%，弱）（OI 7.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 77.4%｜历史 Rank 36%（近端代理）｜IV/RV 0.83×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 3,219,010 股

📆 01-08 Forward Structure
存量OI: C 23.7k / P 55.8k，今日变化ΔOI: C +1.4k / P +5.7k，平值价格ATM: C $4.50 / P $4.60 ｜ ATM IV 82.4%，净 delta 敞口 3k shares
Top ΔOI: P 56 +1,276 ｜ P 60 +681
仓位参考: Max Pain 65 ｜ Call Wall 65（-1.4%）（OI 6.4k） ｜ Put Wall 60（-9.0%，弱）（OI 2.8k）
量化解读： 存量 Put 重｜ATM IV 82.4%｜历史 Rank 36%（近端代理）｜IV/RV 0.88×（近似）｜净 delta 敞口 正 2,562 股

📆 01-15 Forward Structure
存量OI: C 469.3k / P 251.3k，今日变化ΔOI: C +7.0k / P +2.2k，平值价格ATM: C $5.65 / P $5.60 ｜ ATM IV 85.6%，净 delta 敞口 183k shares
Top ΔOI: P 59 +1,445 ｜ P 50 -1,089
仓位参考: Max Pain 75 ｜ Call Wall 70（+6.2%，弱）（OI 14.6k） ｜ Put Wall 60（-9.0%，弱）（OI 11.5k）
量化解读： 存量 Call 重｜ATM IV 85.6%｜历史 Rank 36%（近端代理）｜IV/RV 0.91×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 182,978 股

📆 01-22 Forward Structure
存量OI: C 29.4k / P 24.8k，今日变化ΔOI: C +1.0k / P +2.0k，平值价格ATM: C $6.75 / P $5.78 ｜ ATM IV 85.5%，净 delta 敞口 -6k shares
Top ΔOI: P 50 +561
仓位参考: Max Pain 70 ｜ Put Wall 60（-9.0%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 85.5%｜历史 Rank 36%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 负 5,649 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/MSTR_evening.json