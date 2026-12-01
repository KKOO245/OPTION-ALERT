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
🟡 **近现价集中开仓**: 12-02 270P ΔOI +1,223（距现价 -2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-03 280C ΔOI +3,309 占该期限总 OI 10.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## IWM

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 273.60 → 今开 274.19（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 276.62 ｜ 低 272.35

Options: P/C成交量 0.93 | OI比 1.27 | ATM IV 19.7% | Skew 3.4pp | Term 0.94 | ExpMove ±0.8%（近端） | Rank 26%
量化视角： IV 中性（Rank 26%）｜期限结构正常（Term 0.94）｜保护溢价中性（Skew 3.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.93×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.27×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-02（1D）±0.8% ｜ 12-03（2D）±1.1% ｜ 12-04（3D）±1.4% ｜ 12-07（6D）±1.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -297,310,844 | GEX Change vs 上次快照 147,717,926 | Flip: Primary Flip: 280.93（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 1196 / LOW 221 / INVALID 1239
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 280.93（全链重定价，覆盖 98%）
Put Wall 260（弱结构｜现价高于该位 6.1%） | Call Wall 300（弱结构｜现价低于该位 8.0%）
最近结构参考: Flip 281（现价低于该位 1.8%）
量化视角： 负 Gamma（2.97亿，无历史分位）｜负 Gamma 缓解（+1.48亿）｜现价位于 Flip 下方 1.78%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 260（Put Wall，弱结构） / 271（MaxPain，仅结算参考）；上方 300（Call Wall，弱结构）。
• Gamma 区域：切换参考 281（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 260.0P — Vol 40,321 | 最新价 $1.68 | OI 150850→157903 (ΔOI +7053张) | ΔOI/Volume 17.5% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增7053张（+4.7% vs前日OI），值得跟踪（方向未知）
12-11 261.0P — Vol 6,136 | 最新价 $1.02 | OI 692→6347 (ΔOI +5655张) | ΔOI/Volume 92.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5655张（+817.2% vs前日OI），连续性待观察（方向未知）
12-18 261.0P — Vol 31,657 | 最新价 $1.83 | OI 19133→24699 (ΔOI +5566张) | ΔOI/Volume 17.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5566张（+29.1% vs前日OI），连续性待观察（方向未知）
12-18 278.0C — Vol 5,332 | 最新价 $2.92 | OI 6122→10437 (ΔOI +4315张) | ΔOI/Volume 80.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4315张（+70.5% vs前日OI），连续性待观察（方向未知）
12-01 266.0P — Vol 7,572 | 最新价 $0.06 | OI 1709→5881 (ΔOI +4172张) | ΔOI/Volume 55.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4172张（+244.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 26,761 张（Put 22,446 / Call 4,315），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 29.3k / P 37.2k，今日成交量: C 344.6k / P 320.3k，平值价格ATM: C $0.47 / P $0.52 ｜ ATM IV 19.7%，预期波动 ±0.4%，Max Pain 271
Top ΔOI: P 266 +4,172 ｜ C 275 +2,891 ｜ P 270 +2,300

📆 Forward Expiration Structure

12-02  C +3.9k / P +4.9k ｜ Activity HIGH ｜ 1D
12-03  C +6.7k / P +1.7k ｜ Activity HIGH ｜ 2D
12-04  C +7.1k / P -50 ｜ Activity HIGH ｜ 3D
12-07  C +2.6k / P +3.4k ｜ Activity HIGH ｜ 6D

📆 12-02 Forward Structure
存量OI: C 23.6k / P 22.8k，今日变化ΔOI: C +3.9k / P +4.9k，平值价格ATM: C $1.10 / P $1.15 ｜ ATM IV 17.9%，净 delta 敞口 64k shares
Top ΔOI: P 270 +1,223 ｜ C 279 +1,125 ｜ C 277 +1,124
仓位参考: Max Pain 271 ｜ Call Wall 279（+1.1%）（OI 5.7k） ｜ Put Wall 270（-2.1%，弱）（OI 3.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 17.9%｜历史 Rank 26%（近端代理）｜IV/RV 0.70×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 64,051 股

📆 12-03 Forward Structure
存量OI: C 13.1k / P 17.1k，今日变化ΔOI: C +6.7k / P +1.7k，平值价格ATM: C $1.49 / P $1.56 ｜ ATM IV 18.0%，净 delta 敞口 77k shares
Top ΔOI: C 280 +3,309 ｜ C 285 +935 ｜ C 275 +811
仓位参考: Max Pain 269 ｜ Call Wall 280（+1.5%）（OI 3.6k） ｜ Put Wall 250（-9.4%）（OI 4.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 18.0%｜历史 Rank 26%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 77,178 股

📆 12-04 Forward Structure
存量OI: C 103.1k / P 196.6k，今日变化ΔOI: C +7.1k / P -50，平值价格ATM: C $1.98 / P $1.92 ｜ ATM IV 19.2%，净 delta 敞口 249k shares
Top ΔOI: P 260 -3,053 ｜ C 275 +1,976 ｜ P 274 +1,045
仓位参考: Max Pain 272 ｜ Call Wall 300（+8.7%，弱）（OI 9.8k） ｜ Put Wall 254（-7.9%）（OI 32.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 19.2%｜历史 Rank 26%（近端代理）｜IV/RV 0.75×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 248,668 股

📆 12-07 Forward Structure
存量OI: C 9.4k / P 8.3k，今日变化ΔOI: C +2.6k / P +3.4k，平值价格ATM: C $2.35 / P $2.32 ｜ ATM IV 16.3%，净 delta 敞口 6k shares
Top ΔOI: P 270 +730 ｜ C 278 +716 ｜ C 280 +602
仓位参考: Max Pain 271 ｜ Call Wall 278（+0.8%，弱）（OI 1.5k） ｜ Put Wall 270（-2.1%，弱）（OI 0.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 16.3%｜历史 Rank 26%（近端代理）｜IV/RV 0.64×（近似）｜净 delta 敞口 正 6,057 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/IWM_morning.json