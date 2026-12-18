# 期权晚报 2026-12-18（快照 16:41 ET）

📊 市场环境

SPY $727.39 ｜ QQQ $677.90
VIX 17.39 ↓14.7%（5D -25.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-21 140C ΔOI +6,033（距现价 -0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-23 180C ΔOI +18,370 占该期限总 OI 18.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 137.65 → 收盘 141.22（+2.6%） ｜ 今日高 141.71 ｜ 低 134.57 ｜ 昨收 137.77 → 收盘 141.22（+2.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.46 | OI比 0.63 | ATM IV 39.8% | Skew 8.6pp | Term 1.28 | ExpMove ±2.7%（近端） | Rank 37%
量化视角： IV 中性（Rank 37%）｜期限结构正常偏陡（Term 1.28）｜保护溢价显著（Skew 8.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-21（3D）±2.7% ｜ 12-23（5D）±4.4% ｜ 12-24（6D）±0.0% ｜ 12-28（10D）±5.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 290,479,590 | GEX Change vs 上次快照 38,387,109 | Flip: Primary Flip: 129.52（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 81%（带内） ｜ IV 有效性: VALID 931 / LOW 277 / INVALID 1746
结构观察区: Primary Flip 129.52（全链重定价，覆盖 81%）
最近结构参考: Flip 130（现价高于该位 9.0%）
量化视角： 正 Gamma（2.90亿，无历史分位）｜正 Gamma 增强（+3839万）｜现价位于 Flip 上方 9.04%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 134（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 130（全链重定价，覆盖 81%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 125.0C — Vol 22,113 | 最新价 $17.03 | OI 24374→37607 (ΔOI +13233张) | ΔOI/Volume 59.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13233张（+54.3% vs前日OI），连续性待观察（方向未知）
12-24 130.0C — Vol 19,491 | 最新价 $9.62 | OI 17643→27928 (ΔOI +10285张) | ΔOI/Volume 52.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10285张（+58.3% vs前日OI），连续性待观察（方向未知）
01-15 140.0C — Vol 33,606 | 最新价 $8.04 | OI 44123→52270 (ΔOI +8147张) | ΔOI/Volume 24.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8147张（+18.5% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 31,665 张（Put 0 / Call 31,665），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-21  C +36.8k / P +23.9k ｜ Activity HIGH ｜ 3D
12-23  C +30.6k / P +6.8k ｜ Activity HIGH ｜ 5D
12-24  C +24.2k / P +37.7k ｜ Activity HIGH ｜ 6D
12-28  C +6.2k / P +2.3k ｜ Activity HIGH ｜ 10D

📆 12-21 Forward Structure
存量OI: C 107.3k / P 64.8k，今日变化ΔOI: C +36.8k / P +23.9k，平值价格ATM: C $2.05 / P $1.71 ｜ ATM IV 36.3%，净 delta 敞口 866k shares
Top ΔOI: C 150 +7,848 ｜ C 140 +6,033 ｜ C 145 +5,499
仓位参考: Max Pain 129 ｜ Call Wall 150（+6.2%，弱）（OI 13.3k） ｜ Put Wall 130（-7.9%，弱）（OI 3.7k）
量化解读： 存量 Call 重｜ATM IV 36.3%｜历史 Rank 37%（近端代理）｜IV/RV 0.50×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 865,888 股

📆 12-23 Forward Structure
存量OI: C 73.9k / P 27.8k，今日变化ΔOI: C +30.6k / P +6.8k，平值价格ATM: C $3.30 / P $2.90 ｜ ATM IV 46.1%，净 delta 敞口 388k shares
Top ΔOI: C 180 +18,370 ｜ C 135 +3,244
仓位参考: Max Pain 126 ｜ Call Wall 140（-0.9%，弱）（OI 6.0k） ｜ Put Wall 130（-7.9%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 46.1%｜历史 Rank 37%（近端代理）｜IV/RV 0.63×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 388,316 股

📆 12-24 Forward Structure
存量OI: C 328.5k / P 184.6k，今日变化ΔOI: C +24.2k / P +37.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 -555k shares
Top ΔOI: P 130 +8,940 ｜ C 140 +8,729 ｜ C 145 +6,193
仓位参考: Max Pain 130 ｜ Call Wall 140（-0.9%，弱）（OI 24.0k） ｜ Put Wall 130（-7.9%，弱）（OI 14.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜净 delta 敞口 负 554,667 股

📆 12-28 Forward Structure
存量OI: C 14.5k / P 7.2k，今日变化ΔOI: C +6.2k / P +2.3k，平值价格ATM: C $4.10 / P $3.80 ｜ ATM IV 42.2%，净 delta 敞口 163k shares
Top ΔOI: C 140 +825 ｜ C 150 +683
仓位参考: Max Pain 125 ｜ Call Wall 150（+6.2%，弱）（OI 1.6k） ｜ Put Wall 130（-7.9%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 42.2%｜历史 Rank 37%（近端代理）｜IV/RV 0.58×（近似）｜净 delta 敞口 正 162,767 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/NVDA_evening.json