# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $734.91 ｜ QQQ $669.58
VIX 19.52 ↑6.2%（5D -27.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 46.6（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（1D）ATM IV 178.7% vs 12-11 135.6%（差 +43.1pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-04 75P ΔOI -1,101（距现价 +5.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 83.97 → 今开 73.14（-12.9%） | 较昨收变动（含盘初走势） ｜ 今日高 73.86 ｜ 低 70.20

Options: P/C成交量 0.46 | OI比 0.59 | ATM IV 178.7% | Skew 28.1pp | Term 0.63 | ExpMove ±8.3%（近端） | Rank 99%
量化视角： IV 历史高位（Rank 99%，期权偏贵）｜期限结构倒挂（Term 0.63，近月 IV 高于远月）｜保护溢价显著（Skew 28.1pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±8.3% ｜ 12-11（8D）±15.7% ｜ 12-18（15D）±19.9% ｜ 12-24（21D）±21.9%
   ⇒ IV–VIX Spread: +159.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -36,873,782 | GEX Change vs 上次快照 -121,812,734 | Flip: Primary Flip: 76.69（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 514 / LOW 178 / INVALID 252
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 76.69（全链重定价，覆盖 100%）
最近结构参考: Flip 77（现价低于该位 6.8%）
量化视角： 负 Gamma（3687万，无历史分位）｜由正转负（1.22亿）｜现价位于 Flip 下方 6.83%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 82（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 77（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 50.0P — Vol 17,654 | 最新价 $0.59 | OI 1254→17258 (ΔOI +16004张) | ΔOI/Volume 90.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16004张（+1276.2% vs前日OI），连续性待观察（方向未知）
12-18 45.0P — Vol 13,258 | 最新价 $0.21 | OI 3619→16668 (ΔOI +13049张) | ΔOI/Volume 98.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13049张（+360.6% vs前日OI），连续性待观察（方向未知）
12-04 90.0C — Vol 12,159 | 最新价 $0.68 | OI 41309→45034 (ΔOI +3725张) | ΔOI/Volume 30.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3725张（+9.0% vs前日OI），连续性待观察（方向未知）
12-04 85.0C — Vol 11,875 | 最新价 $2.24 | OI 40292→43785 (ΔOI +3493张) | ΔOI/Volume 29.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3493张（+8.7% vs前日OI），连续性待观察（方向未知）
12-18 65.0P — Vol 3,897 | 最新价 $1.07 | OI 6462→8764 (ΔOI +2302张) | ΔOI/Volume 59.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2302张（+35.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 38,573 张（Put 31,355 / Call 7,218），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +4.6k / P +0.7k ｜ Activity MEDIUM △ ｜ 1D
12-11  C +4.6k / P +8.3k ｜ Activity HIGH ｜ 8D
12-18  C -0.2k / P +21.9k ｜ Activity HIGH ｜ 15D
12-24  C +0.1k / P +3.1k ｜ Activity MEDIUM △ ｜ 21D

📆 12-04 Forward Structure
存量OI: C 304.6k / P 179.3k，今日变化ΔOI: C +4.6k / P +0.7k，平值价格ATM: C $3.40 / P $2.51 ｜ ATM IV 178.7%，净 delta 敞口 -67k shares
Top ΔOI: C 85 +3,493 ｜ P 75 -1,101
仓位参考: Max Pain 82 ｜ Put Wall 70（-2.0%，弱）（OI 16.9k）
量化解读： 存量 Call 重｜ATM IV 178.7%｜历史 Rank 99%（近端代理）｜IV/RV 2.26×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 66,562 股

📆 12-11 Forward Structure
存量OI: C 37.0k / P 83.5k，今日变化ΔOI: C +4.6k / P +8.3k，平值价格ATM: C $5.81 / P $5.42 ｜ ATM IV 135.6%，净 delta 敞口 -288k shares
Top ΔOI: P 75 +1,968 ｜ P 79 +1,005 ｜ P 74 +978
仓位参考: Max Pain 85 ｜ Put Wall 65（-9.0%，弱）（OI 9.5k）
量化解读： 存量 Put 重｜ATM IV 135.6%｜历史 Rank 99%（近端代理）｜IV/RV 1.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 287,765 股

📆 12-18 Forward Structure
存量OI: C 277.2k / P 231.9k，今日变化ΔOI: C -0.2k / P +21.9k，平值价格ATM: C $7.55 / P $6.67 ｜ ATM IV 124.0%，净 delta 敞口 -371k shares
Top ΔOI: P 45 +13,049 ｜ P 65 +2,302 ｜ P 80 +1,375
仓位参考: Max Pain 100 ｜ Put Wall 70（-2.0%，弱）（OI 17.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 124.0%｜历史 Rank 99%（近端代理）｜IV/RV 1.57×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 370,807 股

12-24（MEDIUM △）Top ΔOI: 60P +843 ｜ 55P +679
12-24（MEDIUM △）仓位参考: Max Pain 105 ｜ Put Wall 75（+5.0%，弱）（OI 1.4k）

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 178.7% vs 12-11 135.6%（差 +43.1pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/MSTR_morning.json