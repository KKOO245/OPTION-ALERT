# 期权晨报 2026-11-30（快照 10:20 ET）

📊 市场环境

SPY $733.02 ｜ QQQ $658.15
VIX 23.20 ↓2.6%（5D -12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 29.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-11-30

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 待公布 ｜ 前值 55.5
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 待公布 ｜ 前值 7.523
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-01 267P ΔOI +712（距现价 -2.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-02 279C ΔOI +4,508 占该期限总 OI 12.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## IWM

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 273.79 → 今开 274.73（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 275.33 ｜ 低 272.83

Options: P/C成交量 1.45 | OI比 2.53 | ATM IV 28.2% | Skew 6.4pp | Term 0.76 | ExpMove ±1.1%（近端） | Rank 51%
量化视角： IV 中性（Rank 51%）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价显著（Skew 6.4pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 1.45）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.45×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 2.53×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-01（1D）±1.1% ｜ 12-02（2D）±1.4% ｜ 12-03（3D）±1.7% ｜ 12-04（4D）±2.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -419,085,278 | GEX Change vs 上次快照 -31,410,039 | Flip: Primary Flip: 282.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 1346 / LOW 201 / INVALID 1219
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 282.67（全链重定价，覆盖 96%）
Put Wall 260（弱结构｜现价高于该位 5.3%） | Call Wall 300（弱结构｜现价低于该位 8.8%）
最近结构参考: Flip 283（现价低于该位 3.2%）
量化视角： 负 Gamma（4.19亿，无历史分位）｜负 Gamma 加深（3141万）｜现价位于 Flip 下方 3.19%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 260（Put Wall，弱结构） / 270（MaxPain，仅结算参考）；上方 300（Call Wall，弱结构）。
• Gamma 区域：切换参考 283（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 260.0P — Vol 48,599 | 最新价 $2.48 | OI 125529→150850 (ΔOI +25321张) | ΔOI/Volume 52.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25321张（+20.2% vs前日OI），连续性待观察（方向未知）
12-18 258.0P — Vol 56,370 | 最新价 $2.11 | OI 45785→63266 (ΔOI +17481张) | ΔOI/Volume 31.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17481张（+38.2% vs前日OI），连续性待观察（方向未知）
12-04 275.0C — Vol 7,004 | 最新价 $2.39 | OI 1339→6844 (ΔOI +5505张) | ΔOI/Volume 78.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5505张（+411.1% vs前日OI），连续性待观察（方向未知）
12-18 210.0P — Vol 6,611 | 最新价 $0.20 | OI 63698→69028 (ΔOI +5330张) | ΔOI/Volume 80.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5330张（+8.4% vs前日OI），连续性待观察（方向未知）
12-02 279.0C — Vol 4,772 | 最新价 $0.43 | OI 116→4624 (ΔOI +4508张) | ΔOI/Volume 94.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4508张（+3886.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 58,145 张（Put 48,132 / Call 10,013），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $10M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 37.5k / P 94.8k，今日成交量: C 52.2k / P 75.5k，平值价格ATM: C $0.60 / P $1.10 ｜ ATM IV 28.2%，预期波动 ±0.6%，Max Pain 270
Top ΔOI: P 252 -2,001 ｜ P 272 +1,953 ｜ C 273 +1,745

📆 Forward Expiration Structure

12-01  C +1.8k / P +2.1k ｜ Activity HIGH ｜ 1D
12-02  C +13.0k / P +5.8k ｜ Activity HIGH ｜ 2D
12-03  C +1.5k / P +1.0k ｜ Activity HIGH ｜ 3D
12-04  C +12.7k / P +9.5k ｜ Activity MEDIUM △ ｜ 4D

📆 12-01 Forward Structure
存量OI: C 17.8k / P 18.0k，今日变化ΔOI: C +1.8k / P +2.1k，平值价格ATM: C $1.28 / P $1.70 ｜ ATM IV 22.5%，净 delta 敞口 36k shares
Top ΔOI: P 267 +712 ｜ C 273 +551 ｜ C 266 +378
仓位参考: Max Pain 266 ｜ Call Wall 277（+1.2%，弱）（OI 3.2k） ｜ Put Wall 260（-5.0%）（OI 6.3k）
量化解读： 存量两侧均衡｜ATM IV 22.5%｜历史 Rank 51%（近端代理）｜IV/RV 0.88×（近似）｜净 delta 敞口 正 36,256 股

📆 12-02 Forward Structure
存量OI: C 19.7k / P 18.0k，今日变化ΔOI: C +13.0k / P +5.8k，平值价格ATM: C $1.76 / P $2.10 ｜ ATM IV 22.1%，净 delta 敞口 -15k shares
Top ΔOI: C 279 +4,508 ｜ C 280 +3,294 ｜ P 266 +2,715
仓位参考: Max Pain 270 ｜ Call Wall 279（+2.0%，弱）（OI 4.6k） ｜ Put Wall 266（-2.8%，弱）（OI 2.9k）
量化解读： 存量两侧均衡｜ATM IV 22.1%｜历史 Rank 51%（近端代理）｜IV/RV 0.86×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 15,289 股

📆 12-03 Forward Structure
存量OI: C 6.4k / P 15.4k，今日变化ΔOI: C +1.5k / P +1.0k，平值价格ATM: C $2.28 / P $2.38 ｜ ATM IV 22.2%，净 delta 敞口 18k shares
Top ΔOI: C 286 +351 ｜ C 285 +159 ｜ P 252 +153
仓位参考: Max Pain 268 ｜ Call Wall 269（-1.7%，弱）（OI 1.0k） ｜ Put Wall 250（-8.6%）（OI 4.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 22.2%｜历史 Rank 51%（近端代理）｜IV/RV 0.86×（近似）｜净 delta 敞口 正 18,102 股

12-04（MEDIUM △）Top ΔOI: 275C +5,505 ｜ 272P +3,854
12-04（MEDIUM △）仓位参考: Max Pain 272 ｜ Call Wall 300（+9.6%，弱）（OI 9.8k） ｜ Put Wall 254（-7.2%）（OI 32.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/IWM_morning.json