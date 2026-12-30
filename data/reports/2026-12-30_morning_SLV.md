# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $673.00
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
🟡 **近现价集中开仓**: 12-31 37C ΔOI +698（距现价 +0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-04 37C ΔOI +1,040 占该期限总 OI 10.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 37.08 → 今开 37.09（+0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 37.29 ｜ 低 36.99

Options: P/C成交量 0.64 | OI比 0.58 | ATM IV 37.4% | Skew 0.2pp | Term 1.15 | ExpMove ±0.0%（近端） | Rank 57%
量化视角： IV 中性（Rank 57%）｜期限结构正常（Term 1.15）｜保护溢价薄（Skew 0.2pp）｜存量 Call 偏重（OI比 0.58）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.64×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.58×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.0% ｜ 01-04（5D）±3.1% ｜ 01-06（7D）±4.4% ｜ 01-08（9D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 11,410,994 | GEX Change vs 上次快照 7,469,922 | Flip: Primary Flip: 36.92（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 673 / LOW 355 / INVALID 868
结构观察区: Primary Flip 36.92（全链重定价，覆盖 96%）
最近结构参考: Flip 37（现价高于该位 0.7%）
量化视角： 正 Gamma（1141万，无历史分位）｜正 Gamma 增强（+747万）｜现价位于 Flip 上方 0.72%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 36.0P — Vol 1,837 | 最新价 $0.61 | OI 2843→3915 (ΔOI +1072张) | ΔOI/Volume 58.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1072张（+37.7% vs前日OI），连续性待观察（方向未知）
01-04 37.5C — Vol 2,377 | 最新价 $0.51 | OI 270→1310 (ΔOI +1040张) | ΔOI/Volume 43.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1040张（+385.2% vs前日OI），连续性待观察（方向未知）
12-30 36.5P — Vol 1,649 | 最新价 $0.12 | OI 716→1640 (ΔOI +924张) | ΔOI/Volume 56.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增924张（+129.1% vs前日OI），连续性待观察（方向未知）
12-30 37.0P — Vol 2,975 | 最新价 $0.30 | OI 1173→2048 (ΔOI +875张) | ΔOI/Volume 29.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增875张（+74.6% vs前日OI），连续性待观察（方向未知）
12-30 37.5C — Vol 2,599 | 最新价 $0.17 | OI 517→1266 (ΔOI +749张) | ΔOI/Volume 28.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增749张（+144.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,660 张（Put 2,871 / Call 1,789），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 17.2k / P 9.9k，今日成交量: C 4.2k / P 2.7k，平值价格ATM: C $0.26 / P $0.08 ｜ ATM IV 37.4%，预期波动 ±0.9%，Max Pain 38
Top ΔOI: P 36 +924 ｜ P 37 +875 ｜ C 37 +749

📆 Forward Expiration Structure

12-31  C +1.6k / P -1.1k ｜ Activity HIGH ｜ 1D
01-04  C +2.1k / P +1.3k ｜ Activity HIGH ｜ 5D
01-06  C +1.3k / P +0.4k ｜ Activity HIGH ｜ 7D
01-08  C +1.1k / P +1.6k ｜ Activity HIGH ｜ 9D

📆 12-31 Forward Structure
存量OI: C 376.7k / P 43.9k，今日变化ΔOI: C +1.6k / P -1.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 41.4%，净 delta 敞口 240k shares
Top ΔOI: P 42 -1,344 ｜ C 40 -753 ｜ C 37 +698
仓位参考: Max Pain 38 ｜ Call Wall 39（+4.9%，弱）（OI 7.6k） ｜ Put Wall 37（-0.5%，弱）（OI 6.7k）
量化解读： 存量 Call 重｜ATM IV 41.4%｜历史 Rank 57%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 239,500 股

📆 01-04 Forward Structure
存量OI: C 6.5k / P 3.2k，今日变化ΔOI: C +2.1k / P +1.3k，平值价格ATM: C $0.69 / P $0.47 ｜ ATM IV 32.4%，净 delta 敞口 20k shares
Top ΔOI: C 37 +1,040 ｜ C 40 +280 ｜ P 37 +225
仓位参考: Max Pain 38 ｜ Call Wall 37.5（+0.9%，弱）（OI 1.3k） ｜ Put Wall 37（-0.5%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 32.4%｜历史 Rank 57%（近端代理）｜IV/RV 0.84×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 20,223 股

📆 01-06 Forward Structure
存量OI: C 2.8k / P 1.9k，今日变化ΔOI: C +1.3k / P +0.4k，平值价格ATM: C $0.93 / P $0.72 ｜ ATM IV 38.8%，净 delta 敞口 23k shares
Top ΔOI: C 39 +545 ｜ C 38 +343 ｜ C 39 +107
仓位参考: Max Pain 37 ｜ Call Wall 39（+4.9%）（OI 0.9k） ｜ Put Wall 37（-0.5%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 38.8%｜历史 Rank 57%（近端代理）｜IV/RV 1.00×（近似）｜净 delta 敞口 正 22,606 股

📆 01-08 Forward Structure
存量OI: C 54.8k / P 34.6k，今日变化ΔOI: C +1.1k / P +1.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 40.4%，净 delta 敞口 -13k shares
Top ΔOI: P 36 +1,072 ｜ C 40 -957 ｜ C 37 +538
仓位参考: Max Pain 38 ｜ Call Wall 40（+7.6%，弱）（OI 4.4k） ｜ Put Wall 36（-3.2%，弱）（OI 3.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 40.4%｜历史 Rank 57%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 负 12,758 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/SLV_morning.json