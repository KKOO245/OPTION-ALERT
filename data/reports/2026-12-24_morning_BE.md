# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $739.47 ｜ QQQ $682.59
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.1（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 220C ΔOI +970（距现价 +1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 217.51 → 今开 217.54（+0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 220.74 ｜ 低 215.34

Options: P/C成交量 0.33 | OI比 0.88 | ATM IV 88.3% | Skew 2.7pp | Term 0.80 | ExpMove ±6.7%（近端） | Rank 47%
量化视角： IV 中性（Rank 47%）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价中性（Skew 2.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.33×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.88×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（7D）±6.7% ｜ 01-08（15D）±10.8% ｜ 01-15（22D）±13.9% ｜ 01-22（29D）±15.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 12,870,546 | GEX Change vs 上次快照 337,634 | Flip: Primary Flip: 201.41（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 486 / LOW 181 / INVALID 211
结构观察区: Primary Flip 201.41（全链重定价，覆盖 92%）
Call Wall 220（弱结构｜现价低于该位 1.2%）
最近结构参考: Call Wall 220（现价低于该位 1.2%）
量化视角： 正 Gamma（1287万，无历史分位）｜正 Gamma 增强（+34万）｜现价位于 Flip 上方 7.95%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 202（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 201（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 230.0C — Vol 2,099 | 最新价 $3.62 | OI 995→2706 (ΔOI +1711张) | ΔOI/Volume 81.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1711张（+172.0% vs前日OI），连续性待观察（方向未知）
12-31 220.0C — Vol 2,454 | 最新价 $7.00 | OI 1718→2688 (ΔOI +970张) | ΔOI/Volume 39.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增970张（+56.5% vs前日OI），连续性待观察（方向未知）
12-31 240.0C — Vol 1,080 | 最新价 $1.65 | OI 557→1434 (ΔOI +877张) | ΔOI/Volume 81.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增877张（+157.4% vs前日OI），连续性待观察（方向未知）
01-15 180.0P — Vol 1,243 | 最新价 $3.36 | OI 4991→5754 (ΔOI +763张) | ΔOI/Volume 61.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增763张（+15.3% vs前日OI），连续性待观察（方向未知）
12-24 217.5P — Vol 1,143 | 最新价 $3.35 | OI 114→682 (ΔOI +568张) | ΔOI/Volume 49.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增568张（+498.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,889 张（Put 1,331 / Call 3,558），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 27.9k / P 24.7k，今日成交量: C 6.0k / P 2.0k，平值价格ATM: C $1.54 / P $1.49 ｜ ATM IV 88.3%，预期波动 ±1.4%，Max Pain 202
Top ΔOI: P 217 +568 ｜ C 217 +467 ｜ C 220 +437

📆 Forward Expiration Structure

12-31  C +5.1k / P +2.3k ｜ Activity HIGH ｜ 7D
01-08  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 15D
01-15  C +0.4k / P +0.9k ｜ Activity HIGH ｜ 22D
01-22  C +0.4k / P +0.1k ｜ Activity MEDIUM △ ｜ 29D

📆 12-31 Forward Structure
存量OI: C 26.0k / P 12.6k，今日变化ΔOI: C +5.1k / P +2.3k，平值价格ATM: C $7.35 / P $7.28 ｜ ATM IV 59.9%，净 delta 敞口 113k shares
Top ΔOI: C 230 +1,711 ｜ C 220 +970 ｜ C 240 +877
仓位参考: Max Pain 200 ｜ Call Wall 230（+5.8%，弱）（OI 2.7k） ｜ Put Wall 200（-8.0%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 59.9%｜历史 Rank 47%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 112,644 股

📆 01-08 Forward Structure
存量OI: C 6.4k / P 4.4k，今日变化ΔOI: C +0.7k / P +0.2k，平值价格ATM: C $12.00 / P $11.50 ｜ ATM IV 65.8%，净 delta 敞口 11k shares
Top ΔOI: C 230 +109
仓位参考: Max Pain 200 ｜ Call Wall 210（-3.4%，弱）（OI 0.7k） ｜ Put Wall 215（-1.1%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 65.8%｜历史 Rank 47%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 11,381 股

📆 01-15 Forward Structure
存量OI: C 169.1k / P 182.6k，今日变化ΔOI: C +0.4k / P +0.9k，平值价格ATM: C $16.00 / P $14.20 ｜ ATM IV 70.6%，净 delta 敞口 -6k shares
Top ΔOI: P 180 +763 ｜ P 200 -230
仓位参考: Max Pain 170 ｜ Call Wall 200（-8.0%，弱）（OI 8.8k） ｜ Put Wall 200（-8.0%，弱）（OI 4.5k）
量化解读： 存量两侧均衡｜ATM IV 70.6%｜历史 Rank 47%（近端代理）｜IV/RV 0.68×（近似）｜净 delta 敞口 负 5,650 股

01-22（MEDIUM △）Top ΔOI: 220C +65
01-22（MEDIUM △）仓位参考: Max Pain 200 ｜ Call Wall 220（+1.2%，弱）（OI 0.3k） ｜ Put Wall 200（-8.0%，弱）（OI 84）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/BE_morning.json