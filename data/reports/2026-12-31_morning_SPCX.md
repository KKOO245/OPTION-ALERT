# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.58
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
🟡 **近现价集中开仓**: 01-04 152C ΔOI +5,810（距现价 +0.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-04 152C ΔOI +5,810 占该期限总 OI 15.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 151.00 → 今开 151.79（+0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 152.60 ｜ 低 150.71

Options: P/C成交量 1.02 | OI比 0.85 | ATM IV 57.0% | Skew 3.5pp | Term 1.23 | ExpMove ±2.7%（近端） | Rank 49%
量化视角： IV 中性（Rank 49%）｜期限结构正常偏陡（Term 1.23）｜保护溢价中性（Skew 3.5pp）｜存量 Call 偏重（OI比 0.85）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.02×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.85×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 01-04（4D）±2.7% ｜ 01-06（6D）±4.0% ｜ 01-08（8D）±0.0% ｜ 01-11（11D）±5.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 91,672,337 | GEX Change vs 上次快照 46,845,528 | Flip: Primary Flip: 147.22（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 563 / LOW 197 / INVALID 1488
结构观察区: Primary Flip 147.22（全链重定价，覆盖 92%）
Call Wall 155（弱结构｜现价低于该位 2.0%）
最近结构参考: Call Wall 155（现价低于该位 2.0%）
量化视角： 正 Gamma（9167万，无历史分位）｜正 Gamma 增强（+4685万）｜现价位于 Flip 上方 3.20%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 152（MaxPain，仅结算参考） / 155（Call Wall，弱结构）。
• Gamma 区域：切换参考 147（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 95.0P — Vol 11,801 | 最新价 $0.03 | OI 9356→17387 (ΔOI +8031张) | ΔOI/Volume 68.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8031张（+85.8% vs前日OI），连续性待观察（方向未知）
12-31 144.0P — Vol 10,846 | 最新价 $0.09 | OI 2870→10278 (ΔOI +7408张) | ΔOI/Volume 68.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7408张（+258.1% vs前日OI），连续性待观察（方向未知）
01-04 152.5C — Vol 10,504 | 最新价 $1.60 | OI 359→6169 (ΔOI +5810张) | ΔOI/Volume 55.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5810张（+1618.4% vs前日OI），连续性待观察（方向未知）
12-31 152.5C — Vol 46,530 | 最新价 $0.88 | OI 3284→8335 (ΔOI +5051张) | ΔOI/Volume 10.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5051张（+153.8% vs前日OI），连续性待观察（方向未知）
12-31 155.0C — Vol 38,976 | 最新价 $0.30 | OI 17159→21883 (ΔOI +4724张) | ΔOI/Volume 12.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4724张（+27.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 31,024 张（Put 15,439 / Call 15,585），跨 3 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 196.8k / P 166.9k，今日成交量: C 51.4k / P 52.2k，平值价格ATM: C $0.47 / P $0.53 ｜ ATM IV 57.0%，预期波动 ±0.7%，Max Pain 152
Top ΔOI: P 144 +7,408 ｜ C 152 +5,051 ｜ C 155 +4,724

📆 Forward Expiration Structure

01-04  C +13.9k / P +1.5k ｜ Activity HIGH ｜ 4D
01-06  C +2.8k / P +1.5k ｜ Activity HIGH ｜ 6D
01-08  C +9.8k / P +22.0k ｜ Activity HIGH ｜ 8D
01-11  C +1.0k / P +0.8k ｜ Activity HIGH ｜ 11D

📆 01-04 Forward Structure
存量OI: C 29.2k / P 8.8k，今日变化ΔOI: C +13.9k / P +1.5k，平值价格ATM: C $1.62 / P $2.42 ｜ ATM IV 29.8%，净 delta 敞口 430k shares
Top ΔOI: C 152 +5,810 ｜ C 155 +2,827 ｜ C 160 +2,286
仓位参考: Max Pain 152 ｜ Call Wall 160（+5.3%，弱）（OI 6.4k） ｜ Put Wall 155（+2.0%）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 29.8%｜历史 Rank 49%（近端代理）｜IV/RV 1.03×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 430,383 股

📆 01-06 Forward Structure
存量OI: C 9.3k / P 4.6k，今日变化ΔOI: C +2.8k / P +1.5k，平值价格ATM: C $2.83 / P $3.21 ｜ ATM IV 36.3%，净 delta 敞口 67k shares
Top ΔOI: C 155 +674 ｜ C 160 +588 ｜ C 152 +415
仓位参考: Max Pain 152 ｜ Call Wall 160（+5.3%）（OI 3.1k） ｜ Put Wall 152.5（+0.4%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 36.3%｜历史 Rank 49%（近端代理）｜IV/RV 1.26×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 67,215 股

📆 01-08 Forward Structure
存量OI: C 81.8k / P 68.4k，今日变化ΔOI: C +9.8k / P +22.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 40.2%，净 delta 敞口 153k shares
Top ΔOI: P 147 +2,175 ｜ C 157 +2,139
仓位参考: Max Pain 147 ｜ Call Wall 160（+5.3%，弱）（OI 17.5k） ｜ Put Wall 145（-4.6%，弱）（OI 4.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 40.2%｜历史 Rank 49%（近端代理）｜IV/RV 1.40×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 153,028 股

📆 01-11 Forward Structure
存量OI: C 3.8k / P 1.2k，今日变化ΔOI: C +1.0k / P +0.8k，平值价格ATM: C $3.81 / P $4.44 ｜ ATM IV 38.8%，净 delta 敞口 54k shares
Top ΔOI: C 149 +1,020 ｜ C 160 -529 ｜ C 152 +244
仓位参考: Max Pain 149 ｜ Call Wall 160（+5.3%，弱）（OI 1.1k） ｜ Put Wall 139（-8.5%）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 38.8%｜历史 Rank 49%（近端代理）｜IV/RV 1.35×（近似）｜净 delta 敞口 正 53,896 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/SPCX_morning.json