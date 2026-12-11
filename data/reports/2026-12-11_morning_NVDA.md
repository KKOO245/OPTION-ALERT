# 期权晨报 2026-12-11（快照 10:20 ET）

📊 市场环境

SPY $704.45 ｜ QQQ $637.79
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
🟡 **近现价集中开仓**: 12-14 127C ΔOI +3,591（距现价 +1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 125.57 → 今开 125.33（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 126.48 ｜ 低 123.88

Options: P/C成交量 0.79 | OI比 0.50 | ATM IV 114.9% | Skew 4.1pp | Term 0.55 | ExpMove ±4.5%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.55，近月 IV 高于远月）｜保护溢价中性（Skew 4.1pp）｜存量 Call 偏重（OI比 0.50）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.79×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.50×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-14（3D）±4.5% ｜ 12-16（5D）±6.6% ｜ 12-18（7D）±0.0% ｜ 12-21（10D）±9.1%
   ⇒ IV–VIX Spread: +89.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -56,223,766 | GEX Change vs 上次快照 109,827,465 | Flip: Primary Flip: 126.87（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1295 / LOW 285 / INVALID 1492
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 126.87（全链重定价，覆盖 99%）
最近结构参考: Flip 127（现价低于该位 1.5%）
量化视角： 负 Gamma（5622万，无历史分位）｜负 Gamma 缓解（+1.10亿）｜现价位于 Flip 下方 1.48%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 130（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 127（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 165.0C — Vol 51,679 | 最新价 $0.03 | OI 17809→62108 (ΔOI +44299张) | ΔOI/Volume 85.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增44299张（+248.8% vs前日OI），连续性待观察（方向未知）
12-11 182.5C — Vol 19,191 | 最新价 $0.01 | OI 2819→19954 (ΔOI +17135张) | ΔOI/Volume 89.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17135张（+607.8% vs前日OI），连续性待观察（方向未知）
01-15 110.0P — Vol 19,441 | 最新价 $4.15 | OI 33818→48957 (ΔOI +15139张) | ΔOI/Volume 77.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15139张（+44.8% vs前日OI），连续性待观察（方向未知）
12-11 187.5C — Vol 15,994 | 最新价 $0.01 | OI 4187→18260 (ΔOI +14073张) | ΔOI/Volume 88.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14073张（+336.1% vs前日OI），连续性待观察（方向未知）
12-11 132.0C — Vol 77,581 | 最新价 $0.41 | OI 5895→19862 (ΔOI +13967张) | ΔOI/Volume 18.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13967张（+236.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 104,613 张（Put 15,139 / Call 89,474），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 879.8k / P 443.8k，今日成交量: C 268.7k / P 199.4k，平值价格ATM: C $0.50 / P $0.50 ｜ ATM IV 114.9%，预期波动 ±0.8%，Max Pain 130
Top ΔOI: C 165 +44,299 ｜ C 182 +17,135 ｜ C 187 +14,073

📆 Forward Expiration Structure

12-14  C +47.5k / P +25.2k ｜ Activity HIGH ｜ 3D
12-16  C +15.7k / P +9.6k ｜ Activity HIGH ｜ 5D
12-18  C +77.7k / P -125.8k ｜ Activity MEDIUM △ ｜ 7D
12-21  C +3.5k / P +2.3k ｜ Activity HIGH ｜ 10D

📆 12-14 Forward Structure
存量OI: C 152.7k / P 71.8k，今日变化ΔOI: C +47.5k / P +25.2k，平值价格ATM: C $2.80 / P $2.78 ｜ ATM IV 58.5%，净 delta 敞口 -165k shares
Top ΔOI: P 124 +7,555 ｜ C 127 +3,591 ｜ C 132 +3,536
仓位参考: Max Pain 130 ｜ Call Wall 130（+4.0%，弱）（OI 5.6k） ｜ Put Wall 124（-0.8%，弱）（OI 7.6k）
量化解读： 存量 Call 重｜ATM IV 58.5%｜历史 Rank 96%（近端代理）｜IV/RV 0.47×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 164,791 股

📆 12-16 Forward Structure
存量OI: C 54.1k / P 37.3k，今日变化ΔOI: C +15.7k / P +9.6k，平值价格ATM: C $4.17 / P $4.08 ｜ ATM IV 69.0%，净 delta 敞口 28k shares
Top ΔOI: P 128 +2,548 ｜ C 135 +2,339
仓位参考: Max Pain 130 ｜ Call Wall 135（+8.0%，弱）（OI 4.2k） ｜ Put Wall 125（+0.0%）（OI 6.1k）
量化解读： 存量 Call 重｜ATM IV 69.0%｜历史 Rank 96%（近端代理）｜IV/RV 0.55×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 28,163 股

12-18（MEDIUM △）Top ΔOI: 200P -37,489 ｜ 190P -24,539
12-18（MEDIUM △）仓位参考: Max Pain 147 ｜ Call Wall 130（+4.0%，弱）（OI 42.0k） ｜ Put Wall 120（-4.0%，弱）（OI 72.2k）

📆 12-21 Forward Structure
存量OI: C 17.9k / P 7.6k，今日变化ΔOI: C +3.5k / P +2.3k，平值价格ATM: C $5.50 / P $5.90 ｜ ATM IV 66.3%，净 delta 敞口 17k shares
Top ΔOI: P 110 +499 ｜ C 135 +330
仓位参考: Max Pain 130 ｜ Put Wall 120（-4.0%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 66.3%｜历史 Rank 96%（近端代理）｜IV/RV 0.53×（近似）｜净 delta 敞口 正 16,509 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/NVDA_morning.json