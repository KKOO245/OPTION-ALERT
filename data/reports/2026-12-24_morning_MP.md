# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔵 **期限 OI 集中**: 01-08 50C ΔOI +6,228 占该期限总 OI 30.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## MP---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 40.08 → 今开 37.65（-6.1%） | 较昨收变动（含盘初走势） ｜ 今日高 39.55 ｜ 低 36.80

Options: P/C成交量 1.78 | OI比 0.65 | ATM IV 147.2% | Skew 12.0pp | Term 0.44 | ExpMove ±7.6%（近端） | Rank 99%
量化视角： IV 历史高位（Rank 99%，期权偏贵）｜期限结构倒挂（Term 0.44，近月 IV 高于远月）｜保护溢价显著（Skew 12.0pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.65）+ 当日成交偏 Put（P/C量 1.78）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.78×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±7.6% ｜ 01-08（15D）±9.7% ｜ 01-15（22D）±14.6% ｜ 01-22（29D）±14.9%
   ⇒ IV–VIX Spread: +132.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 6,788,444 | GEX Change vs 上次快照 940,280 | Flip: Primary Flip: 35.70（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 267 / LOW 99 / INVALID 242
结构观察区: Primary Flip 35.70（全链重定价，覆盖 91%）
Put Wall 40（弱结构｜现价低于该位 3.9%）
最近结构参考: Put Wall 40（现价低于该位 3.9%）
量化视角： 正 Gamma（679万，无历史分位）｜正 Gamma 增强（+94万）｜现价位于 Flip 上方 7.69%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 38（MaxPain，仅结算参考）；上方 40（Put Wall，弱结构）。
• Gamma 区域：切换参考 36（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 50.0C — Vol 6,906 | 最新价 $0.41 | OI 1776→8004 (ΔOI +6228张) | ΔOI/Volume 90.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6228张（+350.7% vs前日OI），连续性待观察（方向未知）
01-08 45.0C — Vol 6,427 | 最新价 $1.06 | OI 285→6080 (ΔOI +5795张) | ΔOI/Volume 90.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5795张（+2033.3% vs前日OI），连续性待观察（方向未知）
01-15 45.0C — Vol 9,337 | 最新价 $1.55 | OI 7018→11246 (ΔOI +4228张) | ΔOI/Volume 45.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4228张（+60.2% vs前日OI），连续性待观察（方向未知）
01-15 50.0C — Vol 9,460 | 最新价 $0.75 | OI 7679→11424 (ΔOI +3745张) | ΔOI/Volume 39.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3745张（+48.8% vs前日OI），连续性待观察（方向未知）
01-15 60.0C — Vol 4,585 | 最新价 $0.16 | OI 3920→6922 (ΔOI +3002张) | ΔOI/Volume 65.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3002张（+76.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 22,998 张（Put 0 / Call 22,998），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 18.9k / P 12.2k，今日成交量: C 2.3k / P 4.1k，平值价格ATM: C $0.38 / P $0.43 ｜ ATM IV 147.2%，预期波动 ±2.1%，Max Pain 38
Top ΔOI: P 39 +1,042 ｜ C 36 +947 ｜ C 45 +574

📆 Forward Expiration Structure

12-31  C +7.5k / P +3.8k ｜ Activity HIGH ｜ 7D
01-08  C +13.1k / P +0.4k ｜ Activity HIGH ｜ 15D
01-15  C +13.5k / P +1.3k ｜ Activity HIGH ｜ 22D
01-22  C +0.8k / P +84 ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 17.9k / P 7.0k，今日变化ΔOI: C +7.5k / P +3.8k，平值价格ATM: C $1.37 / P $1.55 ｜ ATM IV 65.2%，净 delta 敞口 2k shares
Top ΔOI: P 36 +998
仓位参考: Max Pain 38 ｜ Call Wall 40（+4.0%，弱）（OI 1.4k） ｜ Put Wall 36（-6.4%）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 65.2%｜历史 Rank 99%（近端代理）｜IV/RV 0.86×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,441 股

📆 01-08 Forward Structure
存量OI: C 17.6k / P 2.8k，今日变化ΔOI: C +13.1k / P +0.4k，平值价格ATM: C $1.71 / P $2.01 ｜ ATM IV 61.3%，净 delta 敞口 155k shares
Top ΔOI: C 50 +6,228 ｜ C 45 +5,795 ｜ C 37 +340
仓位参考: Max Pain 38 ｜ Put Wall 42（+9.2%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 61.3%｜历史 Rank 99%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 正 154,625 股

📆 01-15 Forward Structure
存量OI: C 128.5k / P 66.6k，今日变化ΔOI: C +13.5k / P +1.3k，平值价格ATM: C $2.87 / P $2.75 ｜ ATM IV 65.3%，净 delta 敞口 114k shares
Top ΔOI: C 45 +4,228 ｜ C 50 +3,745
仓位参考: Max Pain 40 ｜ Call Wall 40（+4.0%，弱）（OI 9.8k） ｜ Put Wall 40（+4.0%，弱）（OI 9.9k）
量化解读： 存量 Call 重｜ATM IV 65.3%｜历史 Rank 99%（近端代理）｜IV/RV 0.87×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 114,473 股

📆 01-22 Forward Structure
存量OI: C 2.9k / P 0.8k，今日变化ΔOI: C +0.8k / P +84，平值价格ATM: C $2.70 / P $3.02 ｜ ATM IV 64.2%，净 delta 敞口 24k shares
Top ΔOI: C 29 +180
仓位参考: Max Pain 38 ｜ Call Wall 39（+1.4%，弱）（OI 0.5k） ｜ Put Wall 39（+1.4%）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 64.2%｜历史 Rank 99%（近端代理）｜IV/RV 0.85×（近似）｜净 delta 敞口 正 24,369 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/MP_morning.json