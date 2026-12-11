# 期权晚报 2026-12-11（快照 16:40 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## NNE---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 7.10 → 收盘 6.92（-2.5%） ｜ 今日高 7.26 ｜ 低 6.85 ｜ 昨收 7.01 → 收盘 6.92（-1.3%）
Target 等待验证: 3D_mdd >= 0.03（3D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.29 | OI比 0.29 | ATM IV 91.8% | Skew 23.9pp | Term 1.01 | ExpMove ±10.0%（近端） | Rank 28%
量化视角： IV 中性（Rank 28%）｜期限结构正常（Term 1.01）｜保护溢价显著（Skew 23.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.29）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.29×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.29×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±10.0% ｜ 12-31（20D）±17.3% ｜ 01-08（28D）±23.3%
   ⇒ IV–VIX Spread: +68.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 164 / LOW 125 / INVALID 32
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 65.0P — Vol 39 | 最新价 $39.50 | OI 0→40 (ΔOI +40张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增40张（量数据缺失），以日内换手为主
12-18 9.5P — Vol 75 | 最新价 $1.75 | OI 27→37 (ΔOI +10张) | ΔOI/Volume 13.3% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10张（+37.0% vs前日OI），值得跟踪（方向未知）
12-31 9.0C — Vol 4 | 最新价 $0.48 | OI 36→40 (ΔOI +4张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增4张（+11.1% vs前日OI），值得跟踪（方向未知）
01-15 10.0P — Vol 3 | 最新价 $2.52 | OI 1096→1098 (ΔOI +2张) | ΔOI/Volume 66.7% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增2张（+0.2% vs前日OI），值得跟踪（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 56 张（Put 52 / Call 4），跨 3 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +10 / P +0 ｜ Activity LOW ｜ 7D（新行权价 C nan / P nan）
12-24  C +0 / P +0 ｜ Activity LOW ｜ 13D（新行权价 C nan / P nan）
12-31  C +0 / P -3 ｜ Activity LOW ｜ 20D（新行权价 C nan）
01-08  C +0 / P +0 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +10 / P +0（新行权价 C nan / P nan），平值价格ATM: C $0.32 / P $0.37 ｜ ATM IV 94.1%，净 delta 敞口 111 shares
仓位参考: Max Pain 10
量化解读： ATM IV 94.1%｜历史 Rank 28%（近端代理）｜IV/RV 1.04×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 111 股

12-24（Activity LOW）仓位参考: Max Pain 11 ｜ Call Wall 6.5（-6.1%，弱）（OI nan） ｜ Put Wall 7.5（+8.4%，弱）（OI 7）

12-31（Activity LOW）仓位参考: Max Pain 10 ｜ Put Wall 6.5（-6.1%）（OI 77）

01-08（Activity LOW）仓位参考: Max Pain 9 ｜ Call Wall 7（+1.2%，弱）（OI nan） ｜ Put Wall 7（+1.2%，弱）（OI 5）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup C v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_mdd >= 0.03 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/NNE_evening.json