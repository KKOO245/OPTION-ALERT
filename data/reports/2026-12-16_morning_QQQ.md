# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.07 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **事件差分**: 12-17（1D）ATM IV 37.1% vs 12-18 0.0%（差 +37.1pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-17 640C ΔOI +3,805（距现价 +0.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-22 530P ΔOI +8,007 占该期限总 OI 13.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 626.53 → 今开 637.32（+1.7%） | 较昨收变动（含盘初走势） ｜ 今日高 639.23 ｜ 低 626.34

Options: P/C成交量 1.29 | OI比 1.30 | ATM IV 43.1% | Skew 8.7pp | Term 0.63 | ExpMove ±2.2%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.63，近月 IV 高于远月）｜保护溢价显著（Skew 8.7pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 1.29）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.29×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.30×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 16% ｜ P/C OI(近端) 21%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 16%）｜近端持仓结构中性（P/C OI 分位 21%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-17（1D）±2.2% ｜ 12-18（2D）±0.0% ｜ 12-21（5D）±3.2% ｜ 12-22（6D）±3.5%
   ⇒ IV–VIX Spread: +18.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -599,101,905 | GEX Change vs 上次快照 291,342,766 | Flip: Primary Flip: 649.08（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 3000 / LOW 688 / INVALID 2638
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 649.08（全链重定价，覆盖 95%）
最近结构参考: Flip 649（现价低于该位 2.2%）
量化视角： 负 Gamma（5.99亿，历史分位偏负区，比 84% 的交易日更负）｜负 Gamma 缓解（+2.91亿）｜现价位于 Flip 下方 2.22%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 633（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 649（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 665.0C — Vol 15,890 | 最新价 $0.18 | OI 23471→33110 (ΔOI +9639张) | ΔOI/Volume 60.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9639张（+41.1% vs前日OI），连续性待观察（方向未知）
12-22 530.0P — Vol 8,126 | 最新价 $0.14 | OI 121→8128 (ΔOI +8007张) | ΔOI/Volume 98.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8007张（+6617.4% vs前日OI），连续性待观察（方向未知）
12-22 485.0P — Vol 7,407 | 最新价 $0.06 | OI 5→7412 (ΔOI +7407张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7407张（+148140.0% vs前日OI），连续性待观察（方向未知）
12-16 600.0P — Vol 13,684 | 最新价 $0.12 | OI 2588→9955 (ΔOI +7367张) | ΔOI/Volume 53.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7367张（+284.7% vs前日OI），连续性待观察（方向未知）
12-24 640.0C — Vol 9,338 | 最新价 $6.38 | OI 2255→9019 (ΔOI +6764张) | ΔOI/Volume 72.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6764张（+300.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 39,184 张（Put 22,781 / Call 16,403），跨 4 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 119.9k / P 155.9k，今日成交量: C 329.0k / P 423.9k，平值价格ATM: C $3.15 / P $3.29 ｜ ATM IV 43.1%，预期波动 ±1.0%，Max Pain 633
Top ΔOI: P 600 +7,367 ｜ C 633 +4,856 ｜ C 640 +4,657

📆 Forward Expiration Structure

12-17  C +12.6k / P +10.2k ｜ Activity HIGH ｜ 1D
12-18  C +39.3k / P -54.6k ｜ Activity HIGH ｜ 2D
12-21  C +9.0k / P +24.7k ｜ Activity HIGH ｜ 5D
12-22  C +5.9k / P +26.2k ｜ Activity HIGH ｜ 6D

📆 12-17 Forward Structure
存量OI: C 58.3k / P 58.5k，今日变化ΔOI: C +12.6k / P +10.2k，平值价格ATM: C $3.40 / P $10.67 ｜ ATM IV 37.1%，净 delta 敞口 339k shares
Top ΔOI: C 640 +3,805 ｜ P 631 +1,339 ｜ P 600 +1,254
仓位参考: Max Pain 640 ｜ Call Wall 640（+0.8%，弱）（OI 4.2k） ｜ Put Wall 620（-2.3%，弱）（OI 2.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 37.1%｜历史 Rank 95%（近端代理）｜IV/RV 1.55×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 339,063 股

📆 12-18 Forward Structure
存量OI: C 2107.2k / P 1739.3k，今日变化ΔOI: C +39.3k / P -54.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 5.6M shares
Top ΔOI: P 670 -21,728 ｜ C 665 +9,639 ｜ P 675 -6,569
仓位参考: Max Pain 650 ｜ Call Wall 650（+2.4%，弱）（OI 46.0k） ｜ Put Wall 640（+0.8%，弱）（OI 56.7k）
量化解读： 存量 Call 重｜净 delta 敞口 正 5,560,024 股

📆 12-21 Forward Structure
存量OI: C 26.3k / P 70.3k，今日变化ΔOI: C +9.0k / P +24.7k，平值价格ATM: C $6.02 / P $14.58 ｜ ATM IV 28.6%，净 delta 敞口 77k shares
Top ΔOI: P 600 +3,423 ｜ P 575 +1,911
仓位参考: Max Pain 647 ｜ Call Wall 630（-0.7%，弱）（OI 2.2k） ｜ Put Wall 630（-0.7%，弱）（OI 1.8k）
量化解读： 存量 Put 重｜ATM IV 28.6%｜历史 Rank 95%（近端代理）｜IV/RV 1.20×（近似）｜净 delta 敞口 正 77,046 股

📆 12-22 Forward Structure
存量OI: C 17.2k / P 43.3k，今日变化ΔOI: C +5.9k / P +26.2k，平值价格ATM: C $7.00 / P $15.32 ｜ ATM IV 29.3%，净 delta 敞口 -3k shares
Top ΔOI: P 530 +8,007 ｜ P 590 +1,856
仓位参考: Max Pain 640 ｜ Call Wall 650（+2.4%）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 29.3%｜历史 Rank 95%（近端代理）｜IV/RV 1.23×（近似）｜净 delta 敞口 负 2,544 股

📅 事件差分（观察，非因果）: 12-17（1D）ATM IV 37.1% vs 12-18 0.0%（差 +37.1pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/QQQ_morning.json