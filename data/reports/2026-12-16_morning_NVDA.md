# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.02 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **近现价集中开仓**: 12-21 120C ΔOI +1,682（距现价 -1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 119.22 → 今开 123.14（+3.3%） | 较昨收变动（含盘初走势） ｜ 今日高 123.57 ｜ 低 119.11

Options: P/C成交量 0.80 | OI比 0.59 | ATM IV 109.5% | Skew 7.9pp | Term 0.56 | ExpMove ±0.0%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.56，近月 IV 高于远月）｜保护溢价显著（Skew 7.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.80×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±0.0% ｜ 12-21（5D）±6.6% ｜ 12-23（7D）±8.0% ｜ 12-24（8D）±0.0%
   ⇒ IV–VIX Spread: +85.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -35,644,682 | GEX Change vs 上次快照 141,007,808 | Flip: Primary Flip: 122.42（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 953 / LOW 516 / INVALID 1615
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 122.42（全链重定价，覆盖 100%）
最近结构参考: Flip 122（现价低于该位 0.9%）
量化视角： 负 Gamma（3564万，无历史分位）｜负 Gamma 缓解（+1.41亿）｜现价位于 Flip 下方 0.92%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 123（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 122（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 170.0C — Vol 45,466 | 最新价 $0.40 | OI 272176→294520 (ΔOI +22344张) | ΔOI/Volume 49.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22344张（+8.2% vs前日OI），连续性待观察（方向未知）
12-18 135.0C — Vol 38,638 | 最新价 $0.18 | OI 45078→59335 (ΔOI +14257张) | ΔOI/Volume 36.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14257张（+31.6% vs前日OI），连续性待观察（方向未知）
01-15 160.0C — Vol 27,115 | 最新价 $0.60 | OI 103300→113793 (ΔOI +10493张) | ΔOI/Volume 38.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10493张（+10.2% vs前日OI），连续性待观察（方向未知）
12-16 125.0C — Vol 75,620 | 最新价 $0.23 | OI 4564→14798 (ΔOI +10234张) | ΔOI/Volume 13.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10234张（+224.2% vs前日OI），连续性待观察（方向未知）
12-16 122.0C — Vol 64,592 | 最新价 $0.72 | OI 326→10045 (ΔOI +9719张) | ΔOI/Volume 15.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9719张（+2981.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 67,047 张（Put 0 / Call 67,047），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 237.5k / P 140.3k，今日成交量: C 630.1k / P 501.2k，平值价格ATM: C $1.74 / P $1.39 ｜ ATM IV 109.5%，预期波动 ±2.6%，Max Pain 123
Top ΔOI: C 125 +10,234 ｜ C 122 +9,719 ｜ C 123 +9,622

📆 Forward Expiration Structure

12-18  C +40.0k / P -30.0k ｜ Activity MEDIUM △ ｜ 2D
12-21  C +14.6k / P +8.0k ｜ Activity HIGH ｜ 5D
12-23  C +4.7k / P +4.0k ｜ Activity HIGH ｜ 7D
12-24  C +19.5k / P +12.6k ｜ Activity HIGH ｜ 8D

📆 12-18 Forward Structure
存量OI: C 2310.0k / P 1503.4k，今日变化ΔOI: C +40.0k / P -30.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 6.0M shares
Top ΔOI: C 135 +14,257 ｜ P 160 -9,565 ｜ P 165 -9,042
仓位参考: Max Pain 135 ｜ Call Wall 130（+7.2%，弱）（OI 69.6k） ｜ Put Wall 120（-1.1%，弱）（OI 79.0k）
量化解读： 存量 Call 重｜净 delta 敞口 正 5,982,648 股

📆 12-21 Forward Structure
存量OI: C 52.9k / P 24.8k，今日变化ΔOI: C +14.6k / P +8.0k，平值价格ATM: C $3.15 / P $4.85 ｜ ATM IV 65.1%，净 delta 敞口 336k shares
Top ΔOI: P 110 +1,934 ｜ C 120 +1,682 ｜ C 125 +1,577
仓位参考: Max Pain 124 ｜ Call Wall 125（+3.1%，弱）（OI 4.1k） ｜ Put Wall 110（-9.3%，弱）（OI 3.3k）
量化解读： 存量 Call 重｜ATM IV 65.1%｜历史 Rank 96%（近端代理）｜IV/RV 1.32×（近似）｜净 delta 敞口 正 336,021 股

📆 12-23 Forward Structure
存量OI: C 30.2k / P 14.6k，今日变化ΔOI: C +4.7k / P +4.0k，平值价格ATM: C $4.00 / P $5.67 ｜ ATM IV 66.3%，净 delta 敞口 37k shares
Top ΔOI: C 128 -1,154 ｜ C 122 +793
仓位参考: Max Pain 125 ｜ Call Wall 128（+5.5%，弱）（OI 2.4k） ｜ Put Wall 110（-9.3%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 66.3%｜历史 Rank 96%（近端代理）｜IV/RV 1.34×（近似）｜净 delta 敞口 正 37,090 股

📆 12-24 Forward Structure
存量OI: C 265.6k / P 118.6k，今日变化ΔOI: C +19.5k / P +12.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 921k shares
Top ΔOI: C 125 +4,460 ｜ C 120 +3,828
仓位参考: Max Pain 130 ｜ Call Wall 130（+7.2%，弱）（OI 17.6k） ｜ Put Wall 120（-1.1%，弱）（OI 8.6k）
量化解读： 存量 Call 重｜净 delta 敞口 正 920,967 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/NVDA_morning.json