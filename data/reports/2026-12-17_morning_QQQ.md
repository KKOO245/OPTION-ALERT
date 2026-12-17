# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $716.39 ｜ QQQ $663.02
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.6（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-18 680C ΔOI -6,311（距现价 +3.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 638.94 → 今开 650.73（+1.8%） | 较昨收变动（含盘初走势） ｜ 今日高 660.00 ｜ 低 650.19

Options: P/C成交量 0.93 | OI比 1.11 | ATM IV 34.4% | Skew 5.6pp | Term 0.73 | ExpMove ±1.6%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价中性（Skew 5.6pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.93×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.11×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 76% ｜ P/C OI(近端) 10%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 76%）｜近端持仓结构中性（P/C OI 分位 10%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-18（1D）±1.6% ｜ 12-21（4D）±2.2% ｜ 12-22（5D）±2.5% ｜ 12-23（6D）±2.8%
   ⇒ IV–VIX Spread: +13.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 264,510,738 | GEX Change vs 上次快照 683,361,294 | Flip: Primary Flip: 652.26（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 2919 / LOW 543 / INVALID 2822
结构观察区: Primary Flip 652.26（全链重定价，覆盖 98%）
最近结构参考: Flip 652（现价高于该位 0.8%）
量化视角： 正 Gamma（2.65亿，历史分位偏正区，比 76% 的交易日更正）｜由负转正（+6.83亿）｜现价位于 Flip 上方 0.83%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 638（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 652（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 650.0C — Vol 17,524 | 最新价 $15.19 | OI 15842→24845 (ΔOI +9003张) | ΔOI/Volume 51.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9003张（+56.8% vs前日OI），连续性待观察（方向未知）
12-17 650.0C — Vol 25,542 | 最新价 $0.78 | OI 1427→9973 (ΔOI +8546张) | ΔOI/Volume 33.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8546张（+598.9% vs前日OI），连续性待观察（方向未知）
01-15 620.0C — Vol 11,923 | 最新价 $31.85 | OI 4196→12364 (ΔOI +8168张) | ΔOI/Volume 68.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8168张（+194.7% vs前日OI），连续性待观察（方向未知）
12-21 500.0P — Vol 7,374 | 最新价 $0.04 | OI 6459→13813 (ΔOI +7354张) | ΔOI/Volume 99.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7354张（+113.9% vs前日OI），连续性待观察（方向未知）
12-18 609.0P — Vol 9,916 | 最新价 $0.55 | OI 1151→7769 (ΔOI +6618张) | ΔOI/Volume 66.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6618张（+575.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 39,689 张（Put 13,972 / Call 25,717），跨 4 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 134.6k / P 149.9k，今日成交量: C 468.0k / P 435.9k，平值价格ATM: C $2.47 / P $2.41 ｜ ATM IV 34.4%，预期波动 ±0.7%，Max Pain 638
Top ΔOI: C 650 +8,546 ｜ C 646 +4,939 ｜ C 640 +4,907

📆 Forward Expiration Structure

12-18  C +16.7k / P +21.3k ｜ Activity MEDIUM △ ｜ 1D
12-21  C +14.0k / P +37.2k ｜ Activity HIGH ｜ 4D
12-22  C +16.5k / P +7.7k ｜ Activity HIGH ｜ 5D
12-23  C +4.4k / P +5.2k ｜ Activity HIGH ｜ 6D

📆 12-18 Forward Structure
存量OI: C 2123.8k / P 1760.6k，今日变化ΔOI: C +16.7k / P +21.3k，平值价格ATM: C $5.48 / P $5.24 ｜ ATM IV 34.6%，净 delta 敞口 1.0M shares
Top ΔOI: P 609 +6,618 ｜ C 680 -6,311 ｜ C 677 +4,888
仓位参考: Max Pain 650 ｜ Call Wall 650（-1.2%，弱）（OI 45.9k） ｜ Put Wall 640（-2.7%，弱）（OI 55.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 34.6%｜历史 Rank 89%（近端代理）｜IV/RV 1.28×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,039,101 股

📆 12-21 Forward Structure
存量OI: C 40.3k / P 107.5k，今日变化ΔOI: C +14.0k / P +37.2k，平值价格ATM: C $6.77 / P $7.59 ｜ ATM IV 24.7%，净 delta 敞口 728k shares
Top ΔOI: C 650 +5,941 ｜ P 612 +3,669
仓位参考: Max Pain 645 ｜ Call Wall 650（-1.2%）（OI 7.8k）
量化解读： 存量 Put 重｜ATM IV 24.7%｜历史 Rank 89%（近端代理）｜IV/RV 0.91×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 728,059 股

📆 12-22 Forward Structure
存量OI: C 33.7k / P 51.0k，今日变化ΔOI: C +16.5k / P +7.7k，平值价格ATM: C $7.92 / P $8.68 ｜ ATM IV 25.9%，净 delta 敞口 781k shares
Top ΔOI: C 650 +3,488 ｜ C 654 +2,840
仓位参考: Max Pain 638 ｜ Call Wall 650（-1.2%）（OI 5.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 25.9%｜历史 Rank 89%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 正 781,111 股

📆 12-23 Forward Structure
存量OI: C 28.3k / P 22.7k，今日变化ΔOI: C +4.4k / P +5.2k，平值价格ATM: C $8.88 / P $9.35 ｜ ATM IV 26.7%，净 delta 敞口 144k shares
Top ΔOI: P 615 +890 ｜ C 662 +722 ｜ P 634 +335
仓位参考: Max Pain 640 ｜ Call Wall 640（-2.7%，弱）（OI 5.7k） ｜ Put Wall 650（-1.2%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 26.7%｜历史 Rank 89%（近端代理）｜IV/RV 0.98×（近似）｜净 delta 敞口 正 143,933 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 34.6% vs 12-21 24.7%（差 +9.9pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/QQQ_morning.json