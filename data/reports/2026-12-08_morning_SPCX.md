# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $646.93
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-08

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-09 130C ΔOI +2,182（距现价 -0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 128.20 → 今开 128.40（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 132.59 ｜ 低 127.99

Options: P/C成交量 0.46 | OI比 0.97 | ATM IV 81.6% | Skew 7.2pp | Term 0.80 | ExpMove ±3.8%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价显著（Skew 7.2pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.97×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-09（1D）±3.8% ｜ 12-11（3D）±0.0% ｜ 12-14（6D）±6.7% ｜ 12-16（8D）±8.6%
   ⇒ IV–VIX Spread: +58.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -14,425,945 | GEX Change vs 上次快照 46,682,398 | Flip: Primary Flip: 131.90（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 756 / LOW 190 / INVALID 1558
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 131.90（全链重定价，覆盖 100%）
最近结构参考: Flip 132（现价低于该位 0.9%）
量化视角： 负 Gamma（1443万，无历史分位）｜负 Gamma 缓解（+4668万）｜现价位于 Flip 下方 0.85%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 130（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 145.0C — Vol 29,151 | 最新价 $0.25 | OI 14543→41276 (ΔOI +26733张) | ΔOI/Volume 91.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增26733张（+183.8% vs前日OI），连续性待观察（方向未知）
12-11 147.0C — Vol 26,529 | 最新价 $0.16 | OI 2192→24429 (ΔOI +22237张) | ΔOI/Volume 83.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22237张（+1014.5% vs前日OI），连续性待观察（方向未知）
12-11 137.0C — Vol 17,979 | 最新价 $1.14 | OI 1365→16502 (ΔOI +15137张) | ΔOI/Volume 84.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15137张（+1108.9% vs前日OI），连续性待观察（方向未知）
12-11 131.0C — Vol 4,645 | 最新价 $2.98 | OI 782→4156 (ΔOI +3374张) | ΔOI/Volume 72.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3374张（+431.5% vs前日OI），连续性待观察（方向未知）
12-11 136.0C — Vol 3,969 | 最新价 $1.37 | OI 1579→4042 (ΔOI +2463张) | ΔOI/Volume 62.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2463张（+156.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 69,944 张（Put 0 / Call 69,944），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-09  C +14.6k / P +15.0k ｜ Activity HIGH ｜ 1D
12-11  C +82.0k / P +16.3k ｜ Activity HIGH ｜ 3D
12-14  C +2.0k / P +1.0k ｜ Activity HIGH ｜ 6D
12-16  C +1.0k / P +0.3k ｜ Activity HIGH ｜ 8D

📆 12-09 Forward Structure
存量OI: C 35.0k / P 33.9k，今日变化ΔOI: C +14.6k / P +15.0k，平值价格ATM: C $2.43 / P $2.56 ｜ ATM IV 81.6%，净 delta 敞口 151k shares
Top ΔOI: C 130 +2,182 ｜ C 139 +1,943
仓位参考: Max Pain 130 ｜ Call Wall 135（+3.2%，弱）（OI 4.1k） ｜ Put Wall 125（-4.4%，弱）（OI 4.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 81.6%｜历史 Rank 90%（近端代理）｜IV/RV 1.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 151,381 股

📆 12-11 Forward Structure
存量OI: C 185.0k / P 123.7k，今日变化ΔOI: C +82.0k / P +16.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 121.0%，净 delta 敞口 1.2M shares
Top ΔOI: C 145 +26,733 ｜ C 147 +22,237 ｜ C 137 +15,137
仓位参考: Max Pain 132 ｜ Call Wall 137（+4.8%，弱）（OI 16.5k） ｜ Put Wall 118（-9.8%，弱）（OI 11.8k）
量化解读： 存量 Call 重｜ATM IV 121.0%｜历史 Rank 90%（近端代理）｜IV/RV 2.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,218,029 股

📆 12-14 Forward Structure
存量OI: C 8.3k / P 5.1k，今日变化ΔOI: C +2.0k / P +1.0k，平值价格ATM: C $4.37 / P $4.45 ｜ ATM IV 64.1%，净 delta 敞口 42k shares
Top ΔOI: C 135 +492 ｜ C 130 +250 ｜ C 140 +220
仓位参考: Max Pain 132 ｜ Call Wall 137（+4.8%，弱）（OI 1.1k） ｜ Put Wall 140（+7.1%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 64.1%｜历史 Rank 90%（近端代理）｜IV/RV 1.49×（近似）｜净 delta 敞口 正 42,059 股

📆 12-16 Forward Structure
存量OI: C 4.5k / P 3.0k，今日变化ΔOI: C +1.0k / P +0.3k，平值价格ATM: C $6.00 / P $5.20 ｜ ATM IV 65.0%，净 delta 敞口 12k shares
Top ΔOI: P 130 +120
仓位参考: Max Pain 130 ｜ Call Wall 139（+6.3%，弱）（OI 0.2k） ｜ Put Wall 130（-0.6%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 65.0%｜历史 Rank 90%（近端代理）｜IV/RV 1.51×（近似）｜净 delta 敞口 正 11,805 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/SPCX_morning.json