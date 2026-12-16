# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:39） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **近现价集中开仓**: 12-17 640C ΔOI +3,805（距现价 +0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-22 530P ΔOI +8,007 占该期限总 OI 13.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 637.32 → 收盘 638.94（+0.3%） ｜ 今日高 641.92 ｜ 低 627.83 ｜ 昨收 626.53 → 收盘 638.94（+2.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-23，窗口结束前不做对错判定）

Options: P/C成交量 1.25 | OI比 1.30 | ATM IV 38.1% | Skew 1.1pp | Term 0.72 | ExpMove ±1.4%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价薄（Skew 1.1pp）｜当日成交偏 Put（P/C量 1.25）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.25×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.30×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 24% ｜ P/C OI(近端) 21%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 24%）｜近端持仓结构中性（P/C OI 分位 21%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-17（1D）±1.4% ｜ 12-18（2D）±2.1% ｜ 12-21（5D）±2.7% ｜ 12-22（6D）±3.1%
   ⇒ IV–VIX Spread: +14.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -418,850,556 | GEX Change vs 上次快照 180,251,349 | Flip: Primary Flip: 648.97（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 2918 / LOW 606 / INVALID 2802
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 648.97（全链重定价，覆盖 94%）
最近结构参考: Flip 649（现价低于该位 1.5%）
量化视角： 负 Gamma（4.19亿，历史分位偏负区，比 76% 的交易日更负）｜负 Gamma 缓解（+1.80亿）｜现价位于 Flip 下方 1.55%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 633（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 649（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 550.0P — Vol 4,513 | 最新价 $0.09 | OI 70806→96032 (ΔOI +25226张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25226张（+35.6% vs前日OI），连续性待观察（方向未知）
12-31 630.0P — Vol 3,957 | 最新价 $16.64 | OI 21665→37674 (ΔOI +16009张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16009张（+73.9% vs前日OI），连续性待观察（方向未知）
12-21 535.0P — Vol 3 | 最新价 $0.11 | OI 33→8146 (ΔOI +8113张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8113张（+24584.8% vs前日OI），连续性待观察（方向未知）
01-15 670.0C — Vol 6,942 | 最新价 $4.67 | OI 27179→33752 (ΔOI +6573张) | ΔOI/Volume 94.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6573张（+24.2% vs前日OI），连续性待观察（方向未知）
12-31 620.0P — Vol 6,802 | 最新价 $12.63 | OI 15210→21231 (ΔOI +6021张) | ΔOI/Volume 88.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6021张（+39.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 61,942 张（Put 55,369 / Call 6,573），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $34M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-17  C +12.6k / P +10.2k ｜ Activity HIGH ｜ 1D
12-18  C +39.3k / P -54.6k ｜ Activity MEDIUM △ ｜ 2D
12-21  C +9.0k / P +24.7k ｜ Activity HIGH ｜ 5D
12-22  C +5.9k / P +26.2k ｜ Activity HIGH ｜ 6D

📆 12-17 Forward Structure
存量OI: C 58.3k / P 58.5k，今日变化ΔOI: C +12.6k / P +10.2k，平值价格ATM: C $4.68 / P $4.54 ｜ ATM IV 34.2%，净 delta 敞口 520k shares
Top ΔOI: C 640 +3,805 ｜ P 631 +1,339 ｜ P 600 +1,254
仓位参考: Max Pain 640 ｜ Call Wall 640（+0.2%，弱）（OI 4.2k） ｜ Put Wall 620（-3.0%，弱）（OI 2.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 34.2%｜历史 Rank 92%（近端代理）｜IV/RV 1.43×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 519,611 股

12-18（MEDIUM △）Top ΔOI: 670P -21,728 ｜ 665C +9,639
12-18（MEDIUM △）仓位参考: Max Pain 650 ｜ Call Wall 650（+1.7%，弱）（OI 46.0k） ｜ Put Wall 640（+0.2%，弱）（OI 56.7k）

📆 12-21 Forward Structure
存量OI: C 26.3k / P 70.3k，今日变化ΔOI: C +9.0k / P +24.7k，平值价格ATM: C $8.53 / P $8.84 ｜ ATM IV 28.0%，净 delta 敞口 160k shares
Top ΔOI: P 600 +3,423 ｜ P 575 +1,911
仓位参考: Max Pain 647 ｜ Call Wall 630（-1.4%，弱）（OI 2.2k） ｜ Put Wall 630（-1.4%，弱）（OI 1.8k）
量化解读： 存量 Put 重｜ATM IV 28.0%｜历史 Rank 92%（近端代理）｜IV/RV 1.17×（近似）｜净 delta 敞口 正 159,747 股

📆 12-22 Forward Structure
存量OI: C 17.2k / P 43.3k，今日变化ΔOI: C +5.9k / P +26.2k，平值价格ATM: C $9.75 / P $9.95 ｜ ATM IV 29.1%，净 delta 敞口 52k shares
Top ΔOI: P 530 +8,007 ｜ P 590 +1,856
仓位参考: Max Pain 640 ｜ Call Wall 650（+1.7%）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 29.1%｜历史 Rank 92%（近端代理）｜IV/RV 1.22×（近似）｜净 delta 敞口 正 52,054 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/QQQ_evening.json