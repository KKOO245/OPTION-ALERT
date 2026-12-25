# 期权晚报 2026-12-24（快照 21:01 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-25 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 670P ΔOI +8,126（距现价 -1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-30 530P ΔOI +7,988 占该期限总 OI 10.5%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 679.04 → 收盘 680.84（+0.3%） ｜ 今日高 683.47 ｜ 低 678.54 ｜ 昨收 677.26 → 收盘 680.84（+0.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.69 | OI比 1.64 | ATM IV 7.9% | Skew 1.7pp | Term 2.12 | ExpMove ±0.7%（近端） | Rank 2%
量化视角： IV 历史低位（Rank 2%，期权偏便宜）｜期限结构正常偏陡（Term 2.12）｜保护溢价薄（Skew 1.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.64×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 90% ｜ P/C OI(近端) 51%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 90%）｜近端持仓结构中性（P/C OI 分位 51%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-28（4D）±0.7% ｜ 12-29（5D）±1.0% ｜ 12-30（6D）±1.3% ｜ 12-31（7D）±1.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 516,960,957 | GEX Change vs 上次快照 -230,035,848 | Flip: Primary Flip: 669.57（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 2284 / LOW 424 / INVALID 2662
结构观察区: Primary Flip 669.57（全链重定价，覆盖 97%）
Call Wall 700（弱结构｜现价低于该位 2.7%）
最近结构参考: Flip 670（现价高于该位 1.7%）
量化视角： 正 Gamma（5.17亿，历史分位偏正区，比 90% 的交易日更正）｜正 Gamma 减弱（2.30亿）｜现价位于 Flip 上方 1.68%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 669（MaxPain，仅结算参考）；上方 700（Call Wall，弱结构）。
• Gamma 区域：切换参考 670（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-28 670.0P — Vol 11,138 | 最新价 $0.32 | OI 1238→9364 (ΔOI +8126张) | ΔOI/Volume 73.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8126张（+656.4% vs前日OI），连续性待观察（方向未知）
12-30 530.0P — Vol 8,017（Yahoo补） | 最新价 $0.01 | OI 26→8014 (ΔOI +7988张) | ΔOI/Volume 99.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7988张（+30723.1% vs前日OI），连续性待观察（方向未知）
01-06 690.0C — Vol 244 | 最新价 $3.31 | OI 0→7587 (ΔOI +7587张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增7587张（前日OI缺失），值得跟踪（方向未知）
01-29 695.0C — Vol 148 | 最新价 $9.04 | OI 768→6053 (ΔOI +5285张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5285张（+688.1% vs前日OI），连续性待观察（方向未知）
12-28 650.0P — Vol 619 | 最新价 $0.03 | OI 1496→6407 (ΔOI +4911张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4911张（+328.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 33,897 张（Put 21,025 / Call 12,872），跨 4 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-28  C +21.8k / P +40.6k ｜ Activity HIGH ｜ 4D
12-29  C +7.7k / P +9.0k ｜ Activity HIGH ｜ 5D
12-30  C +9.2k / P +16.3k ｜ Activity HIGH ｜ 6D
12-31  C +6.4k / P -2.4k ｜ Activity MEDIUM △ ｜ 7D

📆 12-28 Forward Structure
存量OI: C 68.6k / P 112.6k，今日变化ΔOI: C +21.8k / P +40.6k，平值价格ATM: C $1.85 / P $2.84 ｜ ATM IV 7.9%，净 delta 敞口 491k shares
Top ΔOI: P 670 +8,126 ｜ P 650 +4,911 ｜ C 690 +4,721
仓位参考: Max Pain 669 ｜ Call Wall 690（+1.3%，弱）（OI 6.7k） ｜ Put Wall 670（-1.6%，弱）（OI 9.4k）
量化解读： 存量 Put 重｜ATM IV 7.9%｜历史 Rank 2%（近端代理）｜IV/RV 0.25×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 490,858 股

📆 12-29 Forward Structure
存量OI: C 50.5k / P 68.4k，今日变化ΔOI: C +7.7k / P +9.0k，平值价格ATM: C $2.98 / P $3.92 ｜ ATM IV 10.6%，净 delta 敞口 233k shares
Top ΔOI: P 660 +2,215 ｜ C 685 +1,985 ｜ P 645 +1,780
仓位参考: Max Pain 665 ｜ Call Wall 670（-1.6%）（OI 18.3k） ｜ Put Wall 665（-2.3%）（OI 21.2k）
量化解读： 存量 Put 重｜ATM IV 10.6%｜历史 Rank 2%（近端代理）｜IV/RV 0.33×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 232,698 股

📆 12-30 Forward Structure
存量OI: C 34.5k / P 42.0k，今日变化ΔOI: C +9.2k / P +16.3k，平值价格ATM: C $3.80 / P $4.85 ｜ ATM IV 12.0%，净 delta 敞口 230k shares
Top ΔOI: C 675 +2,226 ｜ C 687 +1,806
仓位参考: Max Pain 667 ｜ Call Wall 695（+2.1%，弱）（OI 4.7k） ｜ Put Wall 662（-2.8%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 12.0%｜历史 Rank 2%（近端代理）｜IV/RV 0.38×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 229,793 股

12-31（MEDIUM △）Top ΔOI: 640P -3,626 ｜ 680C -3,301
12-31（MEDIUM △）仓位参考: Max Pain 665 ｜ Call Wall 700（+2.8%，弱）（OI 26.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/QQQ_evening.json