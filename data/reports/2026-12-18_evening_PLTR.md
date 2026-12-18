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
🟡 **近现价集中开仓**: 12-24 200C ΔOI +11,368（距现价 -2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 200C ΔOI +11,368 占该期限总 OI 12.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 195.77 → 收盘 204.26（+4.3%） ｜ 今日高 206.32 ｜ 低 194.15 ｜ 昨收 194.80 → 收盘 204.26（+4.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.34 | OI比 0.99 | ATM IV 62.0% | Skew 8.6pp | Term 0.71 | ExpMove ±4.0%（近端） | Rank 61%
量化视角： IV 中性（Rank 61%）｜期限结构倒挂（Term 0.71，近月 IV 高于远月）｜保护溢价显著（Skew 8.6pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.34×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.99×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（6D）±4.0% ｜ 12-31（13D）±6.0% ｜ 01-08（21D）±7.8% ｜ 01-15（28D）±9.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 91,078,749 | GEX Change vs 上次快照 -18,538,188 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 322 / LOW 106 / INVALID 326
结构观察区: NO_CROSS
Call Wall 200（现价高于该位 2.1%）
最近结构参考: Call Wall 200（现价高于该位 2.1%）
量化视角： 正 Gamma（9108万，无历史分位）｜正 Gamma 减弱（1854万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（MaxPain，仅结算参考） / 200（Call Wall）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 170.0P — Vol 1,563 | 最新价 $0.32 | OI 1426→2409 (ΔOI +983张) | ΔOI/Volume 62.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增983张（+68.9% vs前日OI），连续性待观察（方向未知）
12-24 160.0P — Vol 278 | 最新价 $0.12 | OI 1097→1985 (ΔOI +888张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增888张（+81.0% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 1,871 张（Put 1,871 / Call 0），跨 1 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +27.0k / P +6.5k ｜ Activity HIGH ｜ 6D
12-31  C +3.1k / P +1.3k ｜ Activity HIGH ｜ 13D
01-08  C +2.2k / P +99 ｜ Activity HIGH ｜ 21D
01-15  C +0.4k / P +8.2k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 62.4k / P 27.5k，今日变化ΔOI: C +27.0k / P +6.5k，平值价格ATM: C $3.83 / P $4.35 ｜ ATM IV 39.5%，净 delta 敞口 1.5M shares
Top ΔOI: C 200 +11,368 ｜ C 205 +10,047
仓位参考: Max Pain 180 ｜ Call Wall 200（-2.1%，弱）（OI 15.4k） ｜ Put Wall 187.5（-8.2%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 39.5%｜历史 Rank 61%（近端代理）｜IV/RV 0.77×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 1,537,699 股

📆 12-31 Forward Structure
存量OI: C 22.2k / P 13.8k，今日变化ΔOI: C +3.1k / P +1.3k，平值价格ATM: C $6.10 / P $6.25 ｜ ATM IV 39.8%，净 delta 敞口 120k shares
Top ΔOI: C 205 +728 ｜ C 200 +582 ｜ C 210 +472
仓位参考: Max Pain 175 ｜ Call Wall 200（-2.1%，弱）（OI 3.3k） ｜ Put Wall 185（-9.4%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 39.8%｜历史 Rank 61%（近端代理）｜IV/RV 0.78×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 119,607 股

📆 01-08 Forward Structure
存量OI: C 13.6k / P 4.6k，今日变化ΔOI: C +2.2k / P +99，平值价格ATM: C $7.65 / P $8.25 ｜ ATM IV 41.6%，净 delta 敞口 109k shares
Top ΔOI: C 195 +548 ｜ C 215 +374 ｜ C 220 +352
仓位参考: Max Pain 175 ｜ Call Wall 200（-2.1%，弱）（OI 1.3k） ｜ Put Wall 185（-9.4%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 41.6%｜历史 Rank 61%（近端代理）｜IV/RV 0.81×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 109,222 股

📆 01-15 Forward Structure
存量OI: C 348.1k / P 415.5k，今日变化ΔOI: C +0.4k / P +8.2k，平值价格ATM: C $12.60 / P $7.55 ｜ ATM IV 44.1%，净 delta 敞口 -76k shares
仓位参考: Max Pain 135 ｜ Call Wall 200（-2.1%，弱）（OI 26.7k）
量化解读： 存量 Put 重｜ATM IV 44.1%｜历史 Rank 61%（近端代理）｜IV/RV 0.86×（近似）｜净 delta 敞口 负 76,078 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/PLTR_evening.json