# 期权晚报 2026-12-15（快照 16:40 ET）

📊 市场环境

SPY $688.57 ｜ QQQ $626.53
VIX 25.40 ↑3.2%（5D +16.4%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 22.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-15 21:40） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-15 08:30　【高】PPI 生产者物价 MoM　预测 -0.2 ｜ 实际 -0.1 ｜ 前值 0.1　✅ 今日已公布
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 待公布 ｜ 前值 0.2
- 周四 12-17 08:30　【高】新屋开工　预测 1.253 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.315 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 261.09 → 收盘 256.57（-1.7%） ｜ 今日高 261.59 ｜ 低 256.40 ｜ 昨收 260.92 → 收盘 256.57（-1.7%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-18，窗口结束前不做对错判定）

Options: P/C成交量 1.73 | OI比 1.96 | ATM IV 29.4% | Skew 1.8pp | Term 0.78 | ExpMove ±1.2%（近端） | Rank 55%
量化视角： IV 中性（Rank 55%）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价薄（Skew 1.8pp）｜当日成交偏 Put（P/C量 1.73）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.73×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.96×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-16（1D）±1.2% ｜ 12-17（2D）±1.7% ｜ 12-18（3D）±2.1% ｜ 12-21（6D）±2.5%
   ⇒ IV–VIX Spread: +4.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,639,536,022 | GEX Change vs 上次快照 -79,354,096 | Flip: Primary Flip: 273.80（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 1268 / LOW 273 / INVALID 2047
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 273.80（全链重定价，覆盖 91%）
Put Wall 260（弱结构｜现价低于该位 1.3%）
最近结构参考: Put Wall 260（现价低于该位 1.3%）
量化视角： 负 Gamma（16.40亿，无历史分位）｜负 Gamma 加深（7935万）｜现价位于 Flip 下方 6.29%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 260（Put Wall，弱结构） / 265（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 274（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 255.0P — Vol 75,776 | 最新价 $1.15 | OI 78021→96301 (ΔOI +18280张) | ΔOI/Volume 24.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18280张（+23.4% vs前日OI），连续性待观察（方向未知）
12-31 275.0C — Vol 260 | 最新价 $0.44 | OI 1030→10876 (ΔOI +9846张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9846张（+955.9% vs前日OI），连续性待观察（方向未知）
12-18 270.0C — Vol 4,927 | 最新价 $0.24 | OI 30706→39005 (ΔOI +8299张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8299张（+27.0% vs前日OI），连续性待观察（方向未知）
12-18 263.0P — Vol 2,138 | 最新价 $4.07 | OI 45850→54074 (ΔOI +8224张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增8224张（+17.9% vs前日OI），值得跟踪（方向未知）
01-15 252.0P — Vol 16,359 | 最新价 $3.71 | OI 0→6833 (ΔOI +6833张) | ΔOI/Volume 41.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6833张（前日OI缺失），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 51,482 张（Put 33,337 / Call 18,145），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $8M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-16  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-17  C N/A / P N/A ｜ Activity N/A ｜ 2D
12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-21  C N/A / P N/A ｜ Activity N/A ｜ 6D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-16 Forward Structure
存量OI: C 31.1k / P 25.8k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.50 / P $1.60 ｜ ATM IV 28.5%
仓位参考: Max Pain 265 ｜ Call Wall 270（+5.2%，弱）（OI 3.7k） ｜ Put Wall 260（+1.3%，弱）（OI 3.8k）
量化解读： 存量 Call 重｜ATM IV 28.5%｜历史 Rank 55%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）

12-17（Activity LOW）仓位参考: Max Pain 266 ｜ Call Wall 268（+4.5%，弱）（OI 1.2k） ｜ Put Wall 260（+1.3%）（OI 2.1k）

12-18（Activity LOW）仓位参考: Max Pain 276 ｜ Call Wall 275（+7.2%，弱）（OI 54.9k） ｜ Put Wall 260（+1.3%，弱）（OI 123.0k）

12-21（Activity LOW）仓位参考: Max Pain 262 ｜ Call Wall 257（+0.2%，弱）（OI 0.7k） ｜ Put Wall 250（-2.6%）（OI 8.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=124 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=124）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/IWM_evening.json