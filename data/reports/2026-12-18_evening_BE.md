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
🟡 **近现价集中开仓**: 01-08 215C ΔOI +87（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 209.18 → 收盘 212.87（+1.8%） ｜ 今日高 215.86 ｜ 低 208.44 ｜ 昨收 212.21 → 收盘 212.87（+0.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.31 | OI比 0.86 | ATM IV 73.5% | Skew 26.9pp | Term 0.99 | ExpMove ±7.0%（近端） | Rank 28%
量化视角： IV 中性（Rank 28%）｜期限结构正常（Term 0.99）｜保护溢价显著（Skew 26.9pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.31×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.86×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（6D）±7.0% ｜ 12-31（13D）±10.5% ｜ 01-08（21D）±13.8% ｜ 01-15（28D）±16.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 13,339,593 | GEX Change vs 上次快照 -761,108 | Flip: Primary Flip: 191.53（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 83%（带内） ｜ IV 有效性: VALID 449 / LOW 163 / INVALID 346
结构观察区: Primary Flip 191.53（全链重定价，覆盖 83%）
Call Wall 200（弱结构｜现价高于该位 6.4%）
最近结构参考: Call Wall 200（现价高于该位 6.4%）
量化视角： 正 Gamma（1334万，无历史分位）｜正 Gamma 减弱（76万）｜现价位于 Flip 上方 11.14%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 195（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 192（全链重定价，覆盖 83%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 345.0C — Vol 1,378 | 最新价 $0.05 | OI 15→2214 (ΔOI +2199张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2199张（+14660.0% vs前日OI），连续性待观察（方向未知）
01-15 290.0C — Vol 252 | 最新价 $1.92 | OI 2999→3771 (ΔOI +772张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增772张（+25.7% vs前日OI），连续性待观察（方向未知）
12-24 170.0P — Vol 1,630 | 最新价 $0.47 | OI 638→1177 (ΔOI +539张) | ΔOI/Volume 33.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增539张（+84.5% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 3,510 张（Put 539 / Call 2,971），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +4.0k / P +2.9k ｜ Activity HIGH ｜ 6D
12-31  C +2.3k / P -17 ｜ Activity HIGH ｜ 13D
01-08  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 21D
01-15  C +1.2k / P -1.3k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 18.1k / P 17.3k，今日变化ΔOI: C +4.0k / P +2.9k，平值价格ATM: C $7.80 / P $7.10 ｜ ATM IV 68.1%，净 delta 敞口 88k shares
Top ΔOI: C 240 +751
仓位参考: Max Pain 190 ｜ Call Wall 220（+3.3%，弱）（OI 1.8k） ｜ Put Wall 200（-6.0%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜ATM IV 68.1%｜历史 Rank 28%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 88,340 股

📆 12-31 Forward Structure
存量OI: C 17.0k / P 8.3k，今日变化ΔOI: C +2.3k / P -17，平值价格ATM: C $11.60 / P $10.80 ｜ ATM IV 68.5%，净 delta 敞口 17k shares
仓位参考: Max Pain 190 ｜ Call Wall 220（+3.3%，弱）（OI 1.1k） ｜ Put Wall 200（-6.0%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 68.5%｜历史 Rank 28%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 16,573 股

📆 01-08 Forward Structure
存量OI: C 4.6k / P 3.3k，今日变化ΔOI: C +0.7k / P +0.2k，平值价格ATM: C $13.55 / P $15.75 ｜ ATM IV 70.8%，净 delta 敞口 8k shares
Top ΔOI: C 250 +170 ｜ C 215 +87
仓位参考: Max Pain 195 ｜ Call Wall 210（-1.3%，弱）（OI 0.6k） ｜ Put Wall 215（+1.0%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 70.8%｜历史 Rank 28%（近端代理）｜IV/RV 0.60×（近似）｜净 delta 敞口 正 7,634 股

📆 01-15 Forward Structure
存量OI: C 166.7k / P 181.3k，今日变化ΔOI: C +1.2k / P -1.3k，平值价格ATM: C $19.03 / P $15.35 ｜ ATM IV 73.1%，净 delta 敞口 -18k shares
Top ΔOI: P 150 -1,413 ｜ C 250 +1,098 ｜ P 220 +484
仓位参考: Max Pain 165 ｜ Call Wall 200（-6.0%，弱）（OI 8.8k） ｜ Put Wall 220（+3.3%，弱）（OI 4.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 73.1%｜历史 Rank 28%（近端代理）｜IV/RV 0.62×（近似）｜净 delta 敞口 负 17,702 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/BE_evening.json