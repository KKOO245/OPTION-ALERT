# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $739.52 ｜ QQQ $682.47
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
🟡 **近现价集中开仓**: 12-28 39C ΔOI +1,946（距现价 +1.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 37.86 → 今开 38.27（+1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 38.67 ｜ 低 38.17

Options: P/C成交量 0.22 | OI比 0.38 | ATM IV 46.9% | Skew 1.4pp | Term 0.90 | ExpMove ±2.2%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构倒挂（Term 0.90，近月 IV 高于远月）｜保护溢价薄（Skew 1.4pp）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.22×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±2.2% ｜ 12-30（6D）±3.9% ｜ 12-31（7D）±4.2% ｜ 01-04（11D）±5.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 78,464,969 | GEX Change vs 上次快照 44,798,775 | Flip: Primary Flip: 36.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 765 / LOW 337 / INVALID 718
结构观察区: Primary Flip 36.67（全链重定价，覆盖 95%）
Put Wall 35（弱结构｜现价高于该位 10.0%）
最近结构参考: Flip 37（现价高于该位 5.0%）
量化视角： 正 Gamma（7846万，无历史分位）｜正 Gamma 增强（+4480万）｜现价位于 Flip 上方 5.03%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构） / 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 41.5C — Vol 5,770 | 最新价 $0.13 | OI 213→6243 (ΔOI +6030张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6030张（+2831.0% vs前日OI），连续性待观察（方向未知）
12-31 41.0C — Vol 4,892 | 最新价 $0.16 | OI 2012→6643 (ΔOI +4631张) | ΔOI/Volume 94.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4631张（+230.2% vs前日OI），连续性待观察（方向未知）
12-28 39.0C — Vol 2,897 | 最新价 $0.23 | OI 478→2424 (ΔOI +1946张) | ΔOI/Volume 67.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1946张（+407.1% vs前日OI），连续性待观察（方向未知）
12-24 38.5C — Vol 3,725 | 最新价 $0.15 | OI 1912→3732 (ΔOI +1820张) | ΔOI/Volume 48.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1820张（+95.2% vs前日OI），连续性待观察（方向未知）
12-24 38.0C — Vol 5,079 | 最新价 $0.31 | OI 1959→3499 (ΔOI +1540张) | ΔOI/Volume 30.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1540张（+78.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 15,967 张（Put 0 / Call 15,967），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 72.7k / P 27.7k，今日成交量: C 6.8k / P 1.5k，平值价格ATM: C $0.15 / P $0.14 ｜ ATM IV 46.9%，预期波动 ±0.7%，Max Pain 38
Top ΔOI: C 38 +1,820 ｜ C 38 +1,540 ｜ C 40 -1,137

📆 Forward Expiration Structure

12-28  C +5.3k / P +2.5k ｜ Activity HIGH ｜ 4D
12-30  C +2.0k / P +1.9k ｜ Activity HIGH ｜ 6D
12-31  C +14.2k / P -10.5k ｜ Activity MEDIUM △ ｜ 7D
01-04  C +0.4k / P +0.4k ｜ Activity HIGH ｜ 11D

📆 12-28 Forward Structure
存量OI: C 16.1k / P 11.8k，今日变化ΔOI: C +5.3k / P +2.5k，平值价格ATM: C $0.43 / P $0.42 ｜ ATM IV 25.4%，净 delta 敞口 149k shares
Top ΔOI: C 39 +1,946 ｜ P 36 +815
仓位参考: Max Pain 38 ｜ Call Wall 39（+1.3%，弱）（OI 2.4k） ｜ Put Wall 37（-3.9%）（OI 5.2k）
量化解读： 存量 Call 重｜ATM IV 25.4%｜历史 Rank 74%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 149,066 股

📆 12-30 Forward Structure
存量OI: C 5.0k / P 4.5k，今日变化ΔOI: C +2.0k / P +1.9k，平值价格ATM: C $0.72 / P $0.79 ｜ ATM IV 35.1%，净 delta 敞口 54k shares
Top ΔOI: P 37 +363
仓位参考: Max Pain 38 ｜ Call Wall 40（+3.9%）（OI 1.3k） ｜ Put Wall 37（-3.9%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜ATM IV 35.1%｜历史 Rank 74%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 54,421 股

12-31（MEDIUM △）Top ΔOI: 47P -6,425 ｜ 41C +6,030
12-31（MEDIUM △）仓位参考: Max Pain 39 ｜ Call Wall 42（+9.0%，弱）（OI 8.1k） ｜ Put Wall 35（-9.1%，弱）（OI 5.4k）

📆 01-04 Forward Structure
存量OI: C 2.3k / P 0.9k，今日变化ΔOI: C +0.4k / P +0.4k，平值价格ATM: C $0.96 / P $1.04 ｜ ATM IV 34.8%，净 delta 敞口 7k shares
Top ΔOI: C 40 +93 ｜ P 36 +74 ｜ C 37 +74
仓位参考: Max Pain 38 ｜ Call Wall 39（+1.3%）（OI 0.8k） ｜ Put Wall 36.5（-5.2%，弱）（OI 75）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 34.8%｜历史 Rank 74%（近端代理）｜IV/RV 0.83×（近似）｜净 delta 敞口 正 6,692 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/SLV_morning.json