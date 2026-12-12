# 期权晚报 2026-12-11（快照 21:00 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 148C ΔOI +20（距现价 -5.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## XBI---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 156.69 → 收盘 156.33（-0.2%） ｜ 今日高 158.43 ｜ 低 155.52 ｜ 昨收 156.48 → 收盘 156.33（-0.1%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-18，窗口结束前不做对错判定）

Options: P/C成交量 1.55 | OI比 0.58 | ATM IV 49.5% | Skew 0.9pp | Term 0.82 | ExpMove ±3.8%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜保护溢价薄（Skew 0.9pp）｜⚠️ 重点观察：存量 Call 重（OI比 0.58）+ 当日成交偏 Put（P/C量 1.55）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.55×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.58×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±3.8% ｜ 12-24（13D）±5.1% ｜ 12-31（20D）±4.8% ｜ 01-08（28D）±7.7%
   ⇒ IV–VIX Spread: +26.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 404 / LOW 197 / INVALID 65
结构观察区: NO_CROSS
Put Wall 150（弱结构｜现价高于该位 4.2%）
最近结构参考: Put Wall 150（现价高于该位 4.2%）
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构） / 144（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 175.0C — Vol 13 | 最新价 $0.24 | OI 83→832 (ΔOI +749张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增749张（+902.4% vs前日OI），连续性待观察（方向未知）
01-15 181.0C — Vol 2 | 最新价 $0.51 | OI 102→374 (ΔOI +272张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增272张（+266.7% vs前日OI），值得跟踪（方向未知）
01-15 182.0C — Vol 45 | 最新价 $0.44 | OI 518→598 (ΔOI +80张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增80张（+15.4% vs前日OI），值得跟踪（方向未知）
12-18 162.0C — Vol 14 | 最新价 $0.82 | OI 458→504 (ΔOI +46张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增46张（量数据缺失），以日内换手为主
01-15 154.0P — Vol 18 | 最新价 $4.65 | OI 188→227 (ΔOI +39张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增39张（+20.7% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 1,186 张（Put 39 / Call 1,147），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +65 / P -73 ｜ Activity LOW ｜ 7D（新行权价 C nan / P nan）
12-24  C +0 / P +0 ｜ Activity LOW ｜ 13D（新行权价 C nan / P nan）
12-31  C +0.7k / P +0 ｜ Activity HIGH ｜ 20D（新行权价 C nan / P nan）
01-08  C +0 / P +0 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +65 / P -73（新行权价 C nan / P nan），平值价格ATM: C $3.16 / P $2.70 ｜ ATM IV 49.5%，净 delta 敞口 9k shares
Top ΔOI: P 174 -78 ｜ C 162 +46 ｜ C 148 +20
仓位参考: Max Pain 144 ｜ Put Wall 147（-6.0%，弱）（OI 7.8k）
量化解读： ATM IV 49.5%｜历史 Rank 96%（近端代理）｜IV/RV 1.38×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 9,124 股

12-24（Activity LOW）仓位参考: Max Pain 153 ｜ Call Wall 155（-0.9%）（OI 0.3k） ｜ Put Wall 148（-5.3%，弱）（OI 0.2k）

📆 12-31 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +0.7k / P +0（新行权价 C nan / P nan），平值价格ATM: C $3.30 / P $4.25 ｜ ATM IV 43.0%，净 delta 敞口 11k shares
仓位参考: Max Pain 159 ｜ Put Wall 150（-4.0%，弱）（OI 0.3k）
量化解读： ATM IV 43.0%｜历史 Rank 96%（近端代理）｜IV/RV 1.20×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 10,857 股

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 159（+1.7%，弱）（OI 41） ｜ Put Wall 147（-6.0%，弱）（OI 66）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/XBI_evening.json