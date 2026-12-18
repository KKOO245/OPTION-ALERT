# 期权晚报 2026-12-18（快照 16:41 ET）

📊 市场环境

SPY $727.39 ｜ QQQ $677.90
VIX 17.39 ↓14.7%（5D -25.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-21 710P ΔOI +6,093（距现价 -2.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 716.0）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SPY---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 716.97 → 收盘 727.39（+1.5%） ｜ 今日高 728.45 ｜ 低 714.70 ｜ 昨收 719.14 → 收盘 727.39（+1.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.69 | OI比 1.61 | ATM IV 15.5% | Skew 2.7pp | Term 0.91 | ExpMove ±0.7%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构正常（Term 0.91）｜保护溢价中性（Skew 2.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.61×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 72% ｜ P/C OI(近端) 31%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 72%）｜近端持仓结构中性（P/C OI 分位 31%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-21（3D）±0.7% ｜ 12-22（4D）±0.9% ｜ 12-23（5D）±1.1% ｜ 12-24（6D）±1.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 780,957,180 | GEX Change vs 上次快照 738,074,281 | Flip: Candidates 715.99 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 80%（带内） ｜ IV 有效性: VALID 2746 / LOW 609 / INVALID 2595
结构观察区: ≈716（全链重定价，覆盖 80%，CONDITIONAL）
最近结构参考: Flip 716（现价高于该位 1.6%）
量化视角： 正 Gamma（7.81亿，历史分位 72%，中性区）｜正 Gamma 增强（+7.38亿）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 730（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 716（全链重定价，覆盖 80%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-22 750.0C — Vol 1,006 | 最新价 $2.75 | OI 536→58843 (ΔOI +58307张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增58307张（+10878.2% vs前日OI），连续性待观察（方向未知）
01-22 755.0C — Vol 858 | 最新价 $1.88 | OI 499→58661 (ΔOI +58162张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增58162张（+11655.7% vs前日OI），连续性待观察（方向未知）
01-15 605.0P — Vol 135 | 最新价 $0.83 | OI 55628→75551 (ΔOI +19923张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19923张（+35.8% vs前日OI），连续性待观察（方向未知）
01-15 535.0P — Vol 116 | 最新价 $0.34 | OI 51810→71686 (ΔOI +19876张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19876张（+38.4% vs前日OI），连续性待观察（方向未知）
01-22 760.0C — Vol 328 | 最新价 $1.15 | OI 363→14703 (ΔOI +14340张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14340张（+3950.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 170,608 张（Put 39,799 / Call 130,809），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-21  C -5.6k / P +54.7k ｜ Activity HIGH ｜ 3D
12-22  C -6.0k / P +17.1k ｜ Activity HIGH ｜ 4D
12-23  C +2.7k / P +13.5k ｜ Activity HIGH ｜ 5D
12-24  C +23.7k / P +45.3k ｜ Activity HIGH ｜ 6D

📆 12-21 Forward Structure
存量OI: C 147.6k / P 114.0k，今日变化ΔOI: C -5.6k / P +54.7k，平值价格ATM: C $2.65 / P $2.19 ｜ ATM IV 9.1%，净 delta 敞口 -2.5M shares
Top ΔOI: P 670 +6,662 ｜ P 710 +6,093 ｜ P 705 +6,079
仓位参考: Max Pain 710 ｜ Call Wall 720（-1.0%，弱）（OI 6.1k） ｜ Put Wall 710（-2.4%，弱）（OI 6.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 9.1%｜历史 Rank 62%（近端代理）｜IV/RV 0.40×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 2,484,498 股

📆 12-22 Forward Structure
存量OI: C 81.5k / P 60.3k，今日变化ΔOI: C -6.0k / P +17.1k，平值价格ATM: C $3.56 / P $3.01 ｜ ATM IV 10.7%，净 delta 敞口 -1.8M shares
Top ΔOI: C 690 -4,622 ｜ P 685 +3,733 ｜ P 690 +3,700
仓位参考: Max Pain 705 ｜ Call Wall 714（-1.8%，弱）（OI 4.2k） ｜ Put Wall 710（-2.4%，弱）（OI 3.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 10.7%｜历史 Rank 62%（近端代理）｜IV/RV 0.47×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,750,571 股

📆 12-23 Forward Structure
存量OI: C 80.9k / P 56.0k，今日变化ΔOI: C +2.7k / P +13.5k，平值价格ATM: C $4.27 / P $3.63 ｜ ATM IV 11.5%，净 delta 敞口 -889k shares
Top ΔOI: C 734 +6,606 ｜ C 711 -4,430 ｜ P 680 +3,600
仓位参考: Max Pain 705 ｜ Call Wall 734（+0.9%）（OI 7.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 11.5%｜历史 Rank 62%（近端代理）｜IV/RV 0.50×（近似）｜净 delta 敞口 负 889,090 股

📆 12-24 Forward Structure
存量OI: C 258.5k / P 238.8k，今日变化ΔOI: C +23.7k / P +45.3k，平值价格ATM: C $4.83 / P $3.91 ｜ ATM IV 11.6%，净 delta 敞口 -571k shares
Top ΔOI: P 695 +9,056 ｜ P 700 +8,603 ｜ C 725 +7,105
仓位参考: Max Pain 715 ｜ Call Wall 725（-0.3%，弱）（OI 11.2k） ｜ Put Wall 710（-2.4%，弱）（OI 6.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 11.6%｜历史 Rank 62%（近端代理）｜IV/RV 0.51×（近似）｜净 delta 敞口 负 571,243 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/SPY_evening.json