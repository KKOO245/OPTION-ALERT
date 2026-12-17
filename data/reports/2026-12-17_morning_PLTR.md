# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $716.46 ｜ QQQ $662.96
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.6（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🟡 **事件差分**: 12-18 ATM IV 63.9% vs 12-24 51.6%（差 +12.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-18 192C ΔOI +879（距现价 +1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 182.96 → 今开 186.90（+2.2%） | 较昨收变动（含盘初走势） ｜ 今日高 190.87 ｜ 低 186.75

Options: P/C成交量 0.67 | OI比 0.93 | ATM IV 63.9% | Skew 5.4pp | Term 0.79 | ExpMove ±3.0%（近端） | Rank 64%
量化视角： IV 中性（Rank 64%）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价中性（Skew 5.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.67×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（1D）±3.0% ｜ 12-24（7D）±5.8% ｜ 12-31（14D）±7.9% ｜ 01-08（22D）±9.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 110,478,871 | GEX Change vs 上次快照 35,958,162 | Flip: Primary Flip: 173.80（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 362 / LOW 158 / INVALID 234
结构观察区: Primary Flip 173.80（全链重定价，覆盖 96%）
Call Wall 200（弱结构｜现价低于该位 5.2%）
最近结构参考: Call Wall 200（现价低于该位 5.2%）
量化视角： 正 Gamma（1.10亿，无历史分位）｜正 Gamma 增强（+3596万）｜现价位于 Flip 上方 9.12%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 145（MaxPain，仅结算参考）；上方 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 174（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 170.0P — Vol 8,160 | 最新价 $0.53 | OI 7943→10072 (ΔOI +2129张) | ΔOI/Volume 26.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2129张（+26.8% vs前日OI），连续性待观察（方向未知）
12-18 197.5C — Vol 2,890 | 最新价 $0.26 | OI 10046→11229 (ΔOI +1183张) | ΔOI/Volume 40.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1183张（+11.8% vs前日OI），连续性待观察（方向未知）
12-24 170.0P — Vol 2,488 | 最新价 $1.86 | OI 1426→2409 (ΔOI +983张) | ΔOI/Volume 39.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增983张（+68.9% vs前日OI），连续性待观察（方向未知）
12-24 160.0P — Vol 1,764 | 最新价 $0.62 | OI 1097→1985 (ΔOI +888张) | ΔOI/Volume 50.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增888张（+81.0% vs前日OI），连续性待观察（方向未知）
12-18 192.5C — Vol 3,297 | 最新价 $0.75 | OI 6147→7026 (ΔOI +879张) | ΔOI/Volume 26.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增879张（+14.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 6,062 张（Put 4,000 / Call 2,062），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +2.1k / P +2.8k ｜ Activity HIGH ｜ 1D
12-24  C +3.0k / P +3.7k ｜ Activity HIGH ｜ 7D
12-31  C +1.1k / P +0.9k ｜ Activity HIGH ｜ 14D
01-08  C +0.8k / P +0.3k ｜ Activity HIGH ｜ 22D

📆 12-18 Forward Structure
存量OI: C 324.2k / P 301.9k，今日变化ΔOI: C +2.1k / P +2.8k，平值价格ATM: C $2.74 / P $3.00 ｜ ATM IV 63.9%，净 delta 敞口 -8k shares
Top ΔOI: C 197 +1,183 ｜ C 192 +879
仓位参考: Max Pain 145 ｜ Call Wall 190（+0.2%，弱）（OI 18.7k） ｜ Put Wall 175（-7.7%，弱）（OI 7.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 63.9%｜历史 Rank 64%（近端代理）｜IV/RV 1.46×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 7,591 股

📆 12-24 Forward Structure
存量OI: C 35.4k / P 21.1k，今日变化ΔOI: C +3.0k / P +3.7k，平值价格ATM: C $5.45 / P $5.54 ｜ ATM IV 51.6%，净 delta 敞口 99k shares
Top ΔOI: P 170 +983 ｜ C 190 +549
仓位参考: Max Pain 175 ｜ Call Wall 190（+0.2%，弱）（OI 6.9k） ｜ Put Wall 172.5（-9.0%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 51.6%｜历史 Rank 64%（近端代理）｜IV/RV 1.18×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 99,191 股

📆 12-31 Forward Structure
存量OI: C 19.1k / P 12.5k，今日变化ΔOI: C +1.1k / P +0.9k，平值价格ATM: C $7.55 / P $7.40 ｜ ATM IV 49.9%，净 delta 敞口 30k shares
仓位参考: Max Pain 175 ｜ Call Wall 200（+5.5%，弱）（OI 2.7k） ｜ Put Wall 175（-7.7%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 49.9%｜历史 Rank 64%（近端代理）｜IV/RV 1.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 30,236 股

📆 01-08 Forward Structure
存量OI: C 11.4k / P 4.5k，今日变化ΔOI: C +0.8k / P +0.3k，平值价格ATM: C $9.10 / P $9.30 ｜ ATM IV 49.5%，净 delta 敞口 13k shares
Top ΔOI: C 210 +258 ｜ C 205 +224
仓位参考: Max Pain 175 ｜ Call Wall 180（-5.1%）（OI 2.5k） ｜ Put Wall 180（-5.1%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 49.5%｜历史 Rank 64%（近端代理）｜IV/RV 1.13×（近似）｜净 delta 敞口 正 13,266 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 63.9% vs 12-24 51.6%（差 +12.3pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/PLTR_morning.json