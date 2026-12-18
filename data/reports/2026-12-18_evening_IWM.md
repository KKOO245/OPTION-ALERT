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
🟡 **近现价集中开仓**: 12-21 270C ΔOI +2,349（距现价 +1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 275.9）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 264.36 → 收盘 266.81（+0.9%） ｜ 今日高 268.25 ｜ 低 263.77 ｜ 昨收 264.92 → 收盘 266.81（+0.7%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.77 | OI比 1.98 | ATM IV 25.2% | Skew -0.6pp | Term 0.64 | ExpMove ±0.7%（近端） | Rank 42%
量化视角： IV 中性（Rank 42%）｜期限结构倒挂（Term 0.64，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.6pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.77×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.98×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-21（3D）±0.7% ｜ 12-22（4D）±1.0% ｜ 12-23（5D）±1.2% ｜ 12-24（6D）±1.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -536,520,967 | GEX Change vs 上次快照 364,013,615 | Flip: Candidates 275.90 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 75%（带内） ｜ IV 有效性: VALID 1093 / LOW 254 / INVALID 2139
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: ≈276（全链重定价，覆盖 75%，CONDITIONAL）
Put Wall 250（弱结构｜现价高于该位 6.7%）
最近结构参考: Flip 276（现价低于该位 3.3%）
量化视角： 负 Gamma（5.37亿，无历史分位）｜负 Gamma 缓解（+3.64亿）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构）；上方 267（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 276（全链重定价，覆盖 75%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 247.0P — Vol 56 | 最新价 $1.37 | OI 4632→39024 (ΔOI +34392张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增34392张（+742.5% vs前日OI），连续性待观察（方向未知）
01-15 246.0P — Vol 36,492 | 最新价 $1.29 | OI 16981→40885 (ΔOI +23904张) | ΔOI/Volume 65.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23904张（+140.8% vs前日OI），连续性待观察（方向未知）
01-15 245.0P — Vol 2,878 | 最新价 $1.08 | OI 42761→52208 (ΔOI +9447张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9447张（+22.1% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 67,743 张（Put 67,743 / Call 0），跨 1 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-21  C +5.3k / P +4.8k ｜ Activity HIGH ｜ 3D
12-22  C +1.0k / P -1.9k ｜ Activity HIGH ｜ 4D
12-23  C +2.8k / P +0.9k ｜ Activity HIGH ｜ 5D
12-24  C +3.0k / P +11.5k ｜ Activity HIGH ｜ 6D

📆 12-21 Forward Structure
存量OI: C 16.3k / P 27.1k，今日变化ΔOI: C +5.3k / P +4.8k，平值价格ATM: C $0.81 / P $1.08 ｜ ATM IV 9.8%，净 delta 敞口 106k shares
Top ΔOI: C 270 +2,349 ｜ P 264 +2,318 ｜ P 260 +944
仓位参考: Max Pain 263 ｜ Call Wall 270（+1.2%）（OI 2.9k） ｜ Put Wall 250（-6.3%）（OI 8.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 9.8%｜历史 Rank 42%（近端代理）｜IV/RV 0.46×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 106,341 股

📆 12-22 Forward Structure
存量OI: C 7.9k / P 9.5k，今日变化ΔOI: C +1.0k / P -1.9k，平值价格ATM: C $1.25 / P $1.34 ｜ ATM IV 11.6%，净 delta 敞口 14k shares
Top ΔOI: P 250 -1,369 ｜ P 255 -1,325 ｜ C 275 +374
仓位参考: Max Pain 262 ｜ Call Wall 275（+3.1%，弱）（OI 0.9k） ｜ Put Wall 250（-6.3%，弱）（OI 1.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 11.6%｜历史 Rank 42%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 14,325 股

📆 12-23 Forward Structure
存量OI: C 9.3k / P 8.5k，今日变化ΔOI: C +2.8k / P +0.9k，平值价格ATM: C $1.54 / P $1.65 ｜ ATM IV 12.6%，净 delta 敞口 108k shares
Top ΔOI: C 265 +1,485 ｜ C 274 +233 ｜ C 277 +200
仓位参考: Max Pain 260 ｜ Call Wall 265（-0.7%）（OI 1.8k） ｜ Put Wall 247.5（-7.2%，弱）（OI 0.5k）
量化解读： 存量两侧均衡｜ATM IV 12.6%｜历史 Rank 42%（近端代理）｜IV/RV 0.60×（近似）｜净 delta 敞口 正 107,887 股

📆 12-24 Forward Structure
存量OI: C 59.0k / P 99.7k，今日变化ΔOI: C +3.0k / P +11.5k，平值价格ATM: C $1.71 / P $1.75 ｜ ATM IV 12.6%，净 delta 敞口 -12k shares
Top ΔOI: P 259 +10,422 ｜ P 249 +10,333 ｜ P 242 -6,048
仓位参考: Max Pain 262 ｜ Call Wall 291（+9.1%，弱）（OI 9.4k） ｜ Put Wall 249（-6.7%，弱）（OI 14.8k）
量化解读： 存量 Put 重｜ATM IV 12.6%｜历史 Rank 42%（近端代理）｜IV/RV 0.60×（近似）｜净 delta 敞口 负 11,995 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/IWM_evening.json