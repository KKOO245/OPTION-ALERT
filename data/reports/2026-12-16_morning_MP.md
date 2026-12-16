# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.07 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）


## MP---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 33.18 → 今开 33.59（+1.2%） | 较昨收变动（含盘初走势） ｜ 今日高 34.56 ｜ 低 32.52

Options: P/C成交量 0.46 | OI比 0.39 | ATM IV 1.6% | Skew 35.1pp | Term 1.00 | ExpMove ±0.0% | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构正常（Term 1.00）｜保护溢价显著（Skew 35.1pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.39）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.39×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ⇒ IV–VIX Spread: -22.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 6 / LOW 364 / INVALID 21
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 40（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 42.0C — Vol 174 | 最新价 $0.02 | OI 1012→1273 (ΔOI +261张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增261张（+25.8% vs前日OI），值得跟踪（方向未知）
12-18 33.0C — Vol 704 | 最新价 $1.10 | OI 11→229 (ΔOI +218张) | ΔOI/Volume 31.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增218张（+1981.8% vs前日OI），连续性待观察（方向未知）
12-18 37.5C — Vol 283 | 最新价 $0.08 | OI 169→382 (ΔOI +213张) | ΔOI/Volume 75.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增213张（+126.0% vs前日OI），连续性待观察（方向未知）
12-24 45.0C — Vol 3 | 最新价 $0.03 | OI 166→246 (ΔOI +80张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增80张（+48.2% vs前日OI），值得跟踪（方向未知）
12-18 32.0C — Vol 408 | 最新价 $1.72 | OI 26→102 (ΔOI +76张) | ΔOI/Volume 18.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增76张（+292.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 848 张（Put 0 / Call 848），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup C v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_mdd >= 0.03 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/MP_morning.json