# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $672.91
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 01-22 430C ΔOI +21（距现价 -0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## ISRG---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
ISRG  昨收 432.49 → 今开 433.78（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 435.84 ｜ 低 428.88

Options: P/C成交量 0.91 | OI比 0.93 | ATM IV 35.3% | Skew 11.9pp | Term 1.35 | ExpMove ±1.6%（近端） | Rank 33%
量化视角： IV 中性（Rank 33%）｜期限结构正常偏陡（Term 1.35）｜保护溢价显著（Skew 11.9pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.91×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（1D）±1.6% ｜ 01-08（9D）±3.7% ｜ 01-15（16D）±7.1% ｜ 01-22（23D）±9.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 281 / LOW 157 / INVALID 32
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 425（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 410.0P — Vol 1 | 最新价 $0.97 | OI 9→60 (ΔOI +51张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增51张（+566.7% vs前日OI），值得跟踪（方向未知）
01-15 470.0C — Vol 13 | 最新价 $3.48 | OI 542→592 (ΔOI +50张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增50张（+9.2% vs前日OI），值得跟踪（方向未知）
12-31 420.0P — Vol 8 | 最新价 $0.53 | OI 27→51 (ΔOI +24张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增24张（+88.9% vs前日OI），值得跟踪（方向未知）
01-22 440.0C — Vol 26 | 最新价 $16.78 | OI 163→187 (ΔOI +24张) | ΔOI/Volume 92.3% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增24张（+14.7% vs前日OI），值得跟踪（方向未知）
01-22 430.0C — Vol 21 | 最新价 $22.75 | OI 78→99 (ΔOI +21张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21张（+26.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 170 张（Put 75 / Call 95），跨 4 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +2 / P +24 ｜ Activity LOW ｜ 1D
01-08  C +32 / P +74 ｜ Activity HIGH ｜ 9D
01-15  C +42 / P +7 ｜ Activity LOW ｜ 16D
01-22  C +63 / P +3 ｜ Activity MEDIUM △ ｜ 23D

📆 12-31 Forward Structure
存量OI: C 1.5k / P 1.4k，今日变化ΔOI: C +2 / P +24，平值价格ATM: C $5.02 / P $2.00 ｜ ATM IV 35.3%，净 delta 敞口 653 shares
Top ΔOI: P 420 +24 ｜ P 460 -10
仓位参考: Max Pain 425 ｜ Call Wall 450（+4.6%，弱）（OI 0.2k） ｜ Put Wall 400（-7.1%）（OI 0.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 35.3%｜历史 Rank 33%（近端代理）｜IV/RV 1.36×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 653 股

📆 01-08 Forward Structure
存量OI: C 1.0k / P 0.4k，今日变化ΔOI: C +32 / P +74，平值价格ATM: C $10.09 / P $5.65 ｜ ATM IV 38.3%，净 delta 敞口 -1k shares
Top ΔOI: P 410 +51 ｜ C 445 +16 ｜ P 437 +10
仓位参考: Max Pain 420 ｜ Call Wall 445（+3.4%，弱）（OI 0.1k） ｜ Put Wall 410（-4.7%）（OI 60）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 38.3%｜历史 Rank 33%（近端代理）｜IV/RV 1.48×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,282 股

01-15（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 430（-0.1%，弱）（OI 0.7k） ｜ Put Wall 395（-8.2%，弱）（OI 2.0k）

01-22（MEDIUM △）Top ΔOI: 440C +24 ｜ 430C +21
01-22（MEDIUM △）仓位参考: Max Pain 440 ｜ Call Wall 440（+2.2%，弱）（OI 0.2k） ｜ Put Wall 440（+2.2%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/ISRG_morning.json