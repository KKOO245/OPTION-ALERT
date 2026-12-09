# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.34 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 12:33） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-10 627P ΔOI +10,296（距现价 -3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-15 545P ΔOI +7,896 占该期限总 OI 16.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 659.2）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 649.73 → 今开 646.61（-0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 655.39 ｜ 低 646.49

Options: P/C成交量 1.22 | OI比 1.53 | ATM IV 37.1% | Skew 5.4pp | Term 0.73 | ExpMove ±2.3%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价中性（Skew 5.4pp）｜当日成交偏 Put（P/C量 1.22）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.22×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.53×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 21% ｜ P/C OI(近端) 41%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 21%）｜近端持仓结构中性（P/C OI 分位 41%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-10（1D）±2.3% ｜ 12-11（2D）±2.8% ｜ 12-14（5D）±3.2% ｜ 12-15（6D）±3.5%
   ⇒ IV–VIX Spread: +16.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -487,757,425 | GEX Change vs 上次快照 -86,714,802 | Flip: Candidates 659.19 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 49%（带内） ｜ IV 有效性: VALID 0 / LOW 3944 / INVALID 2878
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: ≈659（全链重定价，覆盖 49%，CONDITIONAL）
最近结构参考: Flip 659（现价低于该位 1.6%）
量化视角： 负 Gamma（4.88亿，历史分位偏负区，比 79% 的交易日更负）｜负 Gamma 加深（8671万）｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 650（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 659（全链重定价，覆盖 49%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 555.0P — Vol 820 | 最新价 $0.07 | OI 8556→30925 (ΔOI +22369张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22369张（+261.4% vs前日OI），连续性待观察（方向未知）
12-09 637.0P — Vol 17,080 | 最新价 $1.38 | OI 725→13946 (ΔOI +13221张) | ΔOI/Volume 77.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13221张（+1823.6% vs前日OI），连续性待观察（方向未知）
12-11 645.0P — Vol 18,664 | 最新价 $6.97 | OI 4126→17311 (ΔOI +13185张) | ΔOI/Volume 70.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13185张（+319.6% vs前日OI），连续性待观察（方向未知）
12-09 627.0P — Vol 14,749 | 最新价 $0.34 | OI 274→11924 (ΔOI +11650张) | ΔOI/Volume 79.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11650张（+4251.8% vs前日OI），连续性待观察（方向未知）
12-10 627.0P — Vol 10,523 | 最新价 $1.51 | OI 335→10631 (ΔOI +10296张) | ΔOI/Volume 97.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10296张（+3073.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 70,721 张（Put 70,721 / Call 0），跨 3 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $13M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 127.5k / P 194.7k，今日成交量: C 322.1k / P 394.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 37.1%，预期波动 ±0.0%，Max Pain 650
Top ΔOI: P 637 +13,221 ｜ P 627 +11,650 ｜ C 664 +9,578

📆 Forward Expiration Structure

12-10  C +22.9k / P +61.2k ｜ Activity HIGH ｜ 1D
12-11  C +35.2k / P +110.8k ｜ Activity HIGH ｜ 2D
12-14  C +10.4k / P +20.8k ｜ Activity HIGH ｜ 5D
12-15  C +8.8k / P +20.4k ｜ Activity HIGH ｜ 6D

📆 12-10 Forward Structure
存量OI: C 55.0k / P 110.0k，今日变化ΔOI: C +22.9k / P +61.2k，平值价格ATM: C $8.08 / P $6.96 ｜ ATM IV 38.7%，净 delta 敞口 101k shares
Top ΔOI: P 627 +10,296 ｜ P 637 +10,210 ｜ C 650 +8,015
仓位参考: Max Pain 650 ｜ Call Wall 650（+0.2%）（OI 8.2k） ｜ Put Wall 637（-1.8%，弱）（OI 10.6k）
量化解读： 存量 Put 重｜ATM IV 38.7%｜历史 Rank 92%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 101,361 股

📆 12-11 Forward Structure
存量OI: C 195.4k / P 349.0k，今日变化ΔOI: C +35.2k / P +110.8k，平值价格ATM: C $9.60 / P $8.23 ｜ ATM IV 37.7%，净 delta 敞口 -526k shares
Top ΔOI: P 555 +22,369 ｜ P 645 +13,185 ｜ P 627 +10,137
仓位参考: Max Pain 656 ｜ Call Wall 660（+1.8%，弱）（OI 6.3k） ｜ Put Wall 645（-0.5%，弱）（OI 17.3k）
量化解读： 存量 Put 重｜ATM IV 37.7%｜历史 Rank 92%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 526,118 股

📆 12-14 Forward Structure
存量OI: C 29.9k / P 36.9k，今日变化ΔOI: C +10.4k / P +20.8k，平值价格ATM: C $11.50 / P $9.02 ｜ ATM IV 30.5%，净 delta 敞口 60k shares
Top ΔOI: P 600 +3,060 ｜ P 590 +1,478
仓位参考: Max Pain 655 ｜ Call Wall 660（+1.8%，弱）（OI 1.5k） ｜ Put Wall 640（-1.3%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 30.5%｜历史 Rank 92%（近端代理）｜IV/RV 0.79×（近似）｜净 delta 敞口 正 59,848 股

📆 12-15 Forward Structure
存量OI: C 16.5k / P 30.3k，今日变化ΔOI: C +8.8k / P +20.4k，平值价格ATM: C $12.16 / P $10.27 ｜ ATM IV 30.8%，净 delta 敞口 116k shares
Top ΔOI: P 545 +7,896 ｜ P 600 +2,608
仓位参考: Max Pain 650 ｜ Call Wall 650（+0.2%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜ATM IV 30.8%｜历史 Rank 92%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 正 116,428 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/QQQ_morning.json