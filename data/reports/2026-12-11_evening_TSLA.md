# 期权晚报 2026-12-11（快照 16:40 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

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

Options: P/C成交量 0.73 | OI比 1.36 | ATM IV 36.3% | Skew -5.9pp | Term 1.47 | ExpMove ±2.7%（近端） | Rank 8%
量化视角： IV 历史低位（Rank 8%，期权偏便宜）｜期限结构正常偏陡（Term 1.47）｜Put 保护异常便宜（Skew -5.9pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.73×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.36×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-14（3D）±2.7% ｜ 12-16（5D）±4.5% ｜ 12-18（7D）±0.0% ｜ 12-21（10D）±6.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,775,512 | GEX Change vs 上次快照 29,305,643 | Flip: Primary Flip: 349.66（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 86%（带内） ｜ IV 有效性: VALID 1122 / LOW 384 / INVALID 1546
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 349.66（全链重定价，覆盖 86%）
最近结构参考: Flip 350（现价低于该位 0.1%）
量化视角： 负 Gamma（178万，无历史分位）｜负 Gamma 缓解（+2931万）｜现价位于 Flip 下方 0.14%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 358（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 350（全链重定价，覆盖 86%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 400.0C — Vol 4,990 | 最新价 $5.20 | OI 23673→27282 (ΔOI +3609张) | ΔOI/Volume 72.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3609张（+15.2% vs前日OI），连续性待观察（方向未知）
12-24 345.0C — Vol 3,578 | 最新价 $15.80 | OI 36→3211 (ΔOI +3175张) | ΔOI/Volume 88.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3175张（+8819.4% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 6,784 张（Put 0 / Call 6,784），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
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