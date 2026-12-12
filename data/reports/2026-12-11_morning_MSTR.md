# 期权晨报 2026-12-11（快照 11:06 ET）

📊 市场环境

SPY $707.90 ｜ QQQ $640.57
VIX 24.00 ↓8.5%（5D +10.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 16:06） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 64.33 → 今开 63.94（-0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 64.00 ｜ 低 60.49

Options: P/C成交量 0.98 | OI比 0.89 | ATM IV 119.0% | Skew 11.6pp | Term 0.82 | ExpMove ±11.7%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜保护溢价显著（Skew 11.6pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.98×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.89×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（7D）±11.7% ｜ 12-24（13D）±15.7% ｜ 12-31（20D）±18.3% ｜ 01-08（28D）±21.4%
   ⇒ IV–VIX Spread: +95.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -26,804,456 | GEX Change vs 上次快照 -1,636,813 | Flip: Primary Flip: 64.78（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 494 / LOW 296 / INVALID 378
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 64.78（全链重定价，覆盖 94%）
最近结构参考: Flip 65（现价低于该位 4.6%）
量化视角： 负 Gamma（2680万，无历史分位）｜负 Gamma 加深（164万）｜现价位于 Flip 下方 4.65%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 68（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 65（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 68.0C — Vol 33,913 | 最新价 $2.59 | OI 705→33794 (ΔOI +33089张) | ΔOI/Volume 97.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增33089张（+4693.5% vs前日OI），连续性待观察（方向未知）
12-18 73.0C — Vol 19,274 | 最新价 $1.25 | OI 2527→18990 (ΔOI +16463张) | ΔOI/Volume 85.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16463张（+651.5% vs前日OI），连续性待观察（方向未知）
12-18 35.0P — Vol 17,300 | 最新价 $0.13 | OI 9868→25511 (ΔOI +15643张) | ΔOI/Volume 90.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15643张（+158.5% vs前日OI），连续性待观察（方向未知）
12-18 72.0C — Vol 15,358 | 最新价 $1.41 | OI 1936→15898 (ΔOI +13962张) | ΔOI/Volume 90.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13962张（+721.2% vs前日OI），连续性待观察（方向未知）
12-11 73.0C — Vol 4,711 | 最新价 $0.08 | OI 4897→7769 (ΔOI +2872张) | ΔOI/Volume 61.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2872张（+58.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 82,029 张（Put 15,643 / Call 66,386），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 214.7k / P 191.1k，今日成交量: C 72.0k / P 70.8k，平值价格ATM: C $0.71 / P $0.79 ｜ ATM IV 119.0%，预期波动 ±2.4%，Max Pain 68
Top ΔOI: C 75 -19,711 ｜ C 80 -17,795 ｜ C 74 -14,257

📆 Forward Expiration Structure

12-18  C +68.1k / P +8.0k ｜ Activity HIGH ｜ 7D
12-24  C +0.5k / P +2.4k ｜ Activity HIGH ｜ 13D
12-31  C +2.9k / P +2.8k ｜ Activity MEDIUM △ ｜ 20D
01-08  C +0.2k / P +1.1k ｜ Activity MEDIUM △ ｜ 28D

📆 12-18 Forward Structure
存量OI: C 376.0k / P 267.2k，今日变化ΔOI: C +68.1k / P +8.0k，平值价格ATM: C $3.56 / P $3.65 ｜ ATM IV 103.1%，净 delta 敞口 3.0M shares
Top ΔOI: C 68 +33,089 ｜ C 73 +16,463 ｜ P 35 +15,643
仓位参考: Max Pain 72 ｜ Put Wall 60（-2.9%，弱）（OI 12.3k）
量化解读： 存量 Call 重｜ATM IV 103.1%｜历史 Rank 89%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,963,395 股

📆 12-24 Forward Structure
存量OI: C 22.9k / P 52.8k，今日变化ΔOI: C +0.5k / P +2.4k，平值价格ATM: C $4.85 / P $4.85 ｜ ATM IV 99.8%，净 delta 敞口 107k shares
Top ΔOI: P 50 +1,055 ｜ P 55 +911 ｜ C 66 -895
仓位参考: Max Pain 72 ｜ Call Wall 65（+5.2%）（OI 2.9k） ｜ Put Wall 60（-2.9%，弱）（OI 5.1k）
量化解读： 存量 Put 重｜ATM IV 99.8%｜历史 Rank 89%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 106,699 股

12-31（MEDIUM △）Top ΔOI: 65C +2,451 ｜ 45P +1,499
12-31（MEDIUM △）仓位参考: Max Pain 80 ｜ Call Wall 65（+5.2%，弱）（OI 2.7k）

01-08（MEDIUM △）Top ΔOI: 50P +332
01-08（MEDIUM △）仓位参考: Max Pain 65 ｜ Call Wall 65（+5.2%）（OI 5.6k） ｜ Put Wall 65（+5.2%，弱）（OI 1.6k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/MSTR_morning.json