# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $727.25 ｜ QQQ $677.90
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-21 40C ΔOI +2,152（距现价 +5.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 39.29 → 今开 38.11（-3.0%） | 较昨收变动（含盘初走势） ｜ 今日高 38.35 ｜ 低 38.05

Options: P/C成交量 0.60 | OI比 0.34 | ATM IV 44.9% | Skew 13.4pp | Term 1.04 | ExpMove ±2.7%（近端） | Rank 71%
量化视角： IV 中性（Rank 71%）｜期限结构正常（Term 1.04）｜保护溢价显著（Skew 13.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.34）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.60×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.34×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-21（3D）±2.7% ｜ 12-23（5D）±4.2% ｜ 12-24（6D）±0.0% ｜ 12-28（10D）±5.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 59,238,291 | GEX Change vs 上次快照 -11,126,134 | Flip: Primary Flip: 36.83（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 88%（带内） ｜ IV 有效性: VALID 740 / LOW 329 / INVALID 785
结构观察区: Primary Flip 36.83（全链重定价，覆盖 88%）
Put Wall 35（弱结构｜现价高于该位 8.9%）
最近结构参考: Flip 37（现价高于该位 3.5%）
量化视角： 正 Gamma（5924万，无历史分位）｜正 Gamma 减弱（1113万）｜现价位于 Flip 上方 3.46%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构）；上方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 88%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 39.0C — Vol 10,026 | 最新价 $0.65 | OI 12120→17026 (ΔOI +4906张) | ΔOI/Volume 48.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4906张（+40.5% vs前日OI），连续性待观察（方向未知）
01-15 45.0C — Vol 4,076 | 最新价 $0.48 | OI 38252→41172 (ΔOI +2920张) | ΔOI/Volume 71.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2920张（+7.6% vs前日OI），连续性待观察（方向未知）
01-15 40.0C — Vol 8,319 | 最新价 $1.80 | OI 37343→39865 (ΔOI +2522张) | ΔOI/Volume 30.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2522张（+6.8% vs前日OI），连续性待观察（方向未知）
12-21 40.0C — Vol 3,500 | 最新价 $0.40 | OI 2714→4866 (ΔOI +2152张) | ΔOI/Volume 61.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2152张（+79.3% vs前日OI），连续性待观察（方向未知）
01-15 40.0P — Vol 4,161 | 最新价 $2.41 | OI 15960→17679 (ΔOI +1719张) | ΔOI/Volume 41.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1719张（+10.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,219 张（Put 1,719 / Call 12,500），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 601.5k / P 203.5k，今日成交量: C 6.3k / P 3.8k，平值价格ATM: C $0.62 / P $0.38 ｜ ATM IV 44.9%，预期波动 ±2.6%，Max Pain 40
Top ΔOI: P 45 -14,612 ｜ P 46 -6,785 ｜ C 39 +4,906

📆 Forward Expiration Structure

12-21  C +3.6k / P +1.0k ｜ Activity HIGH ｜ 3D
12-23  C +1.0k / P +2.4k ｜ Activity HIGH ｜ 5D
12-24  C +3.2k / P +1.8k ｜ Activity MEDIUM △ ｜ 6D
12-28  C +0.6k / P +0.3k ｜ Activity HIGH ｜ 10D

📆 12-21 Forward Structure
存量OI: C 16.4k / P 7.9k，今日变化ΔOI: C +3.6k / P +1.0k，平值价格ATM: C $0.57 / P $0.45 ｜ ATM IV 35.3%，净 delta 敞口 -7k shares
Top ΔOI: C 40 +2,152 ｜ C 41 +433 ｜ P 35 +389
仓位参考: Max Pain 40 ｜ Call Wall 40（+5.0%）（OI 4.9k） ｜ Put Wall 35.5（-6.8%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 35.3%｜历史 Rank 71%（近端代理）｜IV/RV 0.76×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 6,727 股

📆 12-23 Forward Structure
存量OI: C 5.9k / P 4.9k，今日变化ΔOI: C +1.0k / P +2.4k，平值价格ATM: C $0.86 / P $0.72 ｜ ATM IV 43.9%，净 delta 敞口 -41k shares
Top ΔOI: P 36 +734 ｜ P 39 +382
仓位参考: Max Pain 39 ｜ Call Wall 40（+5.0%）（OI 2.5k） ｜ Put Wall 36.5（-4.2%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 43.9%｜历史 Rank 71%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 40,625 股

12-24（MEDIUM △）Top ΔOI: 40C +1,021 ｜ 39P +713
12-24（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 40（+5.0%，弱）（OI 2.5k） ｜ Put Wall 35（-8.1%）（OI 7.9k）

📆 12-28 Forward Structure
存量OI: C 2.0k / P 1.3k，今日变化ΔOI: C +0.6k / P +0.3k，平值价格ATM: C $1.14 / P $0.95 ｜ ATM IV 39.8%，净 delta 敞口 7k shares
Top ΔOI: C 41 +287 ｜ P 37 +65
仓位参考: Max Pain 38 ｜ Call Wall 41（+7.6%）（OI 0.5k） ｜ Put Wall 38（-0.3%）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 39.8%｜历史 Rank 71%（近端代理）｜IV/RV 0.86×（近似）｜净 delta 敞口 正 7,009 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/SLV_morning.json