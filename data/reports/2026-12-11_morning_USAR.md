# 期权晨报 2026-12-11（快照 11:06 ET）

📊 市场环境

SPY $707.90 ｜ QQQ $640.57
VIX 24.00 ↓8.5%（5D +10.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-10 01:04） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-18 6P ΔOI +575（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## USAR---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 6.51 → 今开 6.58（+1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 6.65 ｜ 低 6.21

Options: P/C成交量 1.66 | OI比 0.22 | ATM IV 71.9% | Skew -18.5pp | Term 1.37 | ExpMove ±12.3%（近端） | Rank 7%
量化视角： IV 历史低位（Rank 7%，期权偏便宜）｜期限结构正常偏陡（Term 1.37）｜Put 保护异常便宜（Skew -18.5pp，Put IV < Call IV）｜⚠️ 重点观察：存量 Call 重（OI比 0.22）+ 当日成交偏 Put（P/C量 1.66）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.66×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.22×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±12.3% ｜ 12-24（13D）±16.8% ｜ 12-31（20D）±20.2% ｜ 01-08（28D）±23.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 223 / LOW 112 / INVALID 41
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 7（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 7.0P — Vol 292 | 最新价 $0.55 | OI 916→1781 (ΔOI +865张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增865张（+94.4% vs前日OI），连续性待观察（方向未知）
12-18 6.5P — Vol 84 | 最新价 $0.42 | OI 605→1180 (ΔOI +575张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增575张（+95.0% vs前日OI），连续性待观察（方向未知）
12-11 8.0C — Vol 64 | 最新价 $0.01 | OI 2178→2698 (ΔOI +520张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增520张（+23.9% vs前日OI），连续性待观察（方向未知）
12-31 5.0C — Vol 0 | 最新价 $2.05 | OI 0→12 (ΔOI +12张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增12张（量数据缺失），以日内换手为主
12-24 8.5P — Vol 3 | 最新价 $2.10 | OI 90→98 (ΔOI +8张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增8张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 1,980 张（Put 1,448 / Call 532），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 20.6k / P 4.6k，今日成交量: C 0.7k / P 1.1k，平值价格ATM: C $0.08 / P $0.14 ｜ ATM IV 71.9%，预期波动 ±3.3%，Max Pain 7
Top ΔOI: P 7 +865 ｜ C 8 +520 ｜ C 10 -43

📆 Forward Expiration Structure

12-18  C -2 / P +0.6k ｜ Activity MEDIUM △ ｜ 7D（新行权价 P nan）
12-24  C +2 / P +9 ｜ Activity LOW ｜ 13D
12-31  C -0.1k / P +0 ｜ Activity LOW ｜ 20D（新行权价 C nan）
01-08  C +1 / P +1 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C 98.6k / P nan，今日变化ΔOI: C -2 / P +0.6k（新行权价 P nan），平值价格ATM: C $0.36 / P $0.43 ｜ ATM IV 103.3%，净 delta 敞口 -29k shares
Top ΔOI: P 6 +575
仓位参考: Max Pain 10 ｜ Call Wall 7（+8.8%，弱）（OI 2.4k） ｜ Put Wall 7（+8.8%，弱）（OI 4.3k）
量化解读： 存量两侧均衡｜ATM IV 103.3%｜历史 Rank 7%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 28,632 股

12-24（Activity LOW）仓位参考: Max Pain 7 ｜ Call Wall 6.5（+1.0%，弱）（OI 0.4k） ｜ Put Wall 7（+8.8%）（OI 0.2k）

12-31（Activity LOW）仓位参考: Max Pain 7 ｜ Call Wall 7（+8.8%，弱）（OI 0.2k） ｜ Put Wall 6（-6.8%，弱）（OI 0.1k）

01-08（Activity LOW）仓位参考: Max Pain 8 ｜ Put Wall 7（+8.8%，弱）（OI 64）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/USAR_morning.json