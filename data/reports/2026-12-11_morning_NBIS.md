# 期权晨报 2026-12-11（快照 10:20 ET）

📊 市场环境

SPY $704.45 ｜ QQQ $637.85
VIX 25.71 ↓2.0%（5D +18.6%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.0（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔵 **期限 OI 集中**: 01-08 90P ΔOI +861 占该期限总 OI 16.5%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 90.23 → 今开 91.01（+0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 91.11 ｜ 低 82.78

Options: P/C成交量 1.21 | OI比 0.63 | ATM IV 187.8% | Skew 9.8pp | Term 0.64 | ExpMove ±14.8%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.64，近月 IV 高于远月）｜保护溢价显著（Skew 9.8pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.63）+ 当日成交偏 Put（P/C量 1.21）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.21×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±14.8% ｜ 12-24（13D）±18.6% ｜ 12-31（20D）±22.1% ｜ 01-08（28D）±25.0%
   ⇒ IV–VIX Spread: +162.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -10,545,514 | GEX Change vs 上次快照 -2,826,350 | Flip: Primary Flip: 92.23（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 570 / LOW 127 / INVALID 247
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 92.23（全链重定价，覆盖 98%）
最近结构参考: Flip 92（现价低于该位 8.3%）
量化视角： 负 Gamma（1055万，无历史分位）｜负 Gamma 加深（283万）｜现价位于 Flip 下方 8.25%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 100.0C — Vol 10,343 | 最新价 $0.39 | OI 2551→5167 (ΔOI +2616张) | ΔOI/Volume 25.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2616张（+102.5% vs前日OI），连续性待观察（方向未知）
12-11 160.0C — Vol 2,637 | 最新价 $0.01 | OI 788→3387 (ΔOI +2599张) | ΔOI/Volume 98.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2599张（+329.8% vs前日OI），连续性待观察（方向未知）
12-18 95.0C — Vol 3,446 | 最新价 $5.25 | OI 1871→4223 (ΔOI +2352张) | ΔOI/Volume 68.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2352张（+125.7% vs前日OI），连续性待观察（方向未知）
01-15 100.0C — Vol 2,245 | 最新价 $9.35 | OI 6211→7293 (ΔOI +1082张) | ΔOI/Volume 48.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1082张（+17.4% vs前日OI），连续性待观察（方向未知）
01-08 90.0P — Vol 1,031 | 最新价 $11.39 | OI 212→1073 (ΔOI +861张) | ΔOI/Volume 83.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增861张（+406.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 9,510 张（Put 861 / Call 8,649），跨 4 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 63.2k / P 40.0k，今日成交量: C 14.3k / P 14.1k，平值价格ATM: C $1.63 / P $1.78 ｜ ATM IV 187.8%，预期波动 ±4.0%，Max Pain 95
Top ΔOI: C 100 +2,616 ｜ C 160 +2,599 ｜ C 110 -870

📆 Forward Expiration Structure

12-18  C +7.4k / P -7.1k ｜ Activity HIGH ｜ 7D
12-24  C +1.3k / P +1.1k ｜ Activity HIGH ｜ 13D
12-31  C +0.8k / P +0.6k ｜ Activity HIGH ｜ 20D
01-08  C +0.3k / P +1.0k ｜ Activity HIGH ｜ 28D

📆 12-18 Forward Structure
存量OI: C 181.6k / P 113.8k，今日变化ΔOI: C +7.4k / P -7.1k，平值价格ATM: C $6.00 / P $6.51 ｜ ATM IV 135.3%，净 delta 敞口 1.0M shares
Top ΔOI: P 160 -2,524 ｜ C 95 +2,352 ｜ P 170 -2,241
仓位参考: Max Pain 107 ｜ Put Wall 80（-5.5%，弱）（OI 8.5k）
量化解读： 存量 Call 重｜ATM IV 135.3%｜历史 Rank 98%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,028,175 股

📆 12-24 Forward Structure
存量OI: C 14.3k / P 9.7k，今日变化ΔOI: C +1.3k / P +1.1k，平值价格ATM: C $7.32 / P $8.40 ｜ ATM IV 124.6%，净 delta 敞口 4k shares
Top ΔOI: P 85 +448 ｜ C 105 +412 ｜ P 72 +200
仓位参考: Max Pain 105 ｜ Call Wall 90（+6.4%，弱）（OI 0.4k） ｜ Put Wall 87（+2.8%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 124.6%｜历史 Rank 98%（近端代理）｜IV/RV 0.87×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,856 股

📆 12-31 Forward Structure
存量OI: C 14.1k / P 8.0k，今日变化ΔOI: C +0.8k / P +0.6k，平值价格ATM: C $8.90 / P $9.80 ｜ ATM IV 119.7%，净 delta 敞口 11k shares
Top ΔOI: P 60 +560 ｜ C 110 +273
仓位参考: Max Pain 100 ｜ Put Wall 85（+0.4%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 119.7%｜历史 Rank 98%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 正 10,696 股

📆 01-08 Forward Structure
存量OI: C 2.4k / P 2.8k，今日变化ΔOI: C +0.3k / P +1.0k，平值价格ATM: C $10.60 / P $10.56 ｜ ATM IV 119.8%，净 delta 敞口 -39k shares
Top ΔOI: P 90 +861
仓位参考: Max Pain 100 ｜ Call Wall 90（+6.4%，弱）（OI 0.1k） ｜ Put Wall 90（+6.4%）（OI 1.1k）
量化解读： 存量两侧均衡｜ATM IV 119.8%｜历史 Rank 98%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 负 38,552 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/NBIS_morning.json