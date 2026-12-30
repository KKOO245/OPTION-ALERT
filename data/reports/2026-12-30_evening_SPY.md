# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:02） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-31 755C ΔOI -26,040（距现价 +3.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 736.42 → 收盘 729.61（-0.9%） ｜ 今日高 736.98 ｜ 低 726.93 ｜ 昨收 736.27 → 收盘 729.61（-0.9%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2027-01-04，窗口结束前不做对错判定）

Options: P/C成交量 1.45 | OI比 0.97 | ATM IV 14.8% | Skew -2.7pp | Term 0.95 | ExpMove ±0.0%（近端） | Rank 59%
量化视角： IV 中性（Rank 59%）｜期限结构正常（Term 0.95）｜Put 保护异常便宜（Skew -2.7pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 1.45）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.45×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.97×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 51% ｜ P/C OI(近端) 2%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 51%）｜近端持仓极端 Call 重（P/C OI 分位 2%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.0% ｜ 01-04（5D）±1.0% ｜ 01-05（6D）±1.2% ｜ 01-06（7D）±1.3%
   ⇒ IV–VIX Spread: -2.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -209,972,046 | GEX Change vs 上次快照 -1,172,098,372 | Flip: Primary Flip: 730.69（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 89%（带内） ｜ IV 有效性: VALID 2601 / LOW 674 / INVALID 3237
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 730.69（全链重定价，覆盖 89%）
Call Wall 750（现价低于该位 2.7%）
最近结构参考: Flip 731（现价低于该位 0.1%）
量化视角： 负 Gamma（2.10亿，历史分位 51%，中性区）｜由正转负（11.72亿）｜现价位于 Flip 下方 0.15%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 735（MaxPain，仅结算参考） / 750（Call Wall）。
• Gamma 区域：切换参考 731（全链重定价，覆盖 89%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 725.0P — Vol 13,830 | 最新价 $0.33 | OI 10253→18985 (ΔOI +8732张) | ΔOI/Volume 63.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8732张（+85.2% vs前日OI），连续性待观察（方向未知）
12-31 740.0C — Vol 36,938 | 最新价 $1.05 | OI 36625→44620 (ΔOI +7995张) | ΔOI/Volume 21.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7995张（+21.8% vs前日OI），连续性待观察（方向未知）
01-08 726.0P — Vol 195 | 最新价 $2.23 | OI 711→8688 (ΔOI +7977张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7977张（+1121.9% vs前日OI），连续性待观察（方向未知）
01-29 754.0P — Vol 5 | 最新价 $19.53 | OI 204→7969 (ΔOI +7765张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7765张（+3806.4% vs前日OI），连续性待观察（方向未知）
12-31 735.0P — Vol 30,705 | 最新价 $2.00 | OI 10265→17415 (ΔOI +7150张) | ΔOI/Volume 23.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7150张（+69.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 39,619 张（Put 31,624 / Call 7,995），跨 3 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $18M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +14.9k / P +42.5k ｜ Activity MEDIUM △ ｜ 1D
01-04  C +18.4k / P +6.8k ｜ Activity HIGH ｜ 5D
01-05  C +18.6k / P +13.7k ｜ Activity HIGH ｜ 6D
01-06  C +7.9k / P +5.9k ｜ Activity HIGH ｜ 7D

📆 12-31 Forward Structure
存量OI: C 1079.1k / P 1216.1k，今日变化ΔOI: C +14.9k / P +42.5k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 20.9%，净 delta 敞口 -1.7M shares
Top ΔOI: C 755 -26,040 ｜ P 730 +10,580 ｜ C 745 -9,462
仓位参考: Max Pain 730 ｜ Call Wall 745（+2.1%，弱）（OI 63.7k） ｜ Put Wall 730（+0.1%，弱）（OI 43.7k）
量化解读： 存量两侧均衡｜ATM IV 20.9%｜历史 Rank 59%（近端代理）｜IV/RV 0.96×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,678,864 股

📆 01-04 Forward Structure
存量OI: C 115.9k / P 74.2k，今日变化ΔOI: C +18.4k / P +6.8k，平值价格ATM: C $3.71 / P $3.39 ｜ ATM IV 10.3%，净 delta 敞口 117k shares
Top ΔOI: P 725 +3,424 ｜ P 730 -3,296 ｜ P 735 -3,071
仓位参考: Max Pain 735 ｜ Call Wall 750（+2.8%）（OI 13.8k） ｜ Put Wall 729（-0.1%，弱）（OI 6.5k）
量化解读： 存量 Call 重｜ATM IV 10.3%｜历史 Rank 59%（近端代理）｜IV/RV 0.48×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 116,976 股

📆 01-05 Forward Structure
存量OI: C 47.2k / P 40.2k，今日变化ΔOI: C +18.6k / P +13.7k，平值价格ATM: C $4.46 / P $4.03 ｜ ATM IV 11.3%，净 delta 敞口 -306k shares
Top ΔOI: C 743 +4,572 ｜ C 749 +4,567 ｜ P 706 +2,027
仓位参考: Max Pain 734 ｜ Call Wall 749（+2.7%，弱）（OI 4.8k） ｜ Put Wall 734（+0.6%，弱）（OI 6.2k）
量化解读： 存量两侧均衡｜ATM IV 11.3%｜历史 Rank 59%（近端代理）｜IV/RV 0.52×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 305,830 股

📆 01-06 Forward Structure
存量OI: C 30.2k / P 21.3k，今日变化ΔOI: C +7.9k / P +5.9k，平值价格ATM: C $5.09 / P $4.53 ｜ ATM IV 11.9%，净 delta 敞口 -65k shares
Top ΔOI: P 675 +996 ｜ C 752 +943 ｜ C 738 +858
仓位参考: Max Pain 736 ｜ Call Wall 750（+2.8%）（OI 4.7k） ｜ Put Wall 713（-2.3%，弱）（OI 3.1k）
量化解读： 存量 Call 重｜ATM IV 11.9%｜历史 Rank 59%（近端代理）｜IV/RV 0.55×（近似）｜净 delta 敞口 负 64,669 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.1% ｜ 超额 +2.1pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/SPY_evening.json