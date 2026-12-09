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
🟡 **近现价集中开仓**: 12-10 269P ΔOI +18,197（距现价 -0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-10 269P ΔOI +18,197 占该期限总 OI 18.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 279.9）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 270.49 → 今开 270.53（+0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 273.32 ｜ 低 270.26

Options: P/C成交量 1.34 | OI比 1.30 | ATM IV 30.8% | Skew 3.5pp | Term 0.67 | ExpMove ±1.8%（近端） | Rank 66%
量化视角： IV 中性（Rank 66%）｜期限结构倒挂（Term 0.67，近月 IV 高于远月）｜保护溢价中性（Skew 3.5pp）｜当日成交偏 Put（P/C量 1.34）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.34×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.30×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-10（1D）±1.8% ｜ 12-11（2D）±0.0% ｜ 12-14（5D）±2.4% ｜ 12-15（6D）±2.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,012,460,631 | GEX Change vs 上次快照 10,874,395 | Flip: Candidates 279.92 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 48%（带内） ｜ IV 有效性: VALID 0 / LOW 1544 / INVALID 1344
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: ≈280（全链重定价，覆盖 48%，CONDITIONAL）
Put Wall 260（弱结构｜现价高于该位 3.9%）
最近结构参考: Flip 280（现价低于该位 3.5%）
量化视角： 负 Gamma（10.12亿，无历史分位）｜负 Gamma 缓解（+1087万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 260（Put Wall，弱结构）；上方 272（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 280（全链重定价，覆盖 48%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 261.0P — Vol 20,489 | 最新价 $1.65 | OI 21619→43873 (ΔOI +22254张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22254张（+102.9% vs前日OI），连续性待观察（方向未知）
12-10 269.0P — Vol 3,516 | 最新价 $1.80 | OI 370→18567 (ΔOI +18197张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18197张（+4918.1% vs前日OI），连续性待观察（方向未知）
12-11 259.0P — Vol 6,304 | 最新价 $0.28 | OI 1631→15924 (ΔOI +14293张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14293张（+876.3% vs前日OI），连续性待观察（方向未知）
12-18 262.0P — Vol 625 | 最新价 $1.88 | OI 39356→51317 (ΔOI +11961张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11961张（+30.4% vs前日OI），连续性待观察（方向未知）
12-11 273.0C — Vol 9,434 | 最新价 $1.63 | OI 720→11417 (ΔOI +10697张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10697张（+1485.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 77,402 张（Put 66,705 / Call 10,697），跨 3 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $9M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 29.8k / P 38.7k，今日成交量: C 47.0k / P 63.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 30.8%，预期波动 ±0.0%，Max Pain 272
Top ΔOI: P 265 +3,831 ｜ P 262 +3,553 ｜ C 271 +2,344

📆 Forward Expiration Structure

12-10  C +18.0k / P +2.3k ｜ Activity HIGH ｜ 1D
12-11  C +32.6k / P +40.7k ｜ Activity HIGH ｜ 2D
12-14  C +5.4k / P +5.7k ｜ Activity HIGH ｜ 5D
12-15  C +1.7k / P +3.0k ｜ Activity HIGH ｜ 6D

📆 12-10 Forward Structure
存量OI: C 40.1k / P 56.9k，今日变化ΔOI: C +18.0k / P +2.3k，平值价格ATM: C $2.73 / P $2.19 ｜ ATM IV 30.5%，净 delta 敞口 -115k shares
Top ΔOI: P 269 +18,197 ｜ P 268 -13,479 ｜ P 263 -9,232
仓位参考: Max Pain 272 ｜ Call Wall 287（+6.2%）（OI 10.4k） ｜ Put Wall 269（-0.5%，弱）（OI 18.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 30.5%｜历史 Rank 66%（近端代理）｜IV/RV 1.41×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 115,183 股

📆 12-11 Forward Structure
存量OI: C 107.8k / P 187.4k，今日变化ΔOI: C +32.6k / P +40.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 22.8%，净 delta 敞口 488k shares
Top ΔOI: P 259 +14,293 ｜ C 273 +10,697 ｜ C 277 +6,262
仓位参考: Max Pain 273 ｜ Call Wall 273（+1.0%，弱）（OI 11.4k） ｜ Put Wall 259（-4.2%，弱）（OI 15.9k）
量化解读： 存量 Put 重｜ATM IV 22.8%｜历史 Rank 66%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 正 487,872 股

📆 12-14 Forward Structure
存量OI: C 11.5k / P 12.5k，今日变化ΔOI: C +5.4k / P +5.7k，平值价格ATM: C $3.53 / P $2.95 ｜ ATM IV 23.3%，净 delta 敞口 12k shares
Top ΔOI: C 275 +1,621 ｜ C 280 +1,364 ｜ P 269 +990
仓位参考: Max Pain 275 ｜ Call Wall 280（+3.6%，弱）（OI 1.9k） ｜ Put Wall 260（-3.8%，弱）（OI 1.4k）
量化解读： 存量两侧均衡｜ATM IV 23.3%｜历史 Rank 66%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 11,654 股

📆 12-15 Forward Structure
存量OI: C 4.4k / P 15.3k，今日变化ΔOI: C +1.7k / P +3.0k，平值价格ATM: C $3.63 / P $3.63 ｜ ATM IV 22.9%，净 delta 敞口 -77k shares
Top ΔOI: P 266 +370 ｜ P 279 +368 ｜ P 260 +297
仓位参考: Max Pain 279 ｜ Call Wall 285（+5.5%）（OI 0.7k） ｜ Put Wall 250（-7.5%）（OI 5.9k）
量化解读： 存量 Put 重｜ATM IV 22.9%｜历史 Rank 66%（近端代理）｜IV/RV 1.06×（近似）｜净 delta 敞口 负 76,560 股

📅 事件差分（观察，非因果）: 12-10（1D）ATM IV 30.5% vs 12-11 22.8%（差 +7.8pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/IWM_morning.json