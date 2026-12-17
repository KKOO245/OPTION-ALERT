# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $712.07 ｜ QQQ $658.35
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.5（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 127.5% vs 12-24 102.8%（差 +24.7pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 58C ΔOI +10,216（距现价 -1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-31 40P ΔOI +10,374 占该期限总 OI 10.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 53.63 → 今开 56.67（+5.7%） | 较昨收变动（含盘初走势） ｜ 今日高 58.70 ｜ 低 56.42

Options: P/C成交量 0.71 | OI比 0.59 | ATM IV 127.5% | Skew 3.8pp | Term 0.77 | ExpMove ±6.1%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价中性（Skew 3.8pp）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.71×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±6.1% ｜ 12-24（7D）±11.4% ｜ 12-31（14D）±15.8% ｜ 01-08（22D）±19.4%
   ⇒ IV–VIX Spread: +106.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -9,056,740 | GEX Change vs 上次快照 26,861,808 | Flip: Primary Flip: 59.98（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 483 / LOW 208 / INVALID 489
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 59.98（全链重定价，覆盖 100%）
最近结构参考: Flip 60（现价低于该位 2.3%）
量化视角： 负 Gamma（906万，无历史分位）｜负 Gamma 缓解（+2686万）｜现价位于 Flip 下方 2.27%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 64（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 60（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 54.0C — Vol 13,520 | 最新价 $3.45 | OI 1→11399 (ΔOI +11398张) | ΔOI/Volume 84.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11398张（+1139800.0% vs前日OI），连续性待观察（方向未知）
12-31 40.0P — Vol 13,623 | 最新价 $0.86 | OI 5806→16180 (ΔOI +10374张) | ΔOI/Volume 76.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10374张（+178.7% vs前日OI），连续性待观察（方向未知）
12-24 58.0C — Vol 10,826 | 最新价 $1.83 | OI 316→10532 (ΔOI +10216张) | ΔOI/Volume 94.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10216张（+3232.9% vs前日OI），连续性待观察（方向未知）
12-24 55.0C — Vol 11,369 | 最新价 $2.95 | OI 129→10171 (ΔOI +10042张) | ΔOI/Volume 88.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10042张（+7784.5% vs前日OI），连续性待观察（方向未知）
01-15 40.0P — Vol 19,928 | 最新价 $1.89 | OI 13904→21208 (ΔOI +7304张) | ΔOI/Volume 36.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7304张（+52.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 49,334 张（Put 17,678 / Call 31,656），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -38.5k / P -13.2k ｜ Activity HIGH ｜ 1D
12-24  C +42.2k / P +10.7k ｜ Activity HIGH ｜ 7D
12-31  C +3.5k / P +12.1k ｜ Activity HIGH ｜ 14D
01-08  C +0.7k / P +4.3k ｜ Activity HIGH ｜ 22D

📆 12-18 Forward Structure
存量OI: C 476.1k / P 282.8k，今日变化ΔOI: C -38.5k / P -13.2k，平值价格ATM: C $1.47 / P $2.08 ｜ ATM IV 127.5%，净 delta 敞口 3.3M shares
Top ΔOI: C 64 -17,044 ｜ C 68 -12,425
仓位参考: Max Pain 64 ｜ Call Wall 64（+9.2%，弱）（OI 8.1k） ｜ Put Wall 60（+2.3%，弱）（OI 14.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 127.5%｜历史 Rank 92%（近端代理）｜IV/RV 1.36×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,319,073 股

📆 12-24 Forward Structure
存量OI: C 75.8k / P 76.3k，今日变化ΔOI: C +42.2k / P +10.7k，平值价格ATM: C $3.15 / P $3.56 ｜ ATM IV 102.8%，净 delta 敞口 2.7M shares
Top ΔOI: C 54 +11,398 ｜ C 58 +10,216 ｜ C 55 +10,042
仓位参考: Max Pain 55 ｜ Call Wall 54（-7.9%，弱）（OI 11.4k） ｜ Put Wall 55（-6.2%，弱）（OI 6.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 102.8%｜历史 Rank 92%（近端代理）｜IV/RV 1.10×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,659,515 股

📆 12-31 Forward Structure
存量OI: C 30.3k / P 65.9k，今日变化ΔOI: C +3.5k / P +12.1k，平值价格ATM: C $4.28 / P $5.00 ｜ ATM IV 97.0%，净 delta 敞口 145k shares
Top ΔOI: P 40 +10,374 ｜ P 60 +775
仓位参考: Max Pain 65 ｜ Call Wall 60（+2.3%，弱）（OI 0.9k） ｜ Put Wall 55（-6.2%，弱）（OI 5.0k）
量化解读： 存量 Put 重｜ATM IV 97.0%｜历史 Rank 92%（近端代理）｜IV/RV 1.04×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 145,341 股

📆 01-08 Forward Structure
存量OI: C 16.1k / P 31.7k，今日变化ΔOI: C +0.7k / P +4.3k，平值价格ATM: C $5.00 / P $6.35 ｜ ATM IV 96.1%，净 delta 敞口 -10k shares
Top ΔOI: P 35 +1,350 ｜ P 40 +806
仓位参考: Max Pain 65 ｜ Call Wall 60（+2.3%，弱）（OI 1.6k） ｜ Put Wall 60（+2.3%，弱）（OI 1.9k）
量化解读： 存量 Put 重｜ATM IV 96.1%｜历史 Rank 92%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 负 9,933 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 127.5% vs 12-24 102.8%（差 +24.7pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/MSTR_morning.json