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
🟡 **近现价集中开仓**: 12-21 157C ΔOI +2,215（距现价 +2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-28 175C ΔOI +1,383 占该期限总 OI 14.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 142.1）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 151.46 → 收盘 154.00（+1.7%） ｜ 今日高 155.20 ｜ 低 148.48 ｜ 昨收 152.41 → 收盘 154.00（+1.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.48 | OI比 1.00 | ATM IV N/A | Skew 9.4pp | Term N/A | ExpMove ±2.6%（近端） | Rank — (历史不足)
量化视角： 保护溢价显著（Skew 9.4pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.48×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.00×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-21（3D）±2.6% ｜ 12-23（5D）±3.8% ｜ 12-24（6D）±0.0% ｜ 12-28（10D）±4.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 193,619,736 | GEX Change vs 上次快照 60,731,686 | Flip: Candidates 142.07 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 75%（带内） ｜ IV 有效性: VALID 564 / LOW 270 / INVALID 1564
结构观察区: ≈142（全链重定价，覆盖 75%，CONDITIONAL）
Put Wall 140（弱结构｜现价高于该位 10.0%） | Call Wall 155（弱结构｜现价低于该位 0.6%）
最近结构参考: Call Wall 155（现价低于该位 0.6%）
量化视角： 正 Gamma（1.94亿，无历史分位）｜正 Gamma 增强（+6073万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 140（Put Wall，弱结构） / 145（MaxPain，仅结算参考）；上方 155（Call Wall，弱结构）。
• Gamma 区域：切换参考 142（全链重定价，覆盖 75%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 135.0P — Vol 3,019 | 最新价 $2.16 | OI 14344→24332 (ΔOI +9988张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9988张（+69.6% vs前日OI），连续性待观察（方向未知）
01-15 130.0P — Vol 5,835 | 最新价 $1.42 | OI 25917→32281 (ΔOI +6364张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6364张（+24.6% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 16,352 张（Put 16,352 / Call 0），跨 1 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-21  C +4.7k / P +7.0k ｜ Activity HIGH ｜ 3D
12-23  C +2.2k / P +1.6k ｜ Activity HIGH ｜ 5D
12-24  C +4.8k / P +6.2k ｜ Activity HIGH ｜ 6D
12-28  C +2.5k / P +0.3k ｜ Activity HIGH ｜ 10D

📆 12-21 Forward Structure
存量OI: C 49.4k / P 18.1k，今日变化ΔOI: C +4.7k / P +7.0k，平值价格ATM: C $1.46 / P $2.48 ｜ ATM IV 34.2%，净 delta 敞口 114k shares
Top ΔOI: C 157 +2,215 ｜ P 150 +1,237
仓位参考: Max Pain 140 ｜ Call Wall 155（+0.6%）（OI 21.2k） ｜ Put Wall 150（-2.6%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 34.2%｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 114,104 股

📆 12-23 Forward Structure
存量OI: C 8.8k / P 14.3k，今日变化ΔOI: C +2.2k / P +1.6k，平值价格ATM: C $2.47 / P $3.45 ｜ ATM IV 40.5%，净 delta 敞口 79k shares
Top ΔOI: C 152 +527 ｜ C 155 +366
仓位参考: Max Pain 148 ｜ Call Wall 155（+0.6%，弱）（OI 1.4k） ｜ Put Wall 145（-5.8%）（OI 4.9k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 40.5%｜IV/RV 1.06×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 79,036 股

📆 12-24 Forward Structure
存量OI: C 85.0k / P 52.0k，今日变化ΔOI: C +4.8k / P +6.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 -24k shares
Top ΔOI: P 145 +1,802 ｜ P 152 +1,526 ｜ C 160 +1,380
仓位参考: Max Pain 140 ｜ Call Wall 160（+3.9%，弱）（OI 13.3k） ｜ Put Wall 140（-9.1%）（OI 8.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜净 delta 敞口 负 23,961 股

📆 12-28 Forward Structure
存量OI: C 7.5k / P 2.2k，今日变化ΔOI: C +2.5k / P +0.3k，平值价格ATM: C $3.13 / P $3.70 ｜ ATM IV 34.2%，净 delta 敞口 36k shares
Top ΔOI: C 160 +527 ｜ C 150 +138
仓位参考: Max Pain 140 ｜ Call Wall 140（-9.1%）（OI 2.8k） ｜ Put Wall 147（-4.5%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 34.2%｜IV/RV 0.90×（近似）｜净 delta 敞口 正 35,982 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/SPCX_evening.json