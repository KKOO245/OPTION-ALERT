# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.07 ｜ QQQ $638.94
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
🟡 **近现价集中开仓**: 12-17 264C ΔOI +2,178（距现价 +2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 256.57 → 今开 261.09（+1.8%） | 较昨收变动（含盘初走势） ｜ 今日高 261.59 ｜ 低 256.40

Options: P/C成交量 1.56 | OI比 0.72 | ATM IV 39.1% | Skew 8.1pp | Term 0.56 | ExpMove ±1.7%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.56，近月 IV 高于远月）｜保护溢价显著（Skew 8.1pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.72）+ 当日成交偏 Put（P/C量 1.56）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.56×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.72×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-17（1D）±1.7% ｜ 12-18（2D）±2.1% ｜ 12-21（5D）±2.5% ｜ 12-22（6D）±2.7%
   ⇒ IV–VIX Spread: +14.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,667,151,908 | GEX Change vs 上次快照 71,515,522 | Flip: Primary Flip: 272.05（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 1096 / LOW 379 / INVALID 2105
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 272.05（全链重定价，覆盖 91%）
Put Wall 250（弱结构｜现价高于该位 3.0%）
最近结构参考: Put Wall 250（现价高于该位 3.0%）
量化视角： 负 Gamma（16.67亿，无历史分位）｜负 Gamma 缓解（+7152万）｜现价位于 Flip 下方 5.36%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构）；上方 260（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 272（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 244.0P — Vol 27,169 | 最新价 $2.74 | OI 190→27206 (ΔOI +27016张) | ΔOI/Volume 99.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增27016张（+14219.0% vs前日OI），连续性待观察（方向未知）
12-18 256.0P — Vol 30,698 | 最新价 $2.28 | OI 47502→66895 (ΔOI +19393张) | ΔOI/Volume 63.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19393张（+40.8% vs前日OI），连续性待观察（方向未知）
01-15 246.0P — Vol 36,847 | 最新价 $3.12 | OI 273→16981 (ΔOI +16708张) | ΔOI/Volume 45.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16708张（+6120.1% vs前日OI），连续性待观察（方向未知）
12-18 249.0P — Vol 22,496 | 最新价 $0.61 | OI 25989→36808 (ΔOI +10819张) | ΔOI/Volume 48.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10819张（+41.6% vs前日OI），连续性待观察（方向未知）
12-31 255.0P — Vol 12,425 | 最新价 $3.97 | OI 5204→14988 (ΔOI +9784张) | ΔOI/Volume 78.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9784张（+188.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 83,720 张（Put 83,720 / Call 0），跨 3 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $21M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 40.2k / P 28.8k，今日成交量: C 41.6k / P 64.7k，平值价格ATM: C $1.40 / P $0.99 ｜ ATM IV 39.1%，预期波动 ±0.9%，Max Pain 260
Top ΔOI: C 260 +1,837 ｜ C 259 +1,458 ｜ P 247 +1,327

📆 Forward Expiration Structure

12-17  C +8.7k / P +1.7k ｜ Activity HIGH ｜ 1D
12-18  C +10.2k / P -332.8k ｜ Activity HIGH ｜ 2D
12-21  C +1.2k / P +1.4k ｜ Activity HIGH ｜ 5D
12-22  C +0.9k / P +3.1k ｜ Activity HIGH ｜ 6D

📆 12-17 Forward Structure
存量OI: C 18.5k / P 15.0k，今日变化ΔOI: C +8.7k / P +1.7k，平值价格ATM: C $2.17 / P $2.14 ｜ ATM IV 30.2%，净 delta 敞口 263k shares
Top ΔOI: C 264 +2,178 ｜ C 259 +2,050 ｜ C 265 +2,025
仓位参考: Max Pain 262 ｜ Call Wall 264（+2.5%，弱）（OI 3.3k） ｜ Put Wall 260（+1.0%）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 30.2%｜历史 Rank 86%（近端代理）｜IV/RV 1.73×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 262,512 股

📆 12-18 Forward Structure
存量OI: C 1014.7k / P 2302.5k，今日变化ΔOI: C +10.2k / P -332.8k，平值价格ATM: C $2.68 / P $2.67 ｜ ATM IV 29.2%，净 delta 敞口 32.2M shares
Top ΔOI: P 275 -68,674 ｜ P 290 -47,538 ｜ P 280 -39,894
仓位参考: Max Pain 270 ｜ Call Wall 275（+6.8%，弱）（OI 54.2k） ｜ Put Wall 260（+1.0%，弱）（OI 109.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 29.2%｜历史 Rank 86%（近端代理）｜IV/RV 1.68×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 32,154,513 股

📆 12-21 Forward Structure
存量OI: C 9.4k / P 20.6k，今日变化ΔOI: C +1.2k / P +1.4k，平值价格ATM: C $3.16 / P $3.36 ｜ ATM IV 21.1%，净 delta 敞口 49k shares
Top ΔOI: P 256 +554 ｜ C 261 +454 ｜ P 245 +400
仓位参考: Max Pain 260 ｜ Call Wall 258（+0.2%，弱）（OI 0.7k） ｜ Put Wall 250（-2.9%）（OI 8.7k）
量化解读： 存量 Put 重｜ATM IV 21.1%｜历史 Rank 86%（近端代理）｜IV/RV 1.21×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 48,543 股

📆 12-22 Forward Structure
存量OI: C 6.3k / P 11.2k，今日变化ΔOI: C +0.9k / P +3.1k，平值价格ATM: C $3.47 / P $3.56 ｜ ATM IV 24.8%，净 delta 敞口 -27k shares
Top ΔOI: P 245 +580 ｜ P 247 +442 ｜ P 240 +441
仓位参考: Max Pain 263 ｜ Call Wall 274（+6.4%，弱）（OI 0.6k） ｜ Put Wall 250（-2.9%，弱）（OI 2.4k）
量化解读： 存量 Put 重｜ATM IV 24.8%｜历史 Rank 86%（近端代理）｜IV/RV 1.42×（近似）｜净 delta 敞口 负 27,212 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/IWM_morning.json