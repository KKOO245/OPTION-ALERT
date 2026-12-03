# 期权晚报 2026-12-03（快照 16:40 ET）

📊 市场环境

SPY $739.18 ｜ QQQ $672.16
VIX 18.46 ↑0.4%（5D -31.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 47.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-04 750C ΔOI +18,266（距现价 +1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 733.10 → 收盘 739.18（+0.8%） ｜ 今日高 740.73 ｜ 低 732.98 ｜ 昨收 738.86 → 收盘 739.18（+0.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.01 | OI比 1.19 | ATM IV 13.9% | Skew 1.0pp | Term 1.04 | ExpMove ±0.7%（近端） | Rank 56%
量化视角： IV 中性（Rank 56%）｜期限结构正常（Term 1.04）｜保护溢价薄（Skew 1.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.01×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.19×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 61% ｜ P/C OI(近端) 7%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 61%）｜近端持仓极端 Call 重（P/C OI 分位 7%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-04（1D）±0.7% ｜ 12-07（4D）±1.0% ｜ 12-08（5D）±1.2% ｜ 12-09（6D）±1.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 237,725,947 | GEX Change vs 上次快照 367,885,937 | Flip: Primary Flip: 737.38（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 2660 / LOW 452 / INVALID 2488
结构观察区: Primary Flip 737.38（全链重定价，覆盖 95%）
最近结构参考: Flip 737（现价高于该位 0.2%）
量化视角： 正 Gamma（2.38亿，历史分位 61%，中性区）｜由负转正（+3.68亿）｜现价位于 Flip 上方 0.24%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 738（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 737（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +77.9k / P +52.8k ｜ Activity HIGH ｜ 1D
12-07  C +10.4k / P +22.0k ｜ Activity HIGH ｜ 4D
12-08  C +7.2k / P +24.7k ｜ Activity HIGH ｜ 5D
12-09  C +51.9k / P +15.4k ｜ Activity HIGH ｜ 6D

📆 12-04 Forward Structure
存量OI: C 490.8k / P 485.5k，今日变化ΔOI: C +77.9k / P +52.8k，平值价格ATM: C $2.90 / P $2.32 ｜ ATM IV 16.8%，净 delta 敞口 124k shares
Top ΔOI: C 750 +18,266 ｜ C 752 +15,302 ｜ C 745 +8,582
仓位参考: Max Pain 730 ｜ Call Wall 750（+1.5%）（OI 41.5k） ｜ Put Wall 720（-2.6%，弱）（OI 22.8k）
量化解读： 存量两侧均衡｜ATM IV 16.8%｜历史 Rank 56%（近端代理）｜IV/RV 0.65×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 123,641 股

📆 12-07 Forward Structure
存量OI: C 82.0k / P 95.5k，今日变化ΔOI: C +10.4k / P +22.0k，平值价格ATM: C $4.03 / P $3.40 ｜ ATM IV 12.0%，净 delta 敞口 -322k shares
Top ΔOI: P 730 +3,669 ｜ P 735 +3,444 ｜ P 738 +2,886
仓位参考: Max Pain 735 ｜ Call Wall 750（+1.5%，弱）（OI 5.0k） ｜ Put Wall 735（-0.6%，弱）（OI 7.5k）
量化解读： 存量两侧均衡｜ATM IV 12.0%｜历史 Rank 56%（近端代理）｜IV/RV 0.47×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 322,230 股

📆 12-08 Forward Structure
存量OI: C 39.0k / P 61.3k，今日变化ΔOI: C +7.2k / P +24.7k，平值价格ATM: C $4.78 / P $4.06 ｜ ATM IV 12.7%，净 delta 敞口 -2k shares
仓位参考: Max Pain 731 ｜ Call Wall 757（+2.4%，弱）（OI 5.6k）
量化解读： 存量 Put 重｜ATM IV 12.7%｜历史 Rank 56%（近端代理）｜IV/RV 0.50×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 2,200 股

📆 12-09 Forward Structure
存量OI: C 87.3k / P 121.4k，今日变化ΔOI: C +51.9k / P +15.4k，平值价格ATM: C $5.81 / P $4.91 ｜ ATM IV 14.1%，净 delta 敞口 36k shares
Top ΔOI: C 770 +13,776 ｜ C 765 +12,291 ｜ C 780 +8,882
仓位参考: Max Pain 737 ｜ Call Wall 760（+2.8%，弱）（OI 7.7k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 14.1%｜历史 Rank 56%（近端代理）｜IV/RV 0.55×（近似）｜净 delta 敞口 正 35,660 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/SPY_evening.json