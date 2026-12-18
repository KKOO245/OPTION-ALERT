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
🟡 **近现价集中开仓**: 12-23 385C ΔOI +324（距现价 -2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 363.3）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 375.46 → 收盘 393.33（+4.8%） ｜ 今日高 393.82 ｜ 低 374.59 ｜ 昨收 376.03 → 收盘 393.33（+4.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.60 | OI比 0.93 | ATM IV 28.0% | Skew 11.6pp | Term 1.40 | ExpMove ±2.0%（近端） | Rank 3%
量化视角： IV 历史低位（Rank 3%，期权偏便宜）｜期限结构正常偏陡（Term 1.40）｜保护溢价显著（Skew 11.6pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.60×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-21（3D）±2.0% ｜ 12-23（5D）±3.4% ｜ 12-24（6D）±3.7% ｜ 12-28（10D）±4.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 155,732,830 | GEX Change vs 上次快照 412,385 | Flip: Candidates 363.28 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 78%（带内） ｜ IV 有效性: VALID 973 / LOW 399 / INVALID 1616
结构观察区: ≈363（全链重定价，覆盖 78%，CONDITIONAL）
最近结构参考: Flip 363（现价高于该位 8.3%）
量化视角： 正 Gamma（1.56亿，无历史分位）｜正 Gamma 增强（+41万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 355（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 363（全链重定价，覆盖 78%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-21 380.0C — Vol 2,990 | 最新价 $4.40 | OI 438→2219 (ΔOI +1781张) | ΔOI/Volume 59.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1781张（+406.6% vs前日OI），连续性待观察（方向未知）
12-21 400.0C — Vol 3,891 | 最新价 $0.48 | OI 2069→3801 (ΔOI +1732张) | ΔOI/Volume 44.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1732张（+83.7% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 3,513 张（Put 0 / Call 3,513），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-21  C +4.0k / P +5.1k ｜ Activity HIGH ｜ 3D
12-23  C +1.8k / P +3.0k ｜ Activity HIGH ｜ 5D
12-24  C +25.5k / P +4.6k ｜ Activity HIGH ｜ 6D
12-28  C +2.0k / P +0.5k ｜ Activity HIGH ｜ 10D

📆 12-21 Forward Structure
存量OI: C 21.3k / P 17.2k，今日变化ΔOI: C +4.0k / P +5.1k，平值价格ATM: C $4.38 / P $3.50 ｜ ATM IV 27.2%，净 delta 敞口 117k shares
Top ΔOI: P 365 +1,182
仓位参考: Max Pain 368 ｜ Call Wall 400（+1.7%）（OI 4.0k） ｜ Put Wall 365（-7.2%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 27.2%｜历史 Rank 3%（近端代理）｜IV/RV 0.51×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 116,698 股

📆 12-23 Forward Structure
存量OI: C 9.0k / P 9.6k，今日变化ΔOI: C +1.8k / P +3.0k，平值价格ATM: C $7.15 / P $6.24 ｜ ATM IV 35.5%，净 delta 敞口 66k shares
Top ΔOI: C 385 +324
仓位参考: Max Pain 368 ｜ Call Wall 400（+1.7%）（OI 1.8k） ｜ Put Wall 365（-7.2%，弱）（OI 0.6k）
量化解读： 存量两侧均衡｜ATM IV 35.5%｜历史 Rank 3%（近端代理）｜IV/RV 0.67×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 65,656 股

📆 12-24 Forward Structure
存量OI: C 100.0k / P 77.2k，今日变化ΔOI: C +25.5k / P +4.6k，平值价格ATM: C $7.84 / P $6.85 ｜ ATM IV 36.2%，净 delta 敞口 639k shares
Top ΔOI: C 450 +12,185 ｜ C 377 +2,317 ｜ C 392 +2,083
仓位参考: Max Pain 370 ｜ Call Wall 380（-3.4%，弱）（OI 14.0k） ｜ Put Wall 370（-5.9%，弱）（OI 3.6k）
量化解读： 存量 Call 重｜ATM IV 36.2%｜历史 Rank 3%（近端代理）｜IV/RV 0.68×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 638,928 股

📆 12-28 Forward Structure
存量OI: C 4.6k / P 1.6k，今日变化ΔOI: C +2.0k / P +0.5k，平值价格ATM: C $8.46 / P $7.97 ｜ ATM IV 32.5%，净 delta 敞口 69k shares
Top ΔOI: C 400 +466 ｜ C 375 +160
仓位参考: Max Pain 370 ｜ Call Wall 400（+1.7%）（OI 0.9k） ｜ Put Wall 375（-4.7%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 32.5%｜历史 Rank 3%（近端代理）｜IV/RV 0.61×（近似）｜净 delta 敞口 正 68,668 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/TSLA_evening.json