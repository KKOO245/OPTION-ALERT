# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $724.77 ｜ QQQ $661.44
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-31 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 01-08 88P ΔOI +3,875（距现价 +2.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 85.55 → 今开 85.03（-0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 86.57 ｜ 低 84.79

Options: P/C成交量 0.33 | OI比 0.64 | ATM IV 91.5% | Skew -1.4pp | Term 0.97 | ExpMove ±10.0%（近端） | Rank 42%
量化视角： IV 中性（Rank 42%）｜期限结构正常（Term 0.97）｜Put 保护异常便宜（Skew -1.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.64）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.33×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.64×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（8D）±10.0% ｜ 01-15（15D）±13.9% ｜ 01-22（22D）±16.1% ｜ 01-29（29D）±19.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 11,380,124 | GEX Change vs 上次快照 10,709,849 | Flip: Primary Flip: 84.17（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 443 / LOW 433 / INVALID 394
结构观察区: Primary Flip 84.17（全链重定价，覆盖 94%）
最近结构参考: Flip 84（现价高于该位 2.1%）
量化视角： 正 Gamma（1138万，无历史分位）｜正 Gamma 增强（+1071万）｜现价位于 Flip 上方 2.10%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 87（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 84（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 88.0P — Vol 6,789 | 最新价 $5.70 | OI 294→4169 (ΔOI +3875张) | ΔOI/Volume 57.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3875张（+1318.0% vs前日OI），连续性待观察（方向未知）
01-08 55.0P — Vol 2,022 | 最新价 $0.02 | OI 255→2565 (ΔOI +2310张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2310张（+905.9% vs前日OI），连续性待观察（方向未知）
12-31 90.0P — Vol 3,557 | 最新价 $4.73 | OI 2452→4260 (ΔOI +1808张) | ΔOI/Volume 50.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1808张（+73.7% vs前日OI），连续性待观察（方向未知）
01-08 90.0C — Vol 3,776 | 最新价 $2.71 | OI 3228→4753 (ΔOI +1525张) | ΔOI/Volume 40.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1525张（+47.2% vs前日OI），连续性待观察（方向未知）
01-08 65.0P — Vol 1,334 | 最新价 $0.11 | OI 2590→3751 (ΔOI +1161张) | ΔOI/Volume 87.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1161张（+44.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,679 张（Put 9,154 / Call 1,525），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 142.0k / P 91.3k，今日成交量: C 13.8k / P 4.5k，平值价格ATM: C $0.82 / P $0.90 ｜ ATM IV 91.5%，预期波动 ±2.0%，Max Pain 87
Top ΔOI: P 90 +1,808 ｜ C 90 -1,565 ｜ C 89 +914

📆 Forward Expiration Structure

01-08  C +6.5k / P +11.3k ｜ Activity HIGH ｜ 8D
01-15  C +0.2k / P -14.2k ｜ Activity MEDIUM △ ｜ 15D
01-22  C +0.5k / P +0.3k ｜ Activity LOW ｜ 22D
01-29  C +2.8k / P +1.7k ｜ Activity HIGH ｜ 29D

📆 01-08 Forward Structure
存量OI: C 46.5k / P 38.6k，今日变化ΔOI: C +6.5k / P +11.3k，平值价格ATM: C $4.30 / P $4.32 ｜ ATM IV 82.8%，净 delta 敞口 -134k shares
Top ΔOI: P 88 +3,875 ｜ C 90 +1,525
仓位参考: Max Pain 88 ｜ Call Wall 90（+4.7%，弱）（OI 4.8k） ｜ Put Wall 80（-6.9%，弱）（OI 4.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 82.8%｜历史 Rank 42%（近端代理）｜IV/RV 1.02×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 133,540 股

01-15（MEDIUM △）Top ΔOI: 131P -3,119 ｜ 137P -1,950
01-15（MEDIUM △）仓位参考: Max Pain 90 ｜ Call Wall 88.75（+3.3%，弱）（OI 22.8k） ｜ Put Wall 87.5（+1.8%，弱）（OI 23.1k）

01-22（Activity LOW）仓位参考: Max Pain 90 ｜ Call Wall 90（+4.7%，弱）（OI 1.5k） ｜ Put Wall 85（-1.1%，弱）（OI 0.8k）

📆 01-29 Forward Structure
存量OI: C 12.8k / P 10.2k，今日变化ΔOI: C +2.8k / P +1.7k，平值价格ATM: C $8.95 / P $7.80 ｜ ATM IV 89.1%，净 delta 敞口 41k shares
Top ΔOI: C 95 +922 ｜ C 90 +731 ｜ C 100 +526
仓位参考: Max Pain 90 ｜ Call Wall 90（+4.7%，弱）（OI 1.7k） ｜ Put Wall 80（-6.9%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 89.1%｜历史 Rank 42%（近端代理）｜IV/RV 1.10×（近似）｜净 delta 敞口 正 41,440 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/SNDK_morning.json