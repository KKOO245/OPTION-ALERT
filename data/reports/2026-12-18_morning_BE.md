# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $718.86 ｜ QQQ $669.17
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 212.21 → 今开 209.18（-1.4%） | 较昨收变动（含盘初走势） ｜ 今日高 215.86 ｜ 低 208.44

Options: P/C成交量 0.30 | OI比 0.86 | ATM IV 106.2% | Skew 7.8pp | Term 0.73 | ExpMove ±7.9%（近端） | Rank 63%
量化视角： IV 中性（Rank 63%）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价显著（Skew 7.8pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.30×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.86×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（6D）±7.9% ｜ 12-31（13D）±10.4% ｜ 01-08（21D）±14.1% ｜ 01-15（28D）±17.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 14,100,701 | GEX Change vs 上次快照 2,473,265 | Flip: Primary Flip: 195.35（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 512 / LOW 195 / INVALID 251
结构观察区: Primary Flip 195.35（全链重定价，覆盖 96%）
Call Wall 200（弱结构｜现价高于该位 5.3%）
最近结构参考: Call Wall 200（现价高于该位 5.3%）
量化视角： 正 Gamma（1410万，无历史分位）｜正 Gamma 增强（+247万）｜现价位于 Flip 上方 7.77%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 195（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 195（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 345.0C — Vol 1,378 | 最新价 $0.05 | OI 2214→3585 (ΔOI +1371张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1371张（+61.9% vs前日OI），连续性待观察（方向未知）
12-24 170.0P — Vol 1,630 | 最新价 $0.47 | OI 1177→2405 (ΔOI +1228张) | ΔOI/Volume 75.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1228张（+104.3% vs前日OI），连续性待观察（方向未知）
01-15 250.0C — Vol 3,104 | 最新价 $6.75 | OI 5617→6715 (ΔOI +1098张) | ΔOI/Volume 35.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1098张（+19.6% vs前日OI），连续性待观察（方向未知）
12-18 215.0C — Vol 4,468 | 最新价 $3.48 | OI 982→1790 (ΔOI +808张) | ΔOI/Volume 18.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增808张（+82.3% vs前日OI），连续性待观察（方向未知）
12-24 240.0C — Vol 1,388 | 最新价 $1.72 | OI 1023→1774 (ΔOI +751张) | ΔOI/Volume 54.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增751张（+73.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,256 张（Put 1,228 / Call 4,028），跨 4 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 101.9k / P 87.6k，今日成交量: C 9.3k / P 2.8k，平值价格ATM: C $3.00 / P $1.88 ｜ ATM IV 106.2%，预期波动 ±2.3%，Max Pain 195
Top ΔOI: C 200 -831 ｜ C 215 +808 ｜ P 215 +573

📆 Forward Expiration Structure

12-24  C +4.0k / P +2.9k ｜ Activity HIGH ｜ 6D
12-31  C +2.3k / P -17 ｜ Activity MEDIUM △ ｜ 13D
01-08  C +0.7k / P +0.2k ｜ Activity MEDIUM △ ｜ 21D
01-15  C +1.2k / P -1.3k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 18.1k / P 17.3k，今日变化ΔOI: C +4.0k / P +2.9k，平值价格ATM: C $8.85 / P $7.85 ｜ ATM IV 75.3%，净 delta 敞口 76k shares
Top ΔOI: C 240 +751
仓位参考: Max Pain 190 ｜ Call Wall 220（+4.5%，弱）（OI 1.8k） ｜ Put Wall 190（-9.8%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜ATM IV 75.3%｜历史 Rank 63%（近端代理）｜IV/RV 0.64×（近似）｜净 delta 敞口 正 75,644 股

12-31（MEDIUM △）仓位参考: Max Pain 190 ｜ Call Wall 220（+4.5%，弱）（OI 1.1k） ｜ Put Wall 200（-5.0%，弱）（OI 0.4k）

01-08（MEDIUM △）Top ΔOI: 250C +170 ｜ 215C +87
01-08（MEDIUM △）仓位参考: Max Pain 195 ｜ Call Wall 210（-0.3%，弱）（OI 0.6k） ｜ Put Wall 190（-9.8%）（OI 0.5k）

📆 01-15 Forward Structure
存量OI: C 166.7k / P 181.3k，今日变化ΔOI: C +1.2k / P -1.3k，平值价格ATM: C $19.42 / P $17.00 ｜ ATM IV 77.0%，净 delta 敞口 -14k shares
Top ΔOI: P 150 -1,413 ｜ C 250 +1,098 ｜ P 220 +484
仓位参考: Max Pain 165 ｜ Call Wall 200（-5.0%，弱）（OI 8.8k） ｜ Put Wall 220（+4.5%，弱）（OI 4.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 77.0%｜历史 Rank 63%（近端代理）｜IV/RV 0.65×（近似）｜净 delta 敞口 负 14,193 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/BE_morning.json