# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $672.82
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
🟡 **近现价集中开仓**: 12-31 138P ΔOI +4,459（距现价 -0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 140.11 → 今开 140.39（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 140.48 ｜ 低 136.79

Options: P/C成交量 0.58 | OI比 0.74 | ATM IV 43.8% | Skew 0.6pp | Term 1.58 | ExpMove ±0.0%（近端） | Rank 50%
量化视角： IV 中性（Rank 50%）｜期限结构正常偏陡（Term 1.58）｜保护溢价薄（Skew 0.6pp）｜存量 Call 偏重（OI比 0.74）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.74×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.0% ｜ 01-04（5D）±3.1% ｜ 01-06（7D）±4.8% ｜ 01-08（9D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 196,246,078 | GEX Change vs 上次快照 -42,556,884 | Flip: Primary Flip: 135.86（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 822 / LOW 308 / INVALID 1590
结构观察区: Primary Flip 135.86（全链重定价，覆盖 97%）
最近结构参考: Flip 136（现价高于该位 2.1%）
量化视角： 正 Gamma（1.96亿，无历史分位）｜正 Gamma 减弱（4256万）｜现价位于 Flip 上方 2.08%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 140（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 136（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-30 145.0C — Vol 85,045 | 最新价 $0.11 | OI 10514→24461 (ΔOI +13947张) | ΔOI/Volume 16.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13947张（+132.7% vs前日OI），连续性待观察（方向未知）
12-30 142.0C — Vol 118,483 | 最新价 $0.48 | OI 9436→23159 (ΔOI +13723张) | ΔOI/Volume 11.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13723张（+145.4% vs前日OI），连续性待观察（方向未知）
12-30 143.0C — Vol 101,302 | 最新价 $0.27 | OI 8376→21394 (ΔOI +13018张) | ΔOI/Volume 12.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13018张（+155.4% vs前日OI），连续性待观察（方向未知）
12-30 146.0C — Vol 30,010 | 最新价 $0.07 | OI 2311→14437 (ΔOI +12126张) | ΔOI/Volume 40.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12126张（+524.7% vs前日OI），连续性待观察（方向未知）
12-30 144.0C — Vol 48,305 | 最新价 $0.16 | OI 6535→16958 (ΔOI +10423张) | ΔOI/Volume 21.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10423张（+159.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 63,237 张（Put 0 / Call 63,237），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 195.7k / P 144.9k，今日成交量: C 333.3k / P 192.1k，平值价格ATM: C $0.52 / P $0.81 ｜ ATM IV 43.8%，预期波动 ±1.0%，Max Pain 140
Top ΔOI: C 145 +13,947 ｜ C 142 +13,723 ｜ C 143 +13,018

📆 Forward Expiration Structure

12-31  C +16.1k / P +18.7k ｜ Activity HIGH ｜ 1D
01-04  C +15.0k / P +3.9k ｜ Activity HIGH ｜ 5D
01-06  C +6.7k / P +3.7k ｜ Activity HIGH ｜ 7D
01-08  C +11.5k / P +8.1k ｜ Activity HIGH ｜ 9D

📆 12-31 Forward Structure
存量OI: C 681.5k / P 340.6k，今日变化ΔOI: C +16.1k / P +18.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 40.2%，净 delta 敞口 -96k shares
Top ΔOI: P 138 +4,459 ｜ C 142 +3,814 ｜ P 160 -2,815
仓位参考: Max Pain 136 ｜ Call Wall 145（+4.6%，弱）（OI 65.4k） ｜ Put Wall 125（-9.9%，弱）（OI 26.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 40.2%｜历史 Rank 50%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 95,541 股

📆 01-04 Forward Structure
存量OI: C 53.5k / P 27.2k，今日变化ΔOI: C +15.0k / P +3.9k，平值价格ATM: C $2.02 / P $2.27 ｜ ATM IV 32.4%，净 delta 敞口 148k shares
Top ΔOI: C 149 +5,546 ｜ C 140 +2,556 ｜ C 150 +1,222
仓位参考: Max Pain 137 ｜ Call Wall 140（+1.0%，弱）（OI 7.1k） ｜ Put Wall 130（-6.3%，弱）（OI 3.0k）
量化解读： 存量 Call 重｜ATM IV 32.4%｜历史 Rank 50%（近端代理）｜IV/RV 0.49×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 147,992 股

📆 01-06 Forward Structure
存量OI: C 20.0k / P 10.0k，今日变化ΔOI: C +6.7k / P +3.7k，平值价格ATM: C $3.25 / P $3.40 ｜ ATM IV 42.3%，净 delta 敞口 44k shares
Top ΔOI: C 145 +1,854 ｜ C 150 +910 ｜ C 142 +636
仓位参考: Max Pain 140 ｜ Call Wall 150（+8.2%，弱）（OI 2.7k） ｜ Put Wall 135（-2.7%）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 42.3%｜历史 Rank 50%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 43,561 股

📆 01-08 Forward Structure
存量OI: C 186.0k / P 138.2k，今日变化ΔOI: C +11.5k / P +8.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 44.5%，净 delta 敞口 152k shares
Top ΔOI: C 150 +2,588 ｜ C 155 +1,621
仓位参考: Max Pain 135 ｜ Call Wall 150（+8.2%，弱）（OI 17.1k）
量化解读： 存量 Call 重｜ATM IV 44.5%｜历史 Rank 50%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 正 152,027 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/NVDA_morning.json