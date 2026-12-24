# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔵 **期限 OI 集中**: 01-08 50C ΔOI +6,228 占该期限总 OI 30.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## MP---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 37.65 → 收盘 41.56（+10.4%） ｜ 今日高 41.90 ｜ 低 36.80 ｜ 昨收 40.08 → 收盘 41.56（+3.7%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-31，窗口结束前不做对错判定）

Options: P/C成交量 0.62 | OI比 0.65 | ATM IV 135.4% | Skew 22.2pp | Term 0.51 | ExpMove ±8.9%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.51，近月 IV 高于远月）｜保护溢价显著（Skew 22.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.65）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±8.9% ｜ 01-08（15D）±11.7% ｜ 01-15（22D）±14.8% ｜ 01-22（29D）±21.3%
   ⇒ IV–VIX Spread: +120.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 11,012,342 | GEX Change vs 上次快照 4,223,898 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 88%（带内） ｜ IV 有效性: VALID 248 / LOW 90 / INVALID 270
结构观察区: NO_CROSS
Put Wall 40（弱结构｜现价高于该位 3.9%）
最近结构参考: Put Wall 40（现价高于该位 3.9%）
量化视角： 正 Gamma（1101万，无历史分位）｜正 Gamma 增强（+422万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 38（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 39.0P — Vol 114 | 最新价 $2.70 | OI 0→1989 (ΔOI +1989张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1989张（前日OI缺失），值得跟踪（方向未知）
01-15 39.5C — Vol 51 | 最新价 $3.21 | OI 0→1791 (ΔOI +1791张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1791张（前日OI缺失），值得跟踪（方向未知）
01-08 50.0C — Vol 6,906 | 最新价 $0.41 | OI 95→1776 (ΔOI +1681张) | ΔOI/Volume 24.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1681张（+1769.5% vs前日OI），连续性待观察（方向未知）
12-31 45.0C — Vol 2,334 | 最新价 $0.51 | OI 312→1575 (ΔOI +1263张) | ΔOI/Volume 54.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1263张（+404.8% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 6,724 张（Put 1,989 / Call 4,735），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +7.5k / P +3.8k ｜ Activity HIGH ｜ 7D
01-08  C +13.1k / P +0.4k ｜ Activity HIGH ｜ 15D
01-15  C +13.5k / P +1.3k ｜ Activity HIGH ｜ 22D
01-22  C +0.8k / P +84 ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 17.9k / P 7.0k，今日变化ΔOI: C +7.5k / P +3.8k，平值价格ATM: C $1.99 / P $1.71 ｜ ATM IV 80.0%，净 delta 敞口 118k shares
仓位参考: Max Pain 38 ｜ Call Wall 45（+8.3%，弱）（OI 2.0k） ｜ Put Wall 44（+5.9%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 80.0%｜历史 Rank 98%（近端代理）｜IV/RV 1.06×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 118,340 股

📆 01-08 Forward Structure
存量OI: C 17.6k / P 2.8k，今日变化ΔOI: C +13.1k / P +0.4k，平值价格ATM: C $2.22 / P $2.62 ｜ ATM IV 74.4%，净 delta 敞口 328k shares
Top ΔOI: C 50 +6,228 ｜ C 45 +5,795 ｜ C 37 +340
仓位参考: Max Pain 38 ｜ Call Wall 45（+8.3%，弱）（OI 6.1k） ｜ Put Wall 42（+1.1%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 74.4%｜历史 Rank 98%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 327,910 股

📆 01-15 Forward Structure
存量OI: C 128.5k / P 66.6k，今日变化ΔOI: C +13.5k / P +1.3k，平值价格ATM: C $2.84 / P $3.30 ｜ ATM IV 71.1%，净 delta 敞口 282k shares
Top ΔOI: C 45 +4,228 ｜ C 50 +3,745 ｜ C 60 +3,002
仓位参考: Max Pain 40 ｜ Call Wall 45（+8.3%，弱）（OI 11.2k） ｜ Put Wall 40（-3.8%，弱）（OI 9.9k）
量化解读： 存量 Call 重｜ATM IV 71.1%｜历史 Rank 98%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 281,753 股

📆 01-22 Forward Structure
存量OI: C 2.9k / P 0.8k，今日变化ΔOI: C +0.8k / P +84，平值价格ATM: C $3.00 / P $5.86 ｜ ATM IV 68.9%，净 delta 敞口 32k shares
Top ΔOI: C 29 +180
仓位参考: Max Pain 38 ｜ Call Wall 39（-6.2%，弱）（OI 0.5k） ｜ Put Wall 39（-6.2%）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 68.9%｜历史 Rank 98%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 正 32,058 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol LOW（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/MP_evening.json