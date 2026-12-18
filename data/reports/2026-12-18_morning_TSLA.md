# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $726.64 ｜ QQQ $675.77
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 385C ΔOI +324（距现价 -0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 376.03 → 今开 375.46（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 392.37 ｜ 低 374.59

Options: P/C成交量 0.50 | OI比 0.93 | ATM IV 65.7% | Skew -1.9pp | Term 0.65 | ExpMove ±2.7%（近端） | Rank 77%
量化视角： IV 历史高位（Rank 77%，期权偏贵）｜期限结构倒挂（Term 0.65，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.9pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.50×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-21（3D）±2.7% ｜ 12-23（5D）±4.2% ｜ 12-24（6D）±4.3% ｜ 12-28（10D）±5.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 155,320,445 | GEX Change vs 上次快照 67,215,949 | Flip: Primary Flip: 364.35（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1172 / LOW 460 / INVALID 1356
结构观察区: Primary Flip 364.35（全链重定价，覆盖 97%）
最近结构参考: Flip 364（现价高于该位 6.2%）
量化视角： 正 Gamma（1.55亿，无历史分位）｜正 Gamma 增强（+6722万）｜现价位于 Flip 上方 6.25%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 355（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 364（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 450.0C — Vol 14,528 | 最新价 $0.11 | OI 2966→15151 (ΔOI +12185张) | ΔOI/Volume 83.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12185张（+410.8% vs前日OI），连续性待观察（方向未知）
12-18 375.0P — Vol 40,297 | 最新价 $3.85 | OI 5845→9150 (ΔOI +3305张) | ΔOI/Volume 8.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3305张（+56.5% vs前日OI），连续性待观察（方向未知）
12-18 377.5C — Vol 30,795 | 最新价 $3.79 | OI 3935→7093 (ΔOI +3158张) | ΔOI/Volume 10.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3158张（+80.2% vs前日OI），连续性待观察（方向未知）
12-18 400.0C — Vol 30,371 | 最新价 $0.13 | OI 23140→25725 (ΔOI +2585张) | ΔOI/Volume 8.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2585张（+11.2% vs前日OI），连续性待观察（方向未知）
12-24 377.5C — Vol 3,589 | 最新价 $8.20 | OI 284→2601 (ΔOI +2317张) | ΔOI/Volume 64.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2317张（+815.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 23,550 张（Put 3,305 / Call 20,245），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 605.9k / P 560.7k，今日成交量: C 307.0k / P 152.6k，平值价格ATM: C $2.69 / P $2.81 ｜ ATM IV 65.7%，预期波动 ±1.4%，Max Pain 355
Top ΔOI: P 400 -4,998 ｜ P 375 +3,305 ｜ C 377 +3,158

📆 Forward Expiration Structure

12-21  C +4.0k / P +5.1k ｜ Activity HIGH ｜ 3D
12-23  C +1.8k / P +3.0k ｜ Activity HIGH ｜ 5D
12-24  C +25.5k / P +4.6k ｜ Activity HIGH ｜ 6D
12-28  C +2.0k / P +0.5k ｜ Activity HIGH ｜ 10D

📆 12-21 Forward Structure
存量OI: C 21.3k / P 17.2k，今日变化ΔOI: C +4.0k / P +5.1k，平值价格ATM: C $5.25 / P $5.10 ｜ ATM IV 34.7%，净 delta 敞口 52k shares
Top ΔOI: P 365 +1,182 ｜ P 350 +980
仓位参考: Max Pain 368 ｜ Call Wall 400（+3.3%）（OI 4.0k） ｜ Put Wall 350（-9.6%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 34.7%｜历史 Rank 77%（近端代理）｜IV/RV 0.65×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 51,750 股

📆 12-23 Forward Structure
存量OI: C 9.0k / P 9.6k，今日变化ΔOI: C +1.8k / P +3.0k，平值价格ATM: C $8.20 / P $8.15 ｜ ATM IV 41.2%，净 delta 敞口 40k shares
Top ΔOI: P 342 +876 ｜ C 385 +324
仓位参考: Max Pain 368 ｜ Call Wall 400（+3.3%）（OI 1.8k） ｜ Put Wall 365（-5.7%，弱）（OI 0.6k）
量化解读： 存量两侧均衡｜ATM IV 41.2%｜历史 Rank 77%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 40,319 股

📆 12-24 Forward Structure
存量OI: C 100.0k / P 77.2k，今日变化ΔOI: C +25.5k / P +4.6k，平值价格ATM: C $8.35 / P $8.45 ｜ ATM IV 41.3%，净 delta 敞口 503k shares
Top ΔOI: C 450 +12,185 ｜ C 377 +2,317 ｜ C 392 +2,083
仓位参考: Max Pain 370 ｜ Call Wall 380（-1.8%，弱）（OI 14.0k） ｜ Put Wall 370（-4.4%，弱）（OI 3.6k）
量化解读： 存量 Call 重｜ATM IV 41.3%｜历史 Rank 77%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 502,770 股

📆 12-28 Forward Structure
存量OI: C 4.6k / P 1.6k，今日变化ΔOI: C +2.0k / P +0.5k，平值价格ATM: C $10.00 / P $9.15 ｜ ATM IV 36.5%，净 delta 敞口 56k shares
Top ΔOI: C 400 +466 ｜ C 375 +160
仓位参考: Max Pain 370 ｜ Call Wall 400（+3.3%）（OI 0.9k） ｜ Put Wall 375（-3.1%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 36.5%｜历史 Rank 77%（近端代理）｜IV/RV 0.69×（近似）｜净 delta 敞口 正 55,820 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/TSLA_morning.json