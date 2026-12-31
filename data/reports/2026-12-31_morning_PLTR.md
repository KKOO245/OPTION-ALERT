# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $724.77 ｜ QQQ $661.39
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
🟡 **近现价集中开仓**: 01-08 217C ΔOI +3,627（距现价 +2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 212.92 → 今开 214.29（+0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 215.20 ｜ 低 211.34

Options: P/C成交量 0.57 | OI比 0.56 | ATM IV 52.6% | Skew 0.9pp | Term 0.87 | ExpMove ±5.2%（近端） | Rank 40%
量化视角： IV 中性（Rank 40%）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜保护溢价薄（Skew 0.9pp）｜存量 Call 偏重（OI比 0.56）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.57×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.56×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（8D）±5.2% ｜ 01-15（15D）±7.3% ｜ 01-22（22D）±8.7% ｜ 01-29（29D）±10.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 116,604,412 | GEX Change vs 上次快照 -14,611,687 | Flip: Primary Flip: 184.26（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 421 / LOW 125 / INVALID 122
结构观察区: Primary Flip 184.26（全链重定价，覆盖 97%）
Call Wall 210（弱结构｜现价高于该位 1.6%）
最近结构参考: Call Wall 210（现价高于该位 1.6%）
量化视角： 正 Gamma（1.17亿，无历史分位）｜正 Gamma 减弱（1461万）｜现价位于 Flip 上方 15.78%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 205（MaxPain，仅结算参考） / 210（Call Wall，弱结构）。
• Gamma 区域：切换参考 184（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 217.5C — Vol 4,670 | 最新价 $3.80 | OI 712→4339 (ΔOI +3627张) | ΔOI/Volume 77.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3627张（+509.4% vs前日OI），连续性待观察（方向未知）
01-08 222.5C — Vol 4,243 | 最新价 $2.17 | OI 420→4009 (ΔOI +3589张) | ΔOI/Volume 84.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3589张（+854.5% vs前日OI），连续性待观察（方向未知）
01-08 210.0P — Vol 3,567 | 最新价 $4.35 | OI 789→2546 (ΔOI +1757张) | ΔOI/Volume 49.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1757张（+222.7% vs前日OI），连续性待观察（方向未知）
12-31 215.0P — Vol 9,558 | 最新价 $3.15 | OI 157→1903 (ΔOI +1746张) | ΔOI/Volume 18.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1746张（+1112.1% vs前日OI），连续性待观察（方向未知）
12-31 210.0P — Vol 19,319 | 最新价 $0.92 | OI 778→2480 (ΔOI +1702张) | ΔOI/Volume 8.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1702张（+218.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,421 张（Put 5,205 / Call 7,216），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 94.2k / P 53.0k，今日成交量: C 28.8k / P 16.4k，平值价格ATM: C $1.46 / P $0.99 ｜ ATM IV 52.6%，预期波动 ±1.1%，Max Pain 205
Top ΔOI: C 210 -3,254 ｜ P 215 +1,746 ｜ P 210 +1,702

📆 Forward Expiration Structure

01-08  C +13.2k / P +6.6k ｜ Activity HIGH ｜ 8D
01-15  C +1.6k / P +3.8k ｜ Activity HIGH ｜ 15D
01-22  C +1.0k / P +0.8k ｜ Activity MEDIUM △ ｜ 22D
01-29  C +2.7k / P +0.8k ｜ Activity MEDIUM △ ｜ 29D

📆 01-08 Forward Structure
存量OI: C 42.5k / P 30.4k，今日变化ΔOI: C +13.2k / P +6.6k，平值价格ATM: C $6.05 / P $5.14 ｜ ATM IV 42.7%，净 delta 敞口 229k shares
Top ΔOI: C 217 +3,627 ｜ C 222 +3,589 ｜ P 210 +1,757
仓位参考: Max Pain 200 ｜ Call Wall 217.5（+2.0%，弱）（OI 4.3k） ｜ Put Wall 200（-6.2%，弱）（OI 2.9k）
量化解读： 存量 Call 重｜ATM IV 42.7%｜历史 Rank 40%（近端代理）｜IV/RV 1.00×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 228,790 股

📆 01-15 Forward Structure
存量OI: C 354.1k / P 435.4k，今日变化ΔOI: C +1.6k / P +3.8k，平值价格ATM: C $8.25 / P $7.39 ｜ ATM IV 44.8%，净 delta 敞口 -226k shares
Top ΔOI: P 210 +1,261 ｜ P 212 +1,093
仓位参考: Max Pain 145 ｜ Call Wall 200（-6.2%，弱）（OI 25.1k）
量化解读： 存量 Put 重｜ATM IV 44.8%｜历史 Rank 40%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 负 225,642 股

01-22（MEDIUM △）Top ΔOI: 210P +172 ｜ 205P +131
01-22（MEDIUM △）仓位参考: Max Pain 180 ｜ Call Wall 205（-3.9%，弱）（OI 3.1k） ｜ Put Wall 200（-6.2%，弱）（OI 0.7k）

01-29（MEDIUM △）Top ΔOI: 250C +677 ｜ 240C +422
01-29（MEDIUM △）仓位参考: Max Pain 165 ｜ Call Wall 225（+5.5%，弱）（OI 1.9k） ｜ Put Wall 195（-8.6%，弱）（OI 0.6k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/PLTR_morning.json