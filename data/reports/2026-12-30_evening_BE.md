# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:03） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 215P ΔOI +482（距现价 +2.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 209.68 → 收盘 210.36（+0.3%） ｜ 今日高 218.25 ｜ 低 206.29 ｜ 昨收 208.51 → 收盘 210.36（+0.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.58 | OI比 0.52 | ATM IV 76.5% | Skew 1.3pp | Term 1.02 | ExpMove ±3.2%（近端） | Rank 31%
量化视角： IV 中性（Rank 31%）｜期限结构正常（Term 1.02）｜保护溢价薄（Skew 1.3pp）｜存量 Call 偏重（OI比 0.52）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±3.2% ｜ 01-08（9D）±9.3% ｜ 01-15（16D）±13.1% ｜ 01-22（23D）±15.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 4,944,915 | GEX Change vs 上次快照 -4,527,605 | Flip: Primary Flip: 205.39（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 403 / LOW 140 / INVALID 227
结构观察区: Primary Flip 205.39（全链重定价，覆盖 98%）
Call Wall 220（弱结构｜现价低于该位 4.4%）
最近结构参考: Flip 205（现价高于该位 2.4%）
量化视角： 正 Gamma（494万，无历史分位）｜正 Gamma 减弱（453万）｜现价位于 Flip 上方 2.42%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 205（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 205（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 225.0C — Vol 933 | 最新价 $0.53 | OI 1038→1651 (ΔOI +613张) | ΔOI/Volume 65.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增613张（+59.1% vs前日OI），连续性待观察（方向未知）
12-31 210.0C — Vol 1,634 | 最新价 $4.05 | OI 984→1546 (ΔOI +562张) | ΔOI/Volume 34.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增562张（+57.1% vs前日OI），连续性待观察（方向未知）
12-31 215.0C — Vol 1,494 | 最新价 $2.23 | OI 674→1228 (ΔOI +554张) | ΔOI/Volume 37.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增554张（+82.2% vs前日OI），连续性待观察（方向未知）
12-31 200.0P — Vol 1,062 | 最新价 $1.52 | OI 1259→1788 (ΔOI +529张) | ΔOI/Volume 49.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增529张（+42.0% vs前日OI），连续性待观察（方向未知）
12-31 240.0C — Vol 552 | 最新价 $0.08 | OI 1547→2013 (ΔOI +466张) | ΔOI/Volume 84.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增466张（+30.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,724 张（Put 529 / Call 2,195），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +3.4k / P +1.4k ｜ Activity HIGH ｜ 1D
01-08  C +0.8k / P +1.5k ｜ Activity HIGH ｜ 9D
01-15  C +1.5k / P -0.2k ｜ Activity HIGH ｜ 16D
01-22  C +0.1k / P +79 ｜ Activity MEDIUM △ ｜ 23D

📆 12-31 Forward Structure
存量OI: C 37.8k / P 19.7k，今日变化ΔOI: C +3.4k / P +1.4k，平值价格ATM: C $3.68 / P $3.15 ｜ ATM IV 76.5%，净 delta 敞口 -53k shares
Top ΔOI: C 230 +903 ｜ P 215 +482
仓位参考: Max Pain 205 ｜ Call Wall 230（+9.3%，弱）（OI 4.2k） ｜ Put Wall 200（-4.9%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 76.5%｜历史 Rank 31%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 53,206 股

📆 01-08 Forward Structure
存量OI: C 9.0k / P 7.2k，今日变化ΔOI: C +0.8k / P +1.5k，平值价格ATM: C $10.10 / P $9.56 ｜ ATM IV 74.0%，净 delta 敞口 -5k shares
Top ΔOI: P 200 +177
仓位参考: Max Pain 202 ｜ Call Wall 225（+7.0%，弱）（OI 0.8k） ｜ Put Wall 190（-9.7%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 74.0%｜历史 Rank 31%（近端代理）｜IV/RV 0.95×（近似）｜净 delta 敞口 负 5,088 股

📆 01-15 Forward Structure
存量OI: C 171.2k / P 183.8k，今日变化ΔOI: C +1.5k / P -0.2k，平值价格ATM: C $14.05 / P $13.53 ｜ ATM IV 77.5%，净 delta 敞口 70k shares
Top ΔOI: P 300 -458
仓位参考: Max Pain 170 ｜ Call Wall 200（-4.9%，弱）（OI 8.9k） ｜ Put Wall 200（-4.9%，弱）（OI 4.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 77.5%｜历史 Rank 31%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 70,461 股

01-22（MEDIUM △）Top ΔOI: 200P +33 ｜ 190P +31
01-22（MEDIUM △）仓位参考: Max Pain 200 ｜ Call Wall 220（+4.6%，弱）（OI 0.3k） ｜ Put Wall 190（-9.7%，弱）（OI 0.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/BE_evening.json