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
🟡 **近现价集中开仓**: 12-14 42C ΔOI +688（距现价 +3.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 40.72 → 今开 41.36（+1.6%） | 较昨收变动（含盘初走势） ｜ 今日高 41.95 ｜ 低 41.36

Options: P/C成交量 0.46 | OI比 0.50 | ATM IV 70.0% | Skew 1.2pp | Term 0.70 | ExpMove ±0.0%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价薄（Skew 1.2pp）｜存量 Call 偏重（OI比 0.50）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.50×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±0.0% ｜ 12-14（5D）±5.7% ｜ 12-16（7D）±6.7% ｜ 12-18（9D）±0.0%
   ⇒ IV–VIX Spread: +49.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 60,661,604 | GEX Change vs 上次快照 8,339,819 | Flip: Primary Flip: 38.69（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 923 / LOW 273 / INVALID 856
结构观察区: Primary Flip 38.69（全链重定价，覆盖 99%）
最近结构参考: Flip 39（现价高于该位 5.4%）
量化视角： 正 Gamma（6066万，无历史分位）｜正 Gamma 增强（+834万）｜现价位于 Flip 上方 5.39%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 39（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 47.0C — Vol 5,228 | 最新价 $0.59 | OI 107→5339 (ΔOI +5232张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5232张（+4889.7% vs前日OI），连续性待观察（方向未知）
01-08 49.0C — Vol 5,207 | 最新价 $0.39 | OI 16→5215 (ΔOI +5199张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5199张（+32493.8% vs前日OI），连续性待观察（方向未知）
12-09 48.0C — Vol 295 | 最新价 $0.01 | OI 75→2489 (ΔOI +2414张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2414张（+3218.7% vs前日OI），连续性待观察（方向未知）
12-11 44.5C — Vol 460 | 最新价 $0.11 | OI 626→2972 (ΔOI +2346张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2346张（+374.8% vs前日OI），连续性待观察（方向未知）
12-09 42.0C — Vol 3,426 | 最新价 $0.18 | OI 1180→3337 (ΔOI +2157张) | ΔOI/Volume 63.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2157张（+182.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 17,348 张（Put 0 / Call 17,348），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 33.0k / P 16.3k，今日成交量: C 17.2k / P 8.0k，平值价格ATM: C $0.45 / P $0.78 ｜ ATM IV 70.0%，预期波动 ±3.0%，Max Pain 40
Top ΔOI: C 48 +2,414 ｜ C 42 +2,157 ｜ C 44 +2,140

📆 Forward Expiration Structure

12-11  C +10.1k / P +4.8k ｜ Activity HIGH ｜ 2D
12-14  C +2.7k / P +3.3k ｜ Activity HIGH ｜ 5D
12-16  C +1.4k / P +2.9k ｜ Activity HIGH ｜ 7D
12-18  C -3.3k / P +2.6k ｜ Activity HIGH ｜ 9D

📆 12-11 Forward Structure
存量OI: C 105.5k / P 51.2k，今日变化ΔOI: C +10.1k / P +4.8k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 75k shares
Top ΔOI: C 44 +2,346 ｜ C 44 +1,392
仓位参考: Max Pain 40 ｜ Call Wall 44（+7.9%，弱）（OI 7.7k） ｜ Put Wall 40（-1.9%）（OI 11.6k）
量化解读： 存量 Call 重｜净 delta 敞口 正 75,492 股

📆 12-14 Forward Structure
存量OI: C 8.0k / P 7.7k，今日变化ΔOI: C +2.7k / P +3.3k，平值价格ATM: C $1.05 / P $1.29 ｜ ATM IV 55.6%，净 delta 敞口 -7k shares
Top ΔOI: C 42 +688
仓位参考: Max Pain 41 ｜ Call Wall 42（+3.0%，弱）（OI 1.5k） ｜ Put Wall 39（-4.4%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 55.6%｜历史 Rank 94%（近端代理）｜IV/RV 1.09×（近似）｜净 delta 敞口 负 7,339 股

📆 12-16 Forward Structure
存量OI: C 3.9k / P 3.8k，今日变化ΔOI: C +1.4k / P +2.9k，平值价格ATM: C $1.27 / P $1.44 ｜ ATM IV 57.2%，净 delta 敞口 -17k shares
Top ΔOI: P 39 +632 ｜ C 42 +466
仓位参考: Max Pain 40 ｜ Call Wall 40（-1.9%，弱）（OI 0.7k） ｜ Put Wall 39.5（-3.1%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 57.2%｜历史 Rank 94%（近端代理）｜IV/RV 1.12×（近似）｜净 delta 敞口 负 16,692 股

📆 12-18 Forward Structure
存量OI: C 569.5k / P 239.6k，今日变化ΔOI: C -3.3k / P +2.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 101k shares
Top ΔOI: C 45 +1,852
仓位参考: Max Pain 45 ｜ Call Wall 40（-1.9%，弱）（OI 11.4k） ｜ Put Wall 43（+5.4%，弱）（OI 12.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜净 delta 敞口 正 101,223 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/SLV_morning.json