# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 78C ΔOI +1,088（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-28 78C ΔOI +1,088 占该期限总 OI 33.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 77.18 → 今开 77.91（+1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 78.44 ｜ 低 77.28

Options: P/C成交量 0.35 | OI比 0.13 | ATM IV 43.2% | Skew 2.5pp | Term 0.93 | ExpMove ±2.1%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构正常（Term 0.93）｜保护溢价中性（Skew 2.5pp）｜存量 Call 偏重（OI比 0.13）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.35×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.13×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±2.1% ｜ 12-30（6D）±3.4% ｜ 12-31（7D）±4.1% ｜ 01-04（11D）±5.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 101,347,558 | GEX Change vs 上次快照 37,572,232 | Flip: Primary Flip: 75.14（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 454 / LOW 207 / INVALID 535
结构观察区: Primary Flip 75.14（全链重定价，覆盖 95%）
Put Wall 74（弱结构｜现价高于该位 5.6%） | Call Wall 80（现价低于该位 2.3%）
最近结构参考: Call Wall 80（现价低于该位 2.3%）
量化视角： 正 Gamma（1.01亿，无历史分位）｜正 Gamma 增强（+3757万）｜现价位于 Flip 上方 4.02%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构） / 76（MaxPain，仅结算参考）；上方 80（Call Wall）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 77.0C — Vol 5,165 | 最新价 $1.91 | OI 826→5704 (ΔOI +4878张) | ΔOI/Volume 94.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4878张（+590.6% vs前日OI），连续性待观察（方向未知）
12-31 79.0C — Vol 5,227 | 最新价 $1.07 | OI 2176→5885 (ΔOI +3709张) | ΔOI/Volume 71.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3709张（+170.4% vs前日OI），连续性待观察（方向未知）
12-24 75.0P — Vol 2,656 | 最新价 $0.13 | OI 1240→3452 (ΔOI +2212张) | ΔOI/Volume 83.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2212张（+178.4% vs前日OI），连续性待观察（方向未知）
01-15 83.0C — Vol 2,191 | 最新价 $1.25 | OI 5634→7722 (ΔOI +2088张) | ΔOI/Volume 95.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2088张（+37.1% vs前日OI），连续性待观察（方向未知）
12-24 79.0C — Vol 2,324 | 最新价 $0.08 | OI 474→2487 (ΔOI +2013张) | ΔOI/Volume 86.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2013张（+424.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,900 张（Put 2,212 / Call 12,688），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 93.3k / P 11.7k，今日成交量: C 2.2k / P 0.8k，平值价格ATM: C $0.35 / P $0.20 ｜ ATM IV 43.2%，预期波动 ±0.7%，Max Pain 76
Top ΔOI: P 80 -2,339 ｜ P 75 +2,212 ｜ C 79 +2,013

📆 Forward Expiration Structure

12-28  C +1.6k / P +0.1k ｜ Activity HIGH ｜ 4D
12-30  C +0.2k / P +0.3k ｜ Activity MEDIUM △ ｜ 6D
12-31  C +10.2k / P +0.8k ｜ Activity HIGH ｜ 7D
01-04  C +78 / P +0.1k ｜ Activity MEDIUM △ ｜ 11D

📆 12-28 Forward Structure
存量OI: C 2.3k / P 0.9k，今日变化ΔOI: C +1.6k / P +0.1k，平值价格ATM: C $0.84 / P $0.82 ｜ ATM IV 24.9%，净 delta 敞口 70k shares
Top ΔOI: C 78 +1,088 ｜ C 80 +405 ｜ P 77 +74
仓位参考: Max Pain 77 ｜ Call Wall 78（-0.2%）（OI 1.2k） ｜ Put Wall 75（-4.0%）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 24.9%｜历史 Rank 62%（近端代理）｜IV/RV 0.71×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 70,071 股

12-30（MEDIUM △）Top ΔOI: 74P +204 ｜ 80C +101
12-30（MEDIUM △）仓位参考: Max Pain 76 ｜ Call Wall 80（+2.4%，弱）（OI 0.3k） ｜ Put Wall 74（-5.3%，弱）（OI 0.2k）

📆 12-31 Forward Structure
存量OI: C 33.4k / P 28.7k，今日变化ΔOI: C +10.2k / P +0.8k，平值价格ATM: C $1.70 / P $1.49 ｜ ATM IV 35.5%，净 delta 敞口 502k shares
Top ΔOI: C 77 +4,878 ｜ C 79 +3,709
仓位参考: Max Pain 77 ｜ Call Wall 79（+1.1%，弱）（OI 5.9k） ｜ Put Wall 75（-4.0%，弱）（OI 3.5k）
量化解读： 存量两侧均衡｜ATM IV 35.5%｜历史 Rank 62%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 502,073 股

01-04（MEDIUM △）Top ΔOI: 74P +101 ｜ 80C +33
01-04（MEDIUM △）仓位参考: Max Pain 77 ｜ Call Wall 80（+2.4%）（OI 81） ｜ Put Wall 74（-5.3%）（OI 0.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/GDX_morning.json