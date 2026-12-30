# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $672.94
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 215P ΔOI +482（距现价 +0.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 208.51 → 今开 209.68（+0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 218.25 ｜ 低 209.48

Options: P/C成交量 0.55 | OI比 0.52 | ATM IV 77.6% | Skew 1.1pp | Term 0.96 | ExpMove ±3.7%（近端） | Rank 32%
量化视角： IV 中性（Rank 32%）｜期限结构正常（Term 0.96）｜保护溢价薄（Skew 1.1pp）｜存量 Call 偏重（OI比 0.52）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±3.7% ｜ 01-08（9D）±9.0% ｜ 01-15（16D）±12.6% ｜ 01-22（23D）±14.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 9,472,520 | GEX Change vs 上次快照 5,449,658 | Flip: Primary Flip: 204.38（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 478 / LOW 138 / INVALID 154
结构观察区: Primary Flip 204.38（全链重定价，覆盖 100%）
Call Wall 220（弱结构｜现价低于该位 2.6%）
最近结构参考: Call Wall 220（现价低于该位 2.6%）
量化视角： 正 Gamma（947万，无历史分位）｜正 Gamma 增强（+545万）｜现价位于 Flip 上方 4.80%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 205（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 204（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 242.5C — Vol 1,138 | 最新价 $0.09 | OI 235→1248 (ΔOI +1013张) | ΔOI/Volume 89.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1013张（+431.1% vs前日OI），连续性待观察（方向未知）
12-31 230.0C — Vol 2,086 | 最新价 $0.25 | OI 3313→4216 (ΔOI +903张) | ΔOI/Volume 43.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增903张（+27.3% vs前日OI），连续性待观察（方向未知）
12-31 215.0P — Vol 1,267 | 最新价 $8.52 | OI 775→1257 (ΔOI +482张) | ΔOI/Volume 38.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增482张（+62.2% vs前日OI），连续性待观察（方向未知）
01-08 180.0P — Vol 452 | 最新价 $1.50 | OI 295→655 (ΔOI +360张) | ΔOI/Volume 79.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增360张（+122.0% vs前日OI），连续性待观察（方向未知）
12-31 222.5C — Vol 972 | 最新价 $0.76 | OI 366→725 (ΔOI +359张) | ΔOI/Volume 36.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增359张（+98.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,117 张（Put 842 / Call 2,275），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +3.4k / P +1.4k ｜ Activity HIGH ｜ 1D
01-08  C +0.8k / P +1.5k ｜ Activity HIGH ｜ 9D
01-15  C +1.5k / P -0.2k ｜ Activity HIGH ｜ 16D
01-22  C +0.1k / P +79 ｜ Activity LOW ｜ 23D

📆 12-31 Forward Structure
存量OI: C 37.8k / P 19.7k，今日变化ΔOI: C +3.4k / P +1.4k，平值价格ATM: C $3.55 / P $4.31 ｜ ATM IV 77.6%，净 delta 敞口 -11k shares
Top ΔOI: C 230 +903 ｜ P 215 +482
仓位参考: Max Pain 205 ｜ Call Wall 230（+7.4%，弱）（OI 4.2k） ｜ Put Wall 200（-6.6%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 77.6%｜历史 Rank 32%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 11,400 股

📆 01-08 Forward Structure
存量OI: C 9.0k / P 7.2k，今日变化ΔOI: C +0.8k / P +1.5k，平值价格ATM: C $10.50 / P $8.80 ｜ ATM IV 70.8%，净 delta 敞口 3k shares
Top ΔOI: P 200 +177
仓位参考: Max Pain 202 ｜ Call Wall 225（+5.0%，弱）（OI 0.8k） ｜ Put Wall 200（-6.6%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 70.8%｜历史 Rank 32%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 正 2,850 股

📆 01-15 Forward Structure
存量OI: C 171.2k / P 183.8k，今日变化ΔOI: C +1.5k / P -0.2k，平值价格ATM: C $13.58 / P $13.45 ｜ ATM IV 75.4%，净 delta 敞口 75k shares
Top ΔOI: P 300 -458
仓位参考: Max Pain 170 ｜ Call Wall 200（-6.6%，弱）（OI 8.9k） ｜ Put Wall 200（-6.6%，弱）（OI 4.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 75.4%｜历史 Rank 32%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 74,581 股

01-22（Activity LOW）仓位参考: Max Pain 200 ｜ Call Wall 220（+2.7%，弱）（OI 0.3k） ｜ Put Wall 195（-9.0%，弱）（OI 0.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/BE_morning.json