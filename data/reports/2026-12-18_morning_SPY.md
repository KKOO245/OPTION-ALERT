# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $718.86 ｜ QQQ $668.62
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-21 710P ΔOI +6,093（距现价 -1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 719.14 → 今开 716.97（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 719.93 ｜ 低 714.70

Options: P/C成交量 0.62 | OI比 1.61 | ATM IV 26.0% | Skew 1.4pp | Term 0.63 | ExpMove ±1.0%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.63，近月 IV 高于远月）｜保护溢价薄（Skew 1.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.61×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 57% ｜ P/C OI(近端) 31%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 57%）｜近端持仓结构中性（P/C OI 分位 31%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-21（3D）±1.0% ｜ 12-22（4D）±1.2% ｜ 12-23（5D）±1.4% ｜ 12-24（6D）±1.6%
   ⇒ IV–VIX Spread: +6.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 42,882,899 | GEX Change vs 上次快照 -85,622,093 | Flip: Primary Flip: 717.44（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 86%（带内） ｜ IV 有效性: VALID 2709 / LOW 640 / INVALID 2601
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 717.44（全链重定价，覆盖 86%）
最近结构参考: Flip 717（现价高于该位 0.0%）
量化视角： 正 Gamma（4288万，历史分位 57%，中性区）｜正 Gamma 减弱（8562万）｜现价位于 Flip 上方 0.05%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 730（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 717（全链重定价，覆盖 86%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 480.0P — Vol 70（Yahoo补） | 最新价 $0.01 | OI 104220→194220 (ΔOI +90000张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增90000张（+86.4% vs前日OI），连续性待观察（方向未知）
12-18 350.0P — Vol 2（Yahoo补） | 最新价 $0.01 | OI 51188→96188 (ΔOI +45000张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增45000张（+87.9% vs前日OI），连续性待观察（方向未知）
12-18 610.0P — Vol 320 | 最新价 $0.01 | OI 52613→97429 (ΔOI +44816张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增44816张（+85.2% vs前日OI），连续性待观察（方向未知）
12-18 734.0C — Vol 25,597 | 最新价 $0.07 | OI 8195→20499 (ΔOI +12304张) | ΔOI/Volume 48.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12304张（+150.1% vs前日OI），连续性待观察（方向未知）
12-31 690.0P — Vol 16,212 | 最新价 $2.76 | OI 17044→29137 (ΔOI +12093张) | ΔOI/Volume 74.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12093张（+71.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 204,213 张（Put 191,909 / Call 12,304），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 1613.8k / P 2593.1k，今日成交量: C 871.4k / P 541.6k，平值价格ATM: C $2.03 / P $1.98 ｜ ATM IV 26.0%，预期波动 ±0.6%，Max Pain 730
Top ΔOI: P 480 +90,000 ｜ P 350 +45,000 ｜ P 610 +44,816

📆 Forward Expiration Structure

12-21  C -5.6k / P +54.7k ｜ Activity HIGH ｜ 3D
12-22  C -6.0k / P +17.1k ｜ Activity HIGH ｜ 4D
12-23  C +2.7k / P +13.5k ｜ Activity HIGH ｜ 5D
12-24  C +23.7k / P +45.3k ｜ Activity HIGH ｜ 6D

📆 12-21 Forward Structure
存量OI: C 147.6k / P 114.0k，今日变化ΔOI: C -5.6k / P +54.7k，平值价格ATM: C $3.61 / P $3.37 ｜ ATM IV 13.0%，净 delta 敞口 -3.2M shares
Top ΔOI: P 670 +6,662 ｜ P 710 +6,093 ｜ P 705 +6,079
仓位参考: Max Pain 710 ｜ Call Wall 720（+0.3%，弱）（OI 6.1k） ｜ Put Wall 710（-1.1%，弱）（OI 6.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 13.0%｜历史 Rank 90%（近端代理）｜IV/RV 0.57×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 3,218,851 股

📆 12-22 Forward Structure
存量OI: C 81.5k / P 60.3k，今日变化ΔOI: C -6.0k / P +17.1k，平值价格ATM: C $4.56 / P $4.30 ｜ ATM IV 14.4%，净 delta 敞口 -1.8M shares
Top ΔOI: C 690 -4,622 ｜ P 685 +3,733 ｜ P 690 +3,700
仓位参考: Max Pain 705 ｜ Call Wall 705（-1.8%）（OI 7.2k） ｜ Put Wall 710（-1.1%，弱）（OI 3.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 14.4%｜历史 Rank 90%（近端代理）｜IV/RV 0.63×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,793,109 股

📆 12-23 Forward Structure
存量OI: C 80.9k / P 56.0k，今日变化ΔOI: C +2.7k / P +13.5k，平值价格ATM: C $5.46 / P $4.97 ｜ ATM IV 15.1%，净 delta 敞口 -1.0M shares
Top ΔOI: C 734 +6,606 ｜ C 711 -4,430 ｜ P 680 +3,600
仓位参考: Max Pain 705 ｜ Call Wall 734（+2.3%）（OI 7.0k） ｜ Put Wall 705（-1.8%，弱）（OI 2.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 15.1%｜历史 Rank 90%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 负 1,003,946 股

📆 12-24 Forward Structure
存量OI: C 258.5k / P 238.8k，今日变化ΔOI: C +23.7k / P +45.3k，平值价格ATM: C $5.98 / P $5.40 ｜ ATM IV 15.3%，净 delta 敞口 -1.7M shares
Top ΔOI: P 695 +9,056 ｜ P 700 +8,603 ｜ C 725 +7,105
仓位参考: Max Pain 715 ｜ Call Wall 725（+1.0%，弱）（OI 11.2k） ｜ Put Wall 700（-2.5%，弱）（OI 13.9k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 15.3%｜历史 Rank 90%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 负 1,737,456 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/SPY_morning.json