# 期权晨报 2026-12-25（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↑0.0%（5D -14.8%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-25 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 月度备份：把 D:\git\EXTERNAL DATA\OPTION-ALERT-DB\options_eod.db 拷贝到网盘/移动盘保存


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 77.72 → 今开 77.91（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 78.44 ｜ 低 77.28

Options: P/C成交量 0.65 | OI比 0.38 | ATM IV 22.6% | Skew 0.4pp | Term 1.75 | ExpMove ±1.9%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构正常偏陡（Term 1.75）｜保护溢价薄（Skew 0.4pp）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（3D）±1.9% ｜ 12-30（5D）±3.5% ｜ 12-31（6D）±4.1% ｜ 01-04（10D）±4.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,026,031 | GEX Change vs 上次快照 0 | Flip: Primary Flip: 77.14（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 449 / LOW 151 / INVALID 458
结构观察区: Primary Flip 77.14（全链重定价，覆盖 99%）
Put Wall 74（弱结构｜现价高于该位 5.0%） | Call Wall 80（现价低于该位 2.8%）
最近结构参考: Flip 77（现价高于该位 0.8%）
量化视角： 正 Gamma（703万，无历史分位）｜正 Gamma 减弱（0万）｜现价位于 Flip 上方 0.75%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构） / 77（MaxPain，仅结算参考）；上方 80（Call Wall）。
• Gamma 区域：切换参考 77（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-28  C +0 / P +0 ｜ Activity LOW ｜ 3D
12-30  C +0 / P +0 ｜ Activity LOW ｜ 5D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 6D
01-04  C +0 / P +0 ｜ Activity LOW ｜ 10D

📆 12-28 Forward Structure
存量OI: C 2.3k / P 0.9k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $0.58 / P $0.92 ｜ ATM IV 22.6%，净 delta 敞口 0 shares
仓位参考: Max Pain 77 ｜ Call Wall 78（+0.4%）（OI 1.2k） ｜ Put Wall 75（-3.5%）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 22.6%｜历史 Rank 70%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

12-30（Activity LOW）仓位参考: Max Pain 76 ｜ Call Wall 80（+2.9%，弱）（OI 0.3k） ｜ Put Wall 74（-4.8%，弱）（OI 0.2k）

12-31（Activity LOW）仓位参考: Max Pain 77 ｜ Call Wall 79（+1.6%，弱）（OI 5.9k） ｜ Put Wall 75（-3.5%，弱）（OI 3.5k）

01-04（Activity LOW）仓位参考: Max Pain 77 ｜ Call Wall 80（+2.9%）（OI 81） ｜ Put Wall 74（-4.8%）（OI 0.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-25/GDX_morning.json