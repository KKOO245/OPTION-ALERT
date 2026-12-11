# 期权晨报 2026-12-11（快照 10:20 ET）

📊 市场环境

SPY $704.45 ｜ QQQ $637.42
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
🟡 **近现价集中开仓**: 12-14 720C ΔOI +5,916（距现价 +2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 703.50 → 今开 702.84（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 706.19 ｜ 低 701.80

Options: P/C成交量 1.33 | OI比 0.69 | ATM IV 38.0% | Skew 5.1pp | Term 0.56 | ExpMove ±1.6%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.56，近月 IV 高于远月）｜保护溢价中性（Skew 5.1pp）｜⚠️ 重点观察：存量 Call 重（OI比 0.69）+ 当日成交偏 Put（P/C量 1.33）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.33×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.69×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 34% ｜ P/C OI(近端) 0%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 34%）｜近端持仓极端 Call 重（P/C OI 分位 0%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-14（3D）±1.6% ｜ 12-15（4D）±2.0% ｜ 12-16（5D）±2.3% ｜ 12-17（6D）±2.6%
   ⇒ IV–VIX Spread: +12.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -979,072,232 | GEX Change vs 上次快照 362,607,671 | Flip: Primary Flip: 717.81（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 2917 / LOW 518 / INVALID 2187
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 717.81（全链重定价，覆盖 92%）
Put Wall 700（弱结构｜现价高于该位 0.6%）
最近结构参考: Put Wall 700（现价高于该位 0.6%）
量化视角： 负 Gamma（9.79亿，历史分位 34%，中性区）｜负 Gamma 缓解（+3.63亿）｜现价位于 Flip 下方 1.92%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 700（Put Wall，弱结构）；上方 712（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 718（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 585.0P — Vol 63,835 | 最新价 $2.01 | OI 6838→68667 (ΔOI +61829张) | ΔOI/Volume 96.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增61829张（+904.2% vs前日OI），连续性待观察（方向未知）
12-11 720.0C — Vol 74,015 | 最新价 $0.29 | OI 4192→26456 (ΔOI +22264张) | ΔOI/Volume 30.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22264张（+531.1% vs前日OI），连续性待观察（方向未知）
12-18 670.0P — Vol 44,174 | 最新价 $2.93 | OI 35043→51477 (ΔOI +16434张) | ΔOI/Volume 37.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16434张（+46.9% vs前日OI），连续性待观察（方向未知）
12-18 665.0P — Vol 42,503 | 最新价 $2.36 | OI 32208→48591 (ΔOI +16383张) | ΔOI/Volume 38.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16383张（+50.9% vs前日OI），连续性待观察（方向未知）
12-18 730.0C — Vol 40,929 | 最新价 $1.02 | OI 20794→34664 (ΔOI +13870张) | ΔOI/Volume 33.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13870张（+66.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 130,780 张（Put 94,646 / Call 36,134），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $21M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 588.4k / P 403.6k，今日成交量: C 571.0k / P 762.3k，平值价格ATM: C $2.46 / P $3.35 ｜ ATM IV 38.0%，预期波动 ±0.8%，Max Pain 712
Top ΔOI: C 720 +22,264 ｜ P 725 -15,375 ｜ C 710 +11,572

📆 Forward Expiration Structure

12-14  C +71.7k / P +35.9k ｜ Activity HIGH ｜ 3D
12-15  C +35.9k / P +17.1k ｜ Activity HIGH ｜ 4D
12-16  C +8.7k / P +33.2k ｜ Activity HIGH ｜ 5D
12-17  C +20.8k / P +9.8k ｜ Activity HIGH ｜ 6D

📆 12-14 Forward Structure
存量OI: C 168.6k / P 113.0k，今日变化ΔOI: C +71.7k / P +35.9k，平值价格ATM: C $5.22 / P $5.95 ｜ ATM IV 21.1%，净 delta 敞口 619k shares
Top ΔOI: C 720 +5,916 ｜ C 723 +4,950 ｜ P 675 +4,810
仓位参考: Max Pain 711 ｜ Call Wall 723（+2.7%，弱）（OI 7.3k） ｜ Put Wall 700（-0.6%，弱）（OI 7.8k）
量化解读： 存量 Call 重｜ATM IV 21.1%｜历史 Rank 98%（近端代理）｜IV/RV 0.78×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 619,439 股

📆 12-15 Forward Structure
存量OI: C 102.4k / P 81.6k，今日变化ΔOI: C +35.9k / P +17.1k，平值价格ATM: C $6.71 / P $7.34 ｜ ATM IV 23.0%，净 delta 敞口 63k shares
Top ΔOI: P 690 +7,391 ｜ C 734 +3,947 ｜ C 729 +3,937
仓位参考: Max Pain 720 ｜ Call Wall 725（+3.0%，弱）（OI 3.0k） ｜ Put Wall 690（-2.0%，弱）（OI 10.2k）
量化解读： 存量 Call 重｜ATM IV 23.0%｜历史 Rank 98%（近端代理）｜IV/RV 0.86×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 63,050 股

📆 12-16 Forward Structure
存量OI: C 89.2k / P 88.1k，今日变化ΔOI: C +8.7k / P +33.2k，平值价格ATM: C $7.79 / P $8.33 ｜ ATM IV 23.9%，净 delta 敞口 -164k shares
Top ΔOI: P 680 +11,942 ｜ C 735 -7,189 ｜ C 750 -7,189
仓位参考: Max Pain 717 ｜ Call Wall 725（+3.0%，弱）（OI 2.2k） ｜ Put Wall 685（-2.7%，弱）（OI 6.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 23.9%｜历史 Rank 98%（近端代理）｜IV/RV 0.89×（近似）｜净 delta 敞口 负 163,588 股

📆 12-17 Forward Structure
存量OI: C 54.4k / P 22.1k，今日变化ΔOI: C +20.8k / P +9.8k，平值价格ATM: C $9.08 / P $9.16 ｜ ATM IV 24.4%，净 delta 敞口 -8k shares
Top ΔOI: C 728 +3,719 ｜ C 733 +3,431 ｜ P 650 +1,199
仓位参考: Max Pain 718 ｜ Call Wall 725（+3.0%，弱）（OI 1.4k） ｜ Put Wall 718（+2.0%）（OI 5.5k）
量化解读： 存量 Call 重｜ATM IV 24.4%｜历史 Rank 98%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 负 7,982 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SPY_morning.json