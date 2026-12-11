# 期权晨报 2026-12-11（快照 10:20 ET）

📊 市场环境

SPY $704.45 ｜ QQQ $637.48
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
🟡 **近现价集中开仓**: 12-18 81C ΔOI +7,760（距现价 +4.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 85C ΔOI +1,201 占该期限总 OI 24.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 78.49 → 今开 80.25（+2.2%） | 较昨收变动（含盘初走势） ｜ 今日高 80.32 ｜ 低 77.69

Options: P/C成交量 3.08 | OI比 0.52 | ATM IV 80.8% | Skew 4.3pp | Term 0.57 | ExpMove ±3.3%（近端） | Rank 99%
量化视角： IV 历史高位（Rank 99%，期权偏贵）｜期限结构倒挂（Term 0.57，近月 IV 高于远月）｜保护溢价中性（Skew 4.3pp）｜⚠️ 重点观察：存量 Call 重（OI比 0.52）+ 当日成交偏 Put（P/C量 3.08）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 3.08×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-14（3D）±3.3% ｜ 12-16（5D）±4.6% ｜ 12-18（7D）±5.6% ｜ 12-21（10D）±2.7%
   ⇒ IV–VIX Spread: +55.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -35,538,719 | GEX Change vs 上次快照 18,331,081 | Flip: Primary Flip: 79.77（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 643 / LOW 242 / INVALID 481
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 79.77（全链重定价，覆盖 92%）
Put Wall 75（现价高于该位 4.2%）
最近结构参考: Flip 80（现价低于该位 2.0%）
量化视角： 负 Gamma（3554万，无历史分位）｜负 Gamma 缓解（+1833万）｜现价位于 Flip 下方 2.00%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall）；上方 80（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 80（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 90.0C — Vol 10,345 | 最新价 $0.34 | OI 1137→10277 (ΔOI +9140张) | ΔOI/Volume 88.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9140张（+803.9% vs前日OI），连续性待观察（方向未知）
12-18 81.5C — Vol 7,770 | 最新价 $1.50 | OI 107→7867 (ΔOI +7760张) | ΔOI/Volume 99.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7760张（+7252.3% vs前日OI），连续性待观察（方向未知）
12-18 84.5C — Vol 7,745 | 最新价 $0.68 | OI 19→7752 (ΔOI +7733张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7733张（+40700.0% vs前日OI），连续性待观察（方向未知）
12-31 90.0C — Vol 3,698 | 最新价 $0.60 | OI 425→3828 (ΔOI +3403张) | ΔOI/Volume 92.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3403张（+800.7% vs前日OI），连续性待观察（方向未知）
12-11 75.0P — Vol 6,660 | 最新价 $0.12 | OI 3646→6092 (ΔOI +2446张) | ΔOI/Volume 36.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2446张（+67.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 30,482 张（Put 2,446 / Call 28,036），跨 4 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 83.5k / P 43.3k，今日成交量: C 1.6k / P 4.9k，平值价格ATM: C $0.76 / P $0.60 ｜ ATM IV 80.8%，预期波动 ±1.7%，Max Pain 80
Top ΔOI: C 87 -5,187 ｜ C 84 -3,795 ｜ P 75 +2,446

📆 Forward Expiration Structure

12-14  C +1.4k / P +0.5k ｜ Activity HIGH ｜ 3D
12-16  C +0.2k / P +0.2k ｜ Activity MEDIUM △ ｜ 5D
12-18  C +17.0k / P +2.5k ｜ Activity HIGH ｜ 7D
12-21  C +0.1k / P +0.5k ｜ Activity MEDIUM △ ｜ 10D

📆 12-14 Forward Structure
存量OI: C 3.0k / P 1.8k，今日变化ΔOI: C +1.4k / P +0.5k，平值价格ATM: C $1.29 / P $1.28 ｜ ATM IV 40.4%，净 delta 敞口 -21k shares
Top ΔOI: C 85 +1,201 ｜ P 81 +238 ｜ C 84 +158
仓位参考: Max Pain 81 ｜ Call Wall 83（+6.2%，弱）（OI 0.6k） ｜ Put Wall 78（-0.2%）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 40.4%｜历史 Rank 99%（近端代理）｜IV/RV 0.69×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 21,331 股

12-16（MEDIUM △）Top ΔOI: 82C +72 ｜ 73P +66
12-16（MEDIUM △）仓位参考: Max Pain 79 ｜ Put Wall 80（+2.3%，弱）（OI 73）

📆 12-18 Forward Structure
存量OI: C 407.5k / P 383.9k，今日变化ΔOI: C +17.0k / P +2.5k，平值价格ATM: C $2.31 / P $2.05 ｜ ATM IV 50.2%，净 delta 敞口 217k shares
Top ΔOI: C 81 +7,760 ｜ C 84 +7,733 ｜ P 75 +2,016
仓位参考: Max Pain 81 ｜ Call Wall 80（+2.3%，弱）（OI 14.5k） ｜ Put Wall 75（-4.1%，弱）（OI 61.4k）
量化解读： 存量两侧均衡｜ATM IV 50.2%｜历史 Rank 99%（近端代理）｜IV/RV 0.86×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 217,466 股

12-21（MEDIUM △）Top ΔOI: 74P +449 ｜ 80C +10
12-21（MEDIUM △）仓位参考: Max Pain 80 ｜ Call Wall 82（+4.9%，弱）（OI 39） ｜ Put Wall 74（-5.3%）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/GDX_morning.json