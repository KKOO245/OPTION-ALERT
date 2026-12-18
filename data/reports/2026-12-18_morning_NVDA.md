# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $726.64 ｜ QQQ $675.74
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
🟡 **近现价集中开仓**: 12-21 140C ΔOI +6,033（距现价 +3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-23 180C ΔOI +18,370 占该期限总 OI 18.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 137.77 → 今开 137.65（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 137.69 ｜ 低 134.57

Options: P/C成交量 0.54 | OI比 0.63 | ATM IV 77.4% | Skew 2.1pp | Term 0.70 | ExpMove ±3.3%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价中性（Skew 2.1pp）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.54×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-21（3D）±3.3% ｜ 12-23（5D）±5.1% ｜ 12-24（6D）±0.0% ｜ 12-28（10D）±6.5%
   ⇒ IV–VIX Spread: +57.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 252,092,482 | GEX Change vs 上次快照 -12,191,337 | Flip: Primary Flip: 128.55（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 1216 / LOW 288 / INVALID 1450
结构观察区: Primary Flip 128.55（全链重定价，覆盖 94%）
最近结构参考: Flip 129（现价高于该位 5.4%）
量化视角： 正 Gamma（2.52亿，无历史分位）｜正 Gamma 减弱（1219万）｜现价位于 Flip 上方 5.45%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 134（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 129（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-23 180.0C — Vol 21,985 | 最新价 $0.12 | OI 358→18728 (ΔOI +18370张) | ΔOI/Volume 83.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18370张（+5131.3% vs前日OI），连续性待观察（方向未知）
12-18 130.0P — Vol 110,708 | 最新价 $0.22 | OI 30519→46675 (ΔOI +16156张) | ΔOI/Volume 14.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16156张（+52.9% vs前日OI），连续性待观察（方向未知）
12-18 150.0C — Vol 64,167 | 最新价 $0.13 | OI 48302→63006 (ΔOI +14704张) | ΔOI/Volume 22.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14704张（+30.4% vs前日OI），连续性待观察（方向未知）
12-18 195.0C — Vol 15,661 | 最新价 $0.02 | OI 27195→40894 (ΔOI +13699张) | ΔOI/Volume 87.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13699张（+50.4% vs前日OI），连续性待观察（方向未知）
12-18 145.0C — Vol 69,928 | 最新价 $0.38 | OI 27419→40594 (ΔOI +13175张) | ΔOI/Volume 18.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13175张（+48.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 76,104 张（Put 16,156 / Call 59,948），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 2419.3k / P 1522.5k，今日成交量: C 311.0k / P 167.1k，平值价格ATM: C $0.44 / P $0.56 ｜ ATM IV 77.4%，预期波动 ±0.7%，Max Pain 134
Top ΔOI: P 160 -21,931 ｜ P 130 +16,156 ｜ C 150 +14,704

📆 Forward Expiration Structure

12-21  C +36.8k / P +23.9k ｜ Activity HIGH ｜ 3D
12-23  C +30.6k / P +6.8k ｜ Activity HIGH ｜ 5D
12-24  C +24.2k / P +37.7k ｜ Activity HIGH ｜ 6D
12-28  C +6.2k / P +2.3k ｜ Activity HIGH ｜ 10D

📆 12-21 Forward Structure
存量OI: C 107.3k / P 64.8k，今日变化ΔOI: C +36.8k / P +23.9k，平值价格ATM: C $2.08 / P $2.43 ｜ ATM IV 44.0%，净 delta 敞口 -283k shares
Top ΔOI: C 150 +7,848 ｜ C 140 +6,033 ｜ C 145 +5,499
仓位参考: Max Pain 129 ｜ Call Wall 140（+3.3%，弱）（OI 12.0k） ｜ Put Wall 130（-4.1%，弱）（OI 3.7k）
量化解读： 存量 Call 重｜ATM IV 44.0%｜历史 Rank 88%（近端代理）｜IV/RV 0.60×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 283,475 股

📆 12-23 Forward Structure
存量OI: C 73.9k / P 27.8k，今日变化ΔOI: C +30.6k / P +6.8k，平值价格ATM: C $3.26 / P $3.65 ｜ ATM IV 52.4%，净 delta 敞口 116k shares
Top ΔOI: C 180 +18,370 ｜ C 135 +3,244
仓位参考: Max Pain 126 ｜ Call Wall 140（+3.3%，弱）（OI 6.0k） ｜ Put Wall 130（-4.1%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 52.4%｜历史 Rank 88%（近端代理）｜IV/RV 0.72×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 116,194 股

📆 12-24 Forward Structure
存量OI: C 328.5k / P 184.6k，今日变化ΔOI: C +24.2k / P +37.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 19.4%，净 delta 敞口 -1.4M shares
Top ΔOI: P 130 +8,940 ｜ C 140 +8,729 ｜ C 145 +6,193
仓位参考: Max Pain 130 ｜ Call Wall 140（+3.3%，弱）（OI 24.0k） ｜ Put Wall 130（-4.1%，弱）（OI 14.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 19.4%｜历史 Rank 88%（近端代理）｜IV/RV 0.27×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,416,408 股

📆 12-28 Forward Structure
存量OI: C 14.5k / P 7.2k，今日变化ΔOI: C +6.2k / P +2.3k，平值价格ATM: C $4.10 / P $4.65 ｜ ATM IV 48.0%，净 delta 敞口 76k shares
Top ΔOI: C 140 +825
仓位参考: Max Pain 125 ｜ Call Wall 140（+3.3%，弱）（OI 1.4k） ｜ Put Wall 122（-10.0%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 48.0%｜历史 Rank 88%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 正 75,584 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/NVDA_morning.json