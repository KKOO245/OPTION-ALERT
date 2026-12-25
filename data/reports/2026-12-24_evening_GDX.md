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
🟡 **近现价集中开仓**: 12-28 78C ΔOI +1,088（距现价 +0.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-28 78C ΔOI +1,088 占该期限总 OI 33.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 77.91 → 收盘 77.72（-0.2%） ｜ 今日高 78.44 ｜ 低 77.28 ｜ 昨收 77.18 → 收盘 77.72（+0.7%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.65 | OI比 0.38 | ATM IV 22.6% | Skew 0.4pp | Term 1.75 | ExpMove ±1.9%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构正常偏陡（Term 1.75）｜保护溢价薄（Skew 0.4pp）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±1.9% ｜ 12-30（6D）±3.5% ｜ 12-31（7D）±4.1% ｜ 01-04（11D）±4.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,026,031 | GEX Change vs 上次快照 -94,321,527 | Flip: Primary Flip: 77.14（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 449 / LOW 151 / INVALID 458
结构观察区: Primary Flip 77.14（全链重定价，覆盖 99%）
Put Wall 74（弱结构｜现价高于该位 5.0%） | Call Wall 80（现价低于该位 2.8%）
最近结构参考: Flip 77（现价高于该位 0.8%）
量化视角： 正 Gamma（703万，无历史分位）｜正 Gamma 减弱（9432万）｜现价位于 Flip 上方 0.75%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构） / 77（MaxPain，仅结算参考）；上方 80（Call Wall）。
• Gamma 区域：切换参考 77（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 77.0C — Vol 27 | 最新价 $1.97 | OI 826→5704 (ΔOI +4878张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4878张（+590.6% vs前日OI），连续性待观察（方向未知）
12-31 79.0C — Vol 9,896 | 最新价 $0.99 | OI 2176→5885 (ΔOI +3709张) | ΔOI/Volume 37.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3709张（+170.4% vs前日OI），连续性待观察（方向未知）
01-15 83.0C — Vol 31 | 最新价 $1.25 | OI 5634→7722 (ΔOI +2088张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2088张（+37.1% vs前日OI），连续性待观察（方向未知）
01-15 65.0P — Vol 31 | 最新价 $0.15 | OI 14119→16109 (ΔOI +1990张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1990张（+14.1% vs前日OI），值得跟踪（方向未知）
01-15 69.0P — Vol 166 | 最新价 $0.43 | OI 18875→20680 (ΔOI +1805张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1805张（+9.6% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,470 张（Put 3,795 / Call 10,675），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-28  C +1.6k / P +0.1k ｜ Activity HIGH ｜ 4D
12-30  C +0.2k / P +0.3k ｜ Activity HIGH ｜ 6D
12-31  C +10.2k / P +0.8k ｜ Activity HIGH ｜ 7D
01-04  C +78 / P +0.1k ｜ Activity HIGH ｜ 11D

📆 12-28 Forward Structure
存量OI: C 2.3k / P 0.9k，今日变化ΔOI: C +1.6k / P +0.1k，平值价格ATM: C $0.58 / P $0.92 ｜ ATM IV 22.6%，净 delta 敞口 57k shares
Top ΔOI: C 78 +1,088 ｜ C 80 +405 ｜ P 77 +74
仓位参考: Max Pain 77 ｜ Call Wall 78（+0.4%）（OI 1.2k） ｜ Put Wall 75（-3.5%）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 22.6%｜历史 Rank 70%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 56,577 股

📆 12-30 Forward Structure
存量OI: C 0.8k / P 0.8k，今日变化ΔOI: C +0.2k / P +0.3k，平值价格ATM: C $1.19 / P $1.50 ｜ ATM IV 32.9%，净 delta 敞口 5k shares
Top ΔOI: P 74 +204 ｜ C 80 +101 ｜ C 78 +55
仓位参考: Max Pain 76 ｜ Call Wall 80（+2.9%，弱）（OI 0.3k） ｜ Put Wall 74（-4.8%，弱）（OI 0.2k）
量化解读： 存量两侧均衡｜ATM IV 32.9%｜历史 Rank 70%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 4,906 股

📆 12-31 Forward Structure
存量OI: C 33.4k / P 28.7k，今日变化ΔOI: C +10.2k / P +0.8k，平值价格ATM: C $1.71 / P $1.46 ｜ ATM IV 36.0%，净 delta 敞口 458k shares
Top ΔOI: C 77 +4,878 ｜ C 79 +3,709
仓位参考: Max Pain 77 ｜ Call Wall 79（+1.6%，弱）（OI 5.9k） ｜ Put Wall 75（-3.5%，弱）（OI 3.5k）
量化解读： 存量两侧均衡｜ATM IV 36.0%｜历史 Rank 70%（近端代理）｜IV/RV 1.02×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 457,584 股

📆 01-04 Forward Structure
存量OI: C 0.2k / P 0.2k，今日变化ΔOI: C +78 / P +0.1k，平值价格ATM: C $1.69 / P $1.70 ｜ ATM IV 31.5%，净 delta 敞口 566 shares
Top ΔOI: P 74 +101 ｜ C 80 +33 ｜ C 83 +20
仓位参考: Max Pain 77 ｜ Call Wall 80（+2.9%）（OI 81） ｜ Put Wall 74（-4.8%）（OI 0.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 31.5%｜历史 Rank 70%（近端代理）｜IV/RV 0.90×（近似）｜净 delta 敞口 正 566 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/GDX_evening.json