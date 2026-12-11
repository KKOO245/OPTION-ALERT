# 期权晨报 2026-12-11（快照 10:20 ET）

📊 市场环境

SPY $704.45 ｜ QQQ $637.71
VIX 25.71 ↓2.0%（5D +18.6%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.0（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## NNE---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NNE  昨收 7.01 → 今开 7.10（+1.3%） | 较昨收变动（含盘初走势） ｜ 今日高 7.26 ｜ 低 6.85

Options: P/C成交量 0.25 | OI比 0.29 | ATM IV 118.8% | Skew -110.2pp | Term 0.83 | ExpMove ±13.3%（近端） | Rank 69%
量化视角： IV 中性（Rank 69%）｜期限结构倒挂（Term 0.83，近月 IV 高于远月）｜Put 保护异常便宜（Skew -110.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.29）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.25×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.29×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±13.3% ｜ 12-31（20D）±18.8% ｜ 01-08（28D）±20.5%
   ⇒ IV–VIX Spread: +93.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 172 / LOW 117 / INVALID 32
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 8.5C — Vol 5 | 最新价 $0.07 | OI 177→187 (ΔOI +10张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增10张（量数据缺失），以日内换手为主
01-15 6.0P — Vol 32 | 最新价 $0.36 | OI 10→14 (ΔOI +4张) | ΔOI/Volume 12.5% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增4张（+40.0% vs前日OI），值得跟踪（方向未知）
12-18 6.5C — Vol 0 | 最新价 $0.76 | OI 0→2 (ΔOI +2张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增2张（量数据缺失），以日内换手为主
量化视角： 3 个事件合计 ΔOI ≈ 16 张（Put 4 / Call 12），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 2.0k / P 0.6k，今日成交量: C 0.7k / P 0.2k，平值价格ATM: C $0.17 / P $0.17 ｜ ATM IV 118.8%，预期波动 ±5.1%，Max Pain 9
Top ΔOI: P 16 -3 ｜ C 10 -2 ｜ C 11 -1

📆 Forward Expiration Structure

12-18  C +10 / P +0 ｜ Activity LOW ｜ 7D（新行权价 C nan / P nan）
12-24  C +0 / P +0 ｜ Activity LOW ｜ 13D（新行权价 C nan / P nan）
12-31  C +0 / P -3 ｜ Activity LOW ｜ 20D（新行权价 C nan）
01-08  C +0 / P +0 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +10 / P +0（新行权价 C nan / P nan），平值价格ATM: C $0.50 / P $0.42 ｜ ATM IV 117.6%，净 delta 敞口 162 shares
仓位参考: Max Pain 10
量化解读： ATM IV 117.6%｜历史 Rank 69%（近端代理）｜IV/RV 1.30×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 162 股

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
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/NNE_morning.json