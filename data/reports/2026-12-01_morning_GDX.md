# 期权晨报 2026-12-01（快照 12:03 ET）

📊 市场环境

SPY $739.09 ｜ QQQ $670.01
VIX 19.90 ↓9.4%（5D -24.5%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 35.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-01

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 55.4 ｜ 前值 55.5　✅ 今日已公布
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 7.739 ｜ 前值 7.525　✅ 今日已公布
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-02 77P ΔOI +2,075（距现价 -2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-02 77P ΔOI +2,075 占该期限总 OI 23.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 77.99 → 今开 78.89（+1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 79.15 ｜ 低 77.47

Options: P/C成交量 0.48 | OI比 0.97 | ATM IV 54.2% | Skew 10.5pp | Term 0.81 | ExpMove ±2.7%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价显著（Skew 10.5pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.48×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.97×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-02（1D）±2.7% ｜ 12-04（3D）±3.9% ｜ 12-07（6D）±6.5% ｜ 12-09（8D）±5.6%
   ⇒ IV–VIX Spread: +34.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 35,083,168 | GEX Change vs 上次快照 6,484,992 | Flip: Primary Flip: 75.71（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 519 / LOW 174 / INVALID 587
结构观察区: Primary Flip 75.71（全链重定价，覆盖 99%）
Put Wall 75（弱结构｜现价高于该位 4.8%）
最近结构参考: Flip 76（现价高于该位 3.8%）
量化视角： 正 Gamma（3508万，无历史分位）｜正 Gamma 增强（+648万）｜现价位于 Flip 上方 3.79%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall，弱结构） / 77（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 76（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 95.0C — Vol 6,614 | 最新价 $0.18 | OI 24035→29259 (ΔOI +5224张) | ΔOI/Volume 79.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5224张（+21.7% vs前日OI），连续性待观察（方向未知）
12-02 77.0P — Vol 2,163 | 最新价 $0.77 | OI 59→2134 (ΔOI +2075张) | ΔOI/Volume 95.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2075张（+3516.9% vs前日OI），连续性待观察（方向未知）
12-02 78.0C — Vol 2,034 | 最新价 $1.16 | OI 69→2070 (ΔOI +2001张) | ΔOI/Volume 98.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2001张（+2900.0% vs前日OI），连续性待观察（方向未知）
12-04 76.0P — Vol 2,477 | 最新价 $0.97 | OI 469→2457 (ΔOI +1988张) | ΔOI/Volume 80.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1988张（+423.9% vs前日OI），连续性待观察（方向未知）
12-24 78.0C — Vol 1,953 | 最新价 $3.84 | OI 13→1926 (ΔOI +1913张) | ΔOI/Volume 98.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1913张（+14715.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,201 张（Put 4,063 / Call 9,138），跨 4 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-02  C +2.4k / P +2.8k ｜ Activity HIGH ｜ 1D
12-04  C +0.8k / P +4.4k ｜ Activity HIGH ｜ 3D
12-07  C +0.5k / P +0.3k ｜ Activity MEDIUM △ ｜ 6D
12-09  C +0.1k / P +0.9k ｜ Activity HIGH ｜ 8D

📆 12-02 Forward Structure
存量OI: C 4.5k / P 4.4k，今日变化ΔOI: C +2.4k / P +2.8k，平值价格ATM: C $0.79 / P $1.35 ｜ ATM IV 54.2%，净 delta 敞口 66k shares
Top ΔOI: P 77 +2,075 ｜ C 78 +2,001 ｜ P 76 +330
仓位参考: Max Pain 77 ｜ Call Wall 78（-0.7%）（OI 2.1k） ｜ Put Wall 77（-2.0%）（OI 2.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 54.2%｜历史 Rank 86%（近端代理）｜IV/RV 0.93×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 65,747 股

📆 12-04 Forward Structure
存量OI: C 78.5k / P 30.5k，今日变化ΔOI: C +0.8k / P +4.4k，平值价格ATM: C $1.56 / P $1.49 ｜ ATM IV 52.8%，净 delta 敞口 -52k shares
Top ΔOI: P 76 +1,988 ｜ P 75 +979 ｜ P 71 +957
仓位参考: Max Pain 76 ｜ Call Wall 76（-3.3%，弱）（OI 20.1k） ｜ Put Wall 76（-3.3%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 52.8%｜历史 Rank 86%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 51,556 股

12-07（MEDIUM △）Top ΔOI: 78P +260 ｜ 81C +255
12-07（MEDIUM △）仓位参考: Max Pain 77 ｜ Call Wall 77（-2.0%）（OI 0.6k） ｜ Put Wall 78（-0.7%，弱）（OI 0.3k）

📆 12-09 Forward Structure
存量OI: C 0.5k / P 1.0k，今日变化ΔOI: C +0.1k / P +0.9k，平值价格ATM: C $1.79 / P $2.61 ｜ ATM IV 47.1%，净 delta 敞口 -33k shares
Top ΔOI: P 78 +539 ｜ P 79 +259 ｜ C 82 +90
仓位参考: Max Pain 79 ｜ Call Wall 80（+1.8%，弱）（OI 0.1k） ｜ Put Wall 78（-0.7%）（OI 0.5k）
量化解读： 存量 Put 重｜ATM IV 47.1%｜历史 Rank 86%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 负 33,140 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/GDX_morning.json