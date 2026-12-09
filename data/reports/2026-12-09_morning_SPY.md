# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.34 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 12:34） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-10 715P ΔOI -16,200（距现价 -1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 732.5）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 724.36 → 今开 722.22（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 727.61 ｜ 低 721.95

Options: P/C成交量 1.33 | OI比 1.78 | ATM IV 24.3% | Skew 3.6pp | Term 0.73 | ExpMove ±1.5%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价中性（Skew 3.6pp）｜当日成交偏 Put（P/C量 1.33）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.33×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.78×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 31% ｜ P/C OI(近端) 45%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 31%）｜近端持仓结构中性（P/C OI 分位 45%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-10（1D）±1.5% ｜ 12-11（2D）±1.7% ｜ 12-14（5D）±2.0% ｜ 12-15（6D）±2.2%
   ⇒ IV–VIX Spread: +3.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,126,365,575 | GEX Change vs 上次快照 -154,729,461 | Flip: Candidates 732.51 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 49%（带内） ｜ IV 有效性: VALID 0 / LOW 3646 / INVALID 2644
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: ≈733（全链重定价，覆盖 49%，CONDITIONAL）
最近结构参考: Flip 733（现价低于该位 1.3%）
量化视角： 负 Gamma（11.26亿，历史分位 31%，中性区）｜负 Gamma 加深（1.55亿）｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 725（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 733（全链重定价，覆盖 49%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-09 715.0P — Vol 71,052 | 最新价 $1.10 | OI 1291→75995 (ΔOI +74704张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增74704张（+5786.5% vs前日OI），连续性待观察（方向未知）
12-09 705.0P — Vol 42,823 | 最新价 $0.20 | OI 5213→73717 (ΔOI +68504张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增68504张（+1314.1% vs前日OI），连续性待观察（方向未知）
01-08 750.0C — Vol 1,677 | 最新价 $3.61 | OI 1795→30377 (ΔOI +28582张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增28582张（+1592.3% vs前日OI），连续性待观察（方向未知）
01-08 765.0C — Vol 376 | 最新价 $1.11 | OI 916→28793 (ΔOI +27877张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增27877张（+3043.3% vs前日OI），连续性待观察（方向未知）
12-18 680.0P — Vol 25,907 | 最新价 $1.58 | OI 44001→60137 (ΔOI +16136张) | ΔOI/Volume 62.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16136张（+36.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 215,803 张（Put 159,344 / Call 56,459），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $11M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 245.4k / P 435.8k，今日成交量: C 512.7k / P 680.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 24.3%，预期波动 ±0.0%，Max Pain 725
Top ΔOI: P 715 +74,704 ｜ P 705 +68,504 ｜ P 702 +12,069

📆 Forward Expiration Structure

12-10  C +43.9k / P +10.1k ｜ Activity HIGH ｜ 1D
12-11  C +63.4k / P -27.5k ｜ Activity HIGH ｜ 2D
12-14  C +39.5k / P +37.7k ｜ Activity HIGH ｜ 5D
12-15  C +20.7k / P +34.6k ｜ Activity HIGH ｜ 6D

📆 12-10 Forward Structure
存量OI: C 150.0k / P 175.3k，今日变化ΔOI: C +43.9k / P +10.1k，平值价格ATM: C $5.77 / P $4.92 ｜ ATM IV 24.8%，净 delta 敞口 1.5M shares
Top ΔOI: P 715 -16,200 ｜ P 730 -14,997 ｜ P 705 +8,083
仓位参考: Max Pain 730 ｜ Call Wall 740（+2.4%，弱）（OI 7.4k） ｜ Put Wall 730（+1.0%，弱）（OI 25.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 24.8%｜历史 Rank 90%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,493,312 股

📆 12-11 Forward Structure
存量OI: C 346.4k / P 440.8k，今日变化ΔOI: C +63.4k / P -27.5k，平值价格ATM: C $6.75 / P $5.82 ｜ ATM IV 24.0%，净 delta 敞口 2.7M shares
Top ΔOI: P 660 -28,137 ｜ P 685 -21,252 ｜ P 715 +7,806
仓位参考: Max Pain 730 ｜ Call Wall 735（+1.7%，弱）（OI 11.6k） ｜ Put Wall 725（+0.3%，弱）（OI 22.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 24.0%｜历史 Rank 90%（近端代理）｜IV/RV 0.96×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,738,029 股

📆 12-14 Forward Structure
存量OI: C 72.1k / P 63.0k，今日变化ΔOI: C +39.5k / P +37.7k，平值价格ATM: C $7.83 / P $6.79 ｜ ATM IV 19.7%，净 delta 敞口 212k shares
Top ΔOI: P 680 +11,911 ｜ C 778 +4,076 ｜ C 779 +3,500
仓位参考: Max Pain 725 ｜ Call Wall 735（+1.7%，弱）（OI 3.4k）
量化解读： 存量两侧均衡｜ATM IV 19.7%｜历史 Rank 90%（近端代理）｜IV/RV 0.79×（近似）｜净 delta 敞口 正 211,981 股

📆 12-15 Forward Structure
存量OI: C 44.0k / P 52.6k，今日变化ΔOI: C +20.7k / P +34.6k，平值价格ATM: C $8.56 / P $7.46 ｜ ATM IV 19.9%，净 delta 敞口 104k shares
Top ΔOI: P 580 +7,991 ｜ P 675 +3,611 ｜ P 685 +3,340
仓位参考: Max Pain 725 ｜ Call Wall 725（+0.3%，弱）（OI 1.8k） ｜ Put Wall 723（+0.0%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 19.9%｜历史 Rank 90%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 正 103,974 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/SPY_morning.json