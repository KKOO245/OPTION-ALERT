# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $718.86 ｜ QQQ $668.84
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 95C ΔOI +5,401（距现价 +2.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 92.87 → 今开 89.86（-3.2%） | 较昨收变动（含盘初走势） ｜ 今日高 93.31 ｜ 低 89.82

Options: P/C成交量 0.92 | OI比 0.34 | ATM IV 91.8% | Skew -14.4pp | Term 0.82 | ExpMove ±7.0%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜Put 保护异常便宜（Skew -14.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.34）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.92×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.34×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±7.0% ｜ 12-31（13D）±10.8% ｜ 01-08（21D）±13.0% ｜ 01-15（28D）±16.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 8,600,519 | GEX Change vs 上次快照 15,882,208 | Flip: Primary Flip: 88.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 86%（带内） ｜ IV 有效性: VALID 374 / LOW 223 / INVALID 463
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 88.73（全链重定价，覆盖 86%）
最近结构参考: Flip 89（现价高于该位 4.1%）
量化视角： 正 Gamma（860万，无历史分位）｜由负转正（+1588万）｜现价位于 Flip 上方 4.11%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 99（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 89（全链重定价，覆盖 86%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 95.0C — Vol 6,116 | 最新价 $3.05 | OI 697→6098 (ΔOI +5401张) | ΔOI/Volume 88.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5401张（+774.9% vs前日OI），连续性待观察（方向未知）
12-24 99.0C — Vol 5,238 | 最新价 $1.77 | OI 171→5266 (ΔOI +5095张) | ΔOI/Volume 97.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5095张（+2979.5% vs前日OI），连续性待观察（方向未知）
12-31 92.0C — Vol 2,367 | 最新价 $5.95 | OI 63→2261 (ΔOI +2198张) | ΔOI/Volume 92.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2198张（+3488.9% vs前日OI），连续性待观察（方向未知）
12-24 93.0C — Vol 2,359 | 最新价 $3.70 | OI 129→2238 (ΔOI +2109张) | ΔOI/Volume 89.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2109张（+1634.9% vs前日OI），连续性待观察（方向未知）
12-24 97.0C — Vol 2,085 | 最新价 $2.35 | OI 118→2150 (ΔOI +2032张) | ΔOI/Volume 97.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2032张（+1722.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 16,835 张（Put 0 / Call 16,835），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 189.4k / P 65.0k，今日成交量: C 4.7k / P 4.3k，平值价格ATM: C $0.61 / P $1.31 ｜ ATM IV 91.8%，预期波动 ±2.1%，Max Pain 99
Top ΔOI: P 110 -3,161 ｜ C 108 +1,828 ｜ C 95 +730

📆 Forward Expiration Structure

12-24  C +21.0k / P +4.7k ｜ Activity HIGH ｜ 6D
12-31  C +3.6k / P +0.2k ｜ Activity HIGH ｜ 13D
01-08  C +0.3k / P +0.5k ｜ Activity MEDIUM △ ｜ 21D
01-15  C +2.0k / P -0.5k ｜ Activity MEDIUM △ ｜ 28D

📆 12-24 Forward Structure
存量OI: C 44.9k / P 22.8k，今日变化ΔOI: C +21.0k / P +4.7k，平值价格ATM: C $3.07 / P $3.37 ｜ ATM IV 70.3%，净 delta 敞口 495k shares
Top ΔOI: C 95 +5,401 ｜ C 99 +5,095 ｜ C 93 +2,109
仓位参考: Max Pain 90 ｜ Call Wall 95（+2.8%，弱）（OI 6.1k） ｜ Put Wall 90（-2.6%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 70.3%｜历史 Rank 80%（近端代理）｜IV/RV 0.93×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 495,470 股

📆 12-31 Forward Structure
存量OI: C 14.6k / P 9.9k，今日变化ΔOI: C +3.6k / P +0.2k，平值价格ATM: C $4.75 / P $5.18 ｜ ATM IV 72.1%，净 delta 敞口 125k shares
Top ΔOI: C 92 +2,198
仓位参考: Max Pain 93 ｜ Call Wall 92（-0.4%，弱）（OI 2.3k） ｜ Put Wall 100（+8.2%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 72.1%｜历史 Rank 80%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 正 124,900 股

01-08（MEDIUM △）Top ΔOI: 95C +101
01-08（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 95（+2.8%）（OI 1.4k） ｜ Put Wall 90（-2.6%，弱）（OI 0.5k）

01-15（MEDIUM △）仓位参考: Max Pain 120 ｜ Call Wall 100（+8.2%，弱）（OI 3.3k） ｜ Put Wall 85（-8.0%，弱）（OI 4.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/COIN_morning.json