# 期权晚报 2026-12-11（快照 21:00 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-12 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-14 720C ΔOI +5,916（距现价 +2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## SPY---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 702.84 → 收盘 705.29（+0.3%） ｜ 今日高 711.43 ｜ 低 701.80 ｜ 昨收 703.50 → 收盘 705.29（+0.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.19 | OI比 0.67 | ATM IV 16.4% | Skew 3.2pp | Term 1.21 | ExpMove ±1.2%（近端） | Rank 68%
量化视角： IV 中性（Rank 68%）｜期限结构正常偏陡（Term 1.21）｜保护溢价中性（Skew 3.2pp）｜⚠️ 重点观察：存量 Call 重（OI比 0.67）+ 当日成交偏 Put（P/C量 1.19）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.19×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.67×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 31% ｜ P/C OI(近端) 0%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 31%）｜近端持仓极端 Call 重（P/C OI 分位 0%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-14（3D）±1.2% ｜ 12-15（4D）±1.6% ｜ 12-16（5D）±1.9% ｜ 12-17（6D）±2.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,127,560,436 | GEX Change vs 上次快照 -128,018,065 | Flip: Primary Flip: 722.71（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 2614 / LOW 575 / INVALID 1871
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 722.71（全链重定价，覆盖 94%）
Put Wall 700（弱结构｜现价高于该位 0.8%）
最近结构参考: Put Wall 700（现价高于该位 0.8%）
量化视角： 负 Gamma（11.28亿，历史分位 31%，中性区）｜负 Gamma 加深（1.28亿）｜现价位于 Flip 下方 2.41%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 700（Put Wall，弱结构）；上方 711（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 723（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 585.0P — Vol 862 | 最新价 $1.44 | OI 6838→68667 (ΔOI +61829张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增61829张（+904.2% vs前日OI），连续性待观察（方向未知）
12-18 670.0P — Vol 11,926 | 最新价 $1.22 | OI 35043→51477 (ΔOI +16434张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16434张（+46.9% vs前日OI），连续性待观察（方向未知）
12-18 665.0P — Vol 8,956 | 最新价 $0.96 | OI 32208→48591 (ΔOI +16383张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16383张（+50.9% vs前日OI），连续性待观察（方向未知）
12-18 730.0C — Vol 30,285 | 最新价 $0.64 | OI 20794→34664 (ΔOI +13870张) | ΔOI/Volume 45.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13870张（+66.7% vs前日OI），连续性待观察（方向未知）
12-18 695.0P — Vol 10,441 | 最新价 $4.90 | OI 33279→45865 (ΔOI +12586张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12586张（+37.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 121,102 张（Put 107,232 / Call 13,870），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $17M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-14  C +71.7k / P +35.9k ｜ Activity HIGH ｜ 3D
12-15  C +35.9k / P +17.1k ｜ Activity HIGH ｜ 4D
12-16  C +8.7k / P +33.2k ｜ Activity HIGH ｜ 5D
12-17  C +20.8k / P +9.8k ｜ Activity HIGH ｜ 6D

📆 12-14 Forward Structure
存量OI: C 168.6k / P 113.0k，今日变化ΔOI: C +71.7k / P +35.9k，平值价格ATM: C $5.30 / P $3.25 ｜ ATM IV 16.4%，净 delta 敞口 1.0M shares
Top ΔOI: C 720 +5,916 ｜ C 723 +4,950 ｜ P 675 +4,810
仓位参考: Max Pain 711 ｜ Call Wall 723（+2.5%，弱）（OI 7.3k） ｜ Put Wall 700（-0.8%，弱）（OI 7.8k）
量化解读： 存量 Call 重｜ATM IV 16.4%｜历史 Rank 68%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 1,044,171 股

📆 12-15 Forward Structure
存量OI: C 102.4k / P 81.6k，今日变化ΔOI: C +35.9k / P +17.1k，平值价格ATM: C $6.81 / P $4.69 ｜ ATM IV 19.3%，净 delta 敞口 257k shares
Top ΔOI: P 690 +7,391 ｜ C 734 +3,947 ｜ C 729 +3,937
仓位参考: Max Pain 720 ｜ Call Wall 725（+2.8%，弱）（OI 3.0k） ｜ Put Wall 690（-2.2%，弱）（OI 10.2k）
量化解读： 存量 Call 重｜ATM IV 19.3%｜历史 Rank 68%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 257,216 股

📆 12-16 Forward Structure
存量OI: C 89.2k / P 88.1k，今日变化ΔOI: C +8.7k / P +33.2k，平值价格ATM: C $7.93 / P $5.76 ｜ ATM IV 20.7%，净 delta 敞口 75k shares
Top ΔOI: P 680 +11,942 ｜ C 735 -7,189 ｜ C 750 -7,189
仓位参考: Max Pain 717 ｜ Call Wall 725（+2.8%，弱）（OI 2.2k） ｜ Put Wall 685（-2.9%，弱）（OI 6.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 20.7%｜历史 Rank 68%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 正 74,780 股

📆 12-17 Forward Structure
存量OI: C 54.4k / P 22.1k，今日变化ΔOI: C +20.8k / P +9.8k，平值价格ATM: C $8.81 / P $6.68 ｜ ATM IV 21.5%，净 delta 敞口 58k shares
Top ΔOI: C 728 +3,719 ｜ C 733 +3,431 ｜ P 650 +1,199
仓位参考: Max Pain 718 ｜ Call Wall 725（+2.8%，弱）（OI 1.4k） ｜ Put Wall 718（+1.8%）（OI 5.5k）
量化解读： 存量 Call 重｜ATM IV 21.5%｜历史 Rank 68%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 正 57,797 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SPY_evening.json