# 期权晚报 2026-12-11（快照 21:00 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-12 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-14 360C ΔOI +1,155（距现价 +3.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 345.82 → 收盘 349.17（+1.0%） ｜ 今日高 352.95 ｜ 低 343.60 ｜ 昨收 347.87 → 收盘 349.17（+0.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.68 | OI比 0.39 | ATM IV 37.1% | Skew 2.8pp | Term 1.44 | ExpMove ±2.7%（近端） | Rank 8%
量化视角： IV 历史低位（Rank 8%，期权偏便宜）｜期限结构正常偏陡（Term 1.44）｜保护溢价中性（Skew 2.8pp）｜存量 Call 偏重（OI比 0.39）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.68×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.39×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-14（3D）±2.7% ｜ 12-16（5D）±4.5% ｜ 12-18（7D）±0.0% ｜ 12-21（10D）±6.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -12,248,720 | GEX Change vs 上次快照 18,832,435 | Flip: Primary Flip: 352.98（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 1104 / LOW 329 / INVALID 1209
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 352.98（全链重定价，覆盖 98%）
最近结构参考: Flip 353（现价低于该位 1.1%）
量化视角： 负 Gamma（1225万，无历史分位）｜负 Gamma 缓解（+1883万）｜现价位于 Flip 下方 1.08%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 355（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 353（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 360.0C — Vol 7,656 | 最新价 $5.65 | OI 10387→13429 (ΔOI +3042张) | ΔOI/Volume 39.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3042张（+29.3% vs前日OI），连续性待观察（方向未知）
12-18 372.5C — Vol 776 | 最新价 $2.48 | OI 2289→4384 (ΔOI +2095张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2095张（+91.5% vs前日OI），连续性待观察（方向未知）
12-18 377.5C — Vol 557 | 最新价 $1.85 | OI 559→2640 (ΔOI +2081张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2081张（+372.3% vs前日OI），连续性待观察（方向未知）
12-18 365.0C — Vol 3,195 | 最新价 $4.13 | OI 5613→7660 (ΔOI +2047张) | ΔOI/Volume 64.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2047张（+36.5% vs前日OI），连续性待观察（方向未知）
01-15 550.0C — Vol 95 | 最新价 $0.12 | OI 12143→14105 (ΔOI +1962张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1962张（+16.2% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 11,227 张（Put 0 / Call 11,227），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-14  C +8.3k / P +4.0k ｜ Activity HIGH ｜ 3D
12-16  C +2.7k / P +1.0k ｜ Activity HIGH ｜ 5D
12-18  C +18.5k / P -6.8k ｜ Activity MEDIUM △ ｜ 7D
12-21  C +1.2k / P +0.6k ｜ Activity HIGH ｜ 10D

📆 12-14 Forward Structure
存量OI: C 40.0k / P 15.5k，今日变化ΔOI: C +8.3k / P +4.0k，平值价格ATM: C $4.30 / P $5.15 ｜ ATM IV 37.1%，净 delta 敞口 154k shares
Top ΔOI: C 360 +1,155 ｜ P 320 +720
仓位参考: Max Pain 355 ｜ Call Wall 370（+6.0%，弱）（OI 2.1k） ｜ Put Wall 345（-1.2%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 37.1%｜历史 Rank 8%（近端代理）｜IV/RV 0.52×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 153,945 股

📆 12-16 Forward Structure
存量OI: C 14.3k / P 7.8k，今日变化ΔOI: C +2.7k / P +1.0k，平值价格ATM: C $7.50 / P $8.25 ｜ ATM IV 47.9%，净 delta 敞口 44k shares
Top ΔOI: C 380 +487 ｜ P 357 +385
仓位参考: Max Pain 365 ｜ Call Wall 380（+8.8%，弱）（OI 0.9k） ｜ Put Wall 350（+0.2%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 47.9%｜历史 Rank 8%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 正 43,840 股

12-18（MEDIUM △）Top ΔOI: 430P -5,465 ｜ 360C +3,042
12-18（MEDIUM △）仓位参考: Max Pain 350 ｜ Call Wall 360（+3.1%，弱）（OI 13.4k） ｜ Put Wall 350（+0.2%，弱）（OI 14.8k）

📆 12-21 Forward Structure
存量OI: C 4.0k / P 3.2k，今日变化ΔOI: C +1.2k / P +0.6k，平值价格ATM: C $11.25 / P $11.35 ｜ ATM IV 49.5%，净 delta 敞口 17k shares
仓位参考: Max Pain 360 ｜ Call Wall 370（+6.0%，弱）（OI 0.3k） ｜ Put Wall 360（+3.1%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 49.5%｜历史 Rank 8%（近端代理）｜IV/RV 0.70×（近似）｜净 delta 敞口 正 17,206 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/TSLA_evening.json