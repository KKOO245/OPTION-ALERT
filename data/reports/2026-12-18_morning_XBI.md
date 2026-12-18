# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $726.64 ｜ QQQ $675.81
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 160C ΔOI +875（距现价 +0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 160C ΔOI +875 占该期限总 OI 19.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 160.52 → 今开 159.38（-0.7%） | 较昨收变动（含盘初走势） ｜ 今日高 160.17 ｜ 低 158.30

Options: P/C成交量 2.95 | OI比 0.60 | ATM IV 41.5% | Skew -10.4pp | Term 0.82 | ExpMove ±1.1% | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜Put 保护异常便宜（Skew -10.4pp，Put IV < Call IV）｜⚠️ 重点观察：存量 Call 重（OI比 0.60）+ 当日成交偏 Put（P/C量 2.95）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 2.95×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（13D）±3.0% ｜ 01-15（28D）±7.0%
   ⇒ IV–VIX Spread: +22.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 409 / LOW 223 / INVALID 67
结构观察区: NO_CROSS
Put Wall 150（弱结构｜现价高于该位 5.9%）
最近结构参考: Put Wall 150（现价高于该位 5.9%）
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构） / 145（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 170.0C — Vol 2,031 | 最新价 $1.98 | OI 9917→14998 (ΔOI +5081张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5081张（+51.2% vs前日OI），连续性待观察（方向未知）
12-24 160.0C — Vol 11 | 最新价 $3.40 | OI 63→938 (ΔOI +875张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增875张（+1388.9% vs前日OI），连续性待观察（方向未知）
01-15 160.0C — Vol 1,287 | 最新价 $5.78 | OI 2055→2904 (ΔOI +849张) | ΔOI/Volume 66.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增849张（+41.3% vs前日OI），连续性待观察（方向未知）
01-15 150.0P — Vol 139 | 最新价 $1.66 | OI 7534→7748 (ΔOI +214张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增214张（量数据缺失），以日内换手为主
12-18 115.0P — Vol 2 | 最新价 $0.04 | OI 539→708 (ΔOI +169张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增169张（+31.4% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,188 张（Put 383 / Call 6,805），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0.9k / P +61 ｜ Activity HIGH ｜ 6D
12-31  C +0.1k / P +8 ｜ Activity HIGH ｜ 13D
01-08  C +1 / P -1 ｜ Activity LOW ｜ 21D
01-15  C +5.9k / P +0.2k ｜ Activity MEDIUM △ ｜ 28D

📆 12-24 Forward Structure
存量OI: C 2.5k / P 1.9k，今日变化ΔOI: C +0.9k / P +61，ATM IV 37.7%，净 delta 敞口 38k shares
Top ΔOI: C 160 +875 ｜ P 146 +36 ｜ P 156 +20
仓位参考: Max Pain 155 ｜ Call Wall 160（+0.7%）（OI 0.9k） ｜ Put Wall 160（+0.7%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 37.7%｜历史 Rank 85%（近端代理）｜IV/RV 1.61×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 38,034 股

📆 12-31 Forward Structure
存量OI: C 2.2k / P 2.3k，今日变化ΔOI: C +0.1k / P +8，平值价格ATM: C $2.20 / P $2.60 ｜ ATM IV 34.4%，净 delta 敞口 4k shares
Top ΔOI: C 164 +75 ｜ C 165 +37
仓位参考: Max Pain 160 ｜ Put Wall 150（-5.6%，弱）（OI 0.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 34.4%｜历史 Rank 85%（近端代理）｜IV/RV 1.47×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,831 股

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 159（+0.1%，弱）（OI 42） ｜ Put Wall 149（-6.2%，弱）（OI 32）

01-15（MEDIUM △）Top ΔOI: 170C +5,081 ｜ 160C +849
01-15（MEDIUM △）仓位参考: Max Pain 150 ｜ Call Wall 165（+3.8%，弱）（OI 5.2k） ｜ Put Wall 150（-5.6%，弱）（OI 7.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/XBI_morning.json