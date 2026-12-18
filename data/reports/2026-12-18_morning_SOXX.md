# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $718.86 ｜ QQQ $668.60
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
🟡 **近现价集中开仓**: 12-31 149C ΔOI +1,306（距现价 +3.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SOXX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 148.78 → 今开 145.65（-2.1%） | 较昨收变动（含盘初走势） ｜ 今日高 146.85 ｜ 低 143.20

Options: P/C成交量 1.00 | OI比 0.54 | ATM IV 76.3% | Skew 16.3pp | Term 0.66 | ExpMove ±5.5%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.66，近月 IV 高于远月）｜保护溢价显著（Skew 16.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.54）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.00×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±5.5% ｜ 12-31（13D）±7.8% ｜ 01-08（21D）±11.2% ｜ 01-15（28D）±11.2%
   ⇒ IV–VIX Spread: +56.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 95,919,819 | GEX Change vs 上次快照 15,569,511 | Flip: Primary Flip: 133.45（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 502 / LOW 318 / INVALID 506
结构观察区: Primary Flip 133.45（全链重定价，覆盖 90%）
最近结构参考: Flip 133（现价高于该位 7.8%）
量化视角： 正 Gamma（9592万，无历史分位）｜正 Gamma 增强（+1557万）｜现价位于 Flip 上方 7.75%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 142（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 90%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 150.0C — Vol 8,362 | 最新价 $8.26 | OI 20725→26564 (ΔOI +5839张) | ΔOI/Volume 69.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5839张（+28.2% vs前日OI），连续性待观察（方向未知）
12-31 125.0P — Vol 2,643 | 最新价 $0.65 | OI 1189→3162 (ΔOI +1973张) | ΔOI/Volume 74.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1973张（+165.9% vs前日OI），连续性待观察（方向未知）
12-18 143.0P — Vol 1,705 | 最新价 $0.55 | OI 3→1462 (ΔOI +1459张) | ΔOI/Volume 85.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1459张（+48633.3% vs前日OI），连续性待观察（方向未知）
12-31 149.0C — Vol 2,017 | 最新价 $5.35 | OI 539→1845 (ΔOI +1306张) | ΔOI/Volume 64.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1306张（+242.3% vs前日OI），连续性待观察（方向未知）
12-24 155.0C — Vol 1,426 | 最新价 $1.77 | OI 555→1654 (ΔOI +1099张) | ΔOI/Volume 77.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1099张（+198.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 11,676 张（Put 3,432 / Call 8,244），跨 4 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 299.3k / P 163.0k，今日成交量: C 4.1k / P 4.1k，平值价格ATM: C $1.12 / P $1.25 ｜ ATM IV 76.3%，预期波动 ±1.7%，Max Pain 142
Top ΔOI: P 141 -2,763 ｜ C 145 -2,493 ｜ P 143 +1,459

📆 Forward Expiration Structure

12-24  C +2.1k / P +0.2k ｜ Activity MEDIUM △ ｜ 6D
12-31  C +2.1k / P +2.8k ｜ Activity HIGH ｜ 13D
01-08  C +0.1k / P +0.3k ｜ Activity LOW ｜ 21D
01-15  C +7.1k / P -3.5k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 36.9k / P 33.3k，今日变化ΔOI: C +2.1k / P +0.2k，平值价格ATM: C $4.94 / P $3.00 ｜ ATM IV 47.9%，净 delta 敞口 -12k shares
Top ΔOI: C 155 +1,099 ｜ P 135 +303
仓位参考: Max Pain 131 ｜ Call Wall 139（-3.3%）（OI 15.0k）
量化解读： 存量两侧均衡｜ATM IV 47.9%｜历史 Rank 95%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 12,427 股

📆 12-31 Forward Structure
存量OI: C 19.7k / P 15.9k，今日变化ΔOI: C +2.1k / P +2.8k，平值价格ATM: C $6.60 / P $4.61 ｜ ATM IV 48.0%，净 delta 敞口 -5k shares
Top ΔOI: P 125 +1,973 ｜ C 149 +1,306 ｜ C 160 +652
仓位参考: Max Pain 140 ｜ Call Wall 140（-2.6%，弱）（OI 3.3k） ｜ Put Wall 135（-6.1%，弱）（OI 4.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 48.0%｜历史 Rank 95%（近端代理）｜IV/RV 0.65×（近似）｜净 delta 敞口 负 5,492 股

01-08（Activity LOW）仓位参考: Max Pain 138 ｜ Call Wall 143（-0.5%，弱）（OI 0.3k）

📆 01-15 Forward Structure
存量OI: C 479.0k / P 303.6k，今日变化ΔOI: C +7.1k / P -3.5k，平值价格ATM: C $9.20 / P $6.87 ｜ ATM IV 50.3%，净 delta 敞口 373k shares
Top ΔOI: C 150 +5,839 ｜ P 123 -1,444 ｜ P 153 -1,315
仓位参考: Max Pain 142 ｜ Call Wall 141.67（-1.5%，弱）（OI 72.2k） ｜ Put Wall 150（+4.3%，弱）（OI 12.8k）
量化解读： 存量 Call 重｜ATM IV 50.3%｜历史 Rank 95%（近端代理）｜IV/RV 0.68×（近似）｜净 delta 敞口 正 373,325 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/SOXX_morning.json