# 期权晨报 2026-12-11（快照 10:20 ET）

📊 市场环境

SPY $704.45 ｜ QQQ $637.81
VIX 25.71 ↓2.0%（5D +18.6%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.0（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-14 360C ΔOI +1,155（距现价 +3.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 347.87 → 今开 345.82（-0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 352.95 ｜ 低 344.22

Options: P/C成交量 0.65 | OI比 1.36 | ATM IV 69.9% | Skew 3.7pp | Term 0.79 | ExpMove ±3.1%（近端） | Rank 82%
量化视角： IV 历史高位（Rank 82%，期权偏贵）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价中性（Skew 3.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.36×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-14（3D）±3.1% ｜ 12-16（5D）±5.2% ｜ 12-18（7D）±6.2% ｜ 12-21（10D）±6.7%
   ⇒ IV–VIX Spread: +44.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -19,355,963 | GEX Change vs 上次快照 21,164,419 | Flip: Primary Flip: 350.09（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1222 / LOW 411 / INVALID 1419
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 350.09（全链重定价，覆盖 97%）
最近结构参考: Flip 350（现价低于该位 0.9%）
量化视角： 负 Gamma（1936万，无历史分位）｜负 Gamma 缓解（+2116万）｜现价位于 Flip 下方 0.93%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 358（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 350（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 352.5P — Vol 22,479 | 最新价 $7.11 | OI 1058→5482 (ΔOI +4424张) | ΔOI/Volume 19.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4424张（+418.1% vs前日OI），连续性待观察（方向未知）
12-11 360.0C — Vol 60,265 | 最新价 $0.85 | OI 8493→12246 (ΔOI +3753张) | ΔOI/Volume 6.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3753张（+44.2% vs前日OI），连续性待观察（方向未知）
12-11 375.0C — Vol 22,288 | 最新价 $0.13 | OI 7015→10303 (ΔOI +3288张) | ΔOI/Volume 14.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3288张（+46.9% vs前日OI），连续性待观察（方向未知）
12-18 360.0C — Vol 8,551 | 最新价 $6.25 | OI 10387→13429 (ΔOI +3042张) | ΔOI/Volume 35.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3042张（+29.3% vs前日OI），连续性待观察（方向未知）
12-11 365.0C — Vol 35,076 | 最新价 $0.41 | OI 4059→6887 (ΔOI +2828张) | ΔOI/Volume 8.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2828张（+69.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 17,335 张（Put 4,424 / Call 12,911），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 203.6k / P 277.3k，今日成交量: C 143.2k / P 92.7k，平值价格ATM: C $2.23 / P $3.04 ｜ ATM IV 69.9%，预期波动 ±1.5%，Max Pain 358
Top ΔOI: P 352 +4,424 ｜ C 360 +3,753 ｜ C 375 +3,288

📆 Forward Expiration Structure

12-14  C +8.3k / P +4.0k ｜ Activity HIGH ｜ 3D
12-16  C +2.7k / P +1.0k ｜ Activity HIGH ｜ 5D
12-18  C +18.5k / P -6.8k ｜ Activity HIGH ｜ 7D
12-21  C +1.2k / P +0.6k ｜ Activity HIGH ｜ 10D

📆 12-14 Forward Structure
存量OI: C 40.0k / P 15.5k，今日变化ΔOI: C +8.3k / P +4.0k，平值价格ATM: C $5.13 / P $5.81 ｜ ATM IV 41.6%，净 delta 敞口 117k shares
Top ΔOI: C 360 +1,155 ｜ P 320 +720
仓位参考: Max Pain 355 ｜ Call Wall 370（+6.7%，弱）（OI 2.1k） ｜ Put Wall 345（-0.5%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 41.6%｜历史 Rank 82%（近端代理）｜IV/RV 0.59×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 116,712 股

📆 12-16 Forward Structure
存量OI: C 14.3k / P 7.8k，今日变化ΔOI: C +2.7k / P +1.0k，平值价格ATM: C $8.55 / P $9.49 ｜ ATM IV 50.8%，净 delta 敞口 36k shares
Top ΔOI: C 380 +487 ｜ P 357 +385
仓位参考: Max Pain 365 ｜ Call Wall 380（+9.6%，弱）（OI 0.9k） ｜ Put Wall 350（+0.9%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 50.8%｜历史 Rank 82%（近端代理）｜IV/RV 0.72×（近似）｜净 delta 敞口 正 36,465 股

📆 12-18 Forward Structure
存量OI: C 527.0k / P 408.0k，今日变化ΔOI: C +18.5k / P -6.8k，平值价格ATM: C $10.52 / P $10.80 ｜ ATM IV 54.2%，净 delta 敞口 1.4M shares
Top ΔOI: P 430 -5,465 ｜ C 360 +3,042 ｜ P 420 -2,705
仓位参考: Max Pain 350 ｜ Call Wall 360（+3.8%，弱）（OI 13.4k） ｜ Put Wall 350（+0.9%，弱）（OI 14.8k）
量化解读： 存量 Call 重｜ATM IV 54.2%｜历史 Rank 82%（近端代理）｜IV/RV 0.76×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,440,557 股

📆 12-21 Forward Structure
存量OI: C 4.0k / P 3.2k，今日变化ΔOI: C +1.2k / P +0.6k，平值价格ATM: C $10.55 / P $12.50 ｜ ATM IV 51.9%，净 delta 敞口 15k shares
仓位参考: Max Pain 360 ｜ Call Wall 370（+6.7%，弱）（OI 0.3k） ｜ Put Wall 360（+3.8%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 51.9%｜历史 Rank 82%（近端代理）｜IV/RV 0.73×（近似）｜净 delta 敞口 正 14,916 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/TSLA_morning.json