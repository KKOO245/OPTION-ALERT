# 期权晨报 2026-12-04（快照 10:20 ET）

📊 市场环境

SPY $727.91 ｜ QQQ $654.41
VIX 21.16 ↑14.6%（5D -11.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 39.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-04

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 -6 ｜ 前值 144　✅ 今日已公布
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 4 ｜ 前值 4.1　✅ 今日已公布
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 55.7 ｜ 前值 51　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🔴 **Vol Regime 升档**: NORMAL → ELEVATED（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-07 649P ΔOI +4,516（距现价 -1.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## QQQ

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 672.16 → 今开 660.78（-1.7%） | 较昨收变动（含盘初走势） ｜ 今日高 663.90 ｜ 低 653.66

Options: P/C成交量 1.18 | OI比 2.03 | ATM IV 45.9% | Skew 5.3pp | Term 0.57 | ExpMove ±1.8%（近端） | Rank 97%
量化视角： IV 历史高位（Rank 97%，期权偏贵）｜期限结构倒挂（Term 0.57，近月 IV 高于远月）｜保护溢价中性（Skew 5.3pp）｜当日成交偏 Put（P/C量 1.18）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.18×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.03×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 25% ｜ P/C OI(近端) 78%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 25%）｜近端持仓结构中性（P/C OI 分位 78%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-07（3D）±1.8% ｜ 12-08（4D）±2.2% ｜ 12-09（5D）±2.7% ｜ 12-10（6D）±3.1%
   ⇒ IV–VIX Spread: +24.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -387,230,840 | GEX Change vs 上次快照 -616,004,596 | Flip: Primary Flip: 667.66（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 3370 / LOW 475 / INVALID 3241
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 667.66（全链重定价，覆盖 96%）
Put Wall 650（弱结构｜现价高于该位 1.1%）
最近结构参考: Put Wall 650（现价高于该位 1.1%）
量化视角： 负 Gamma（3.87亿，历史分位 25%，中性区）｜由正转负（6.16亿）｜现价位于 Flip 下方 1.54%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 650（Put Wall，弱结构）；上方 661（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 668（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 625.0P — Vol 32,383 | 最新价 $5.13 | OI 9823→38383 (ΔOI +28560张) | ΔOI/Volume 88.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增28560张（+290.8% vs前日OI），连续性待观察（方向未知）
12-18 635.0P — Vol 19,132 | 最新价 $3.75 | OI 46877→63067 (ΔOI +16190张) | ΔOI/Volume 84.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16190张（+34.5% vs前日OI），连续性待观察（方向未知）
12-31 691.0C — Vol 12,856 | 最新价 $8.67 | OI 589→10940 (ΔOI +10351张) | ΔOI/Volume 80.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10351张（+1757.4% vs前日OI），连续性待观察（方向未知）
12-08 660.0P — Vol 9,020 | 最新价 $2.82 | OI 574→8210 (ΔOI +7636张) | ΔOI/Volume 84.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7636张（+1330.3% vs前日OI），连续性待观察（方向未知）
12-11 650.0P — Vol 9,082 | 最新价 $3.47 | OI 8125→15058 (ΔOI +6933张) | ΔOI/Volume 76.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6933张（+85.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 69,670 张（Put 59,319 / Call 10,351），跨 4 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $25M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 278.9k / P 566.0k，今日成交量: C 509.8k / P 602.1k，平值价格ATM: C $2.58 / P $4.15 ｜ ATM IV 45.9%，预期波动 ±1.0%，Max Pain 661
Top ΔOI: C 682 +5,239 ｜ P 660 +5,131 ｜ P 650 +5,113

📆 Forward Expiration Structure

12-07  C +23.3k / P +41.5k ｜ Activity HIGH ｜ 3D
12-08  C +6.4k / P +21.0k ｜ Activity HIGH ｜ 4D
12-09  C +4.7k / P +12.0k ｜ Activity HIGH ｜ 5D
12-10  C +9.1k / P +24.1k ｜ Activity HIGH ｜ 6D

📆 12-07 Forward Structure
存量OI: C 57.8k / P 130.3k，今日变化ΔOI: C +23.3k / P +41.5k，平值价格ATM: C $5.31 / P $6.37 ｜ ATM IV 23.4%，净 delta 敞口 -1.5M shares
Top ΔOI: P 649 +4,516 ｜ P 661 +4,507 ｜ C 670 +4,346
仓位参考: Max Pain 665 ｜ Call Wall 670（+1.9%，弱）（OI 6.7k） ｜ Put Wall 661（+0.5%，弱）（OI 12.1k）
量化解读： 存量 Put 重｜ATM IV 23.4%｜历史 Rank 97%（近端代理）｜IV/RV 0.60×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,460,526 股

📆 12-08 Forward Structure
存量OI: C 26.2k / P 69.7k，今日变化ΔOI: C +6.4k / P +21.0k，平值价格ATM: C $6.84 / P $7.80 ｜ ATM IV 25.8%，净 delta 敞口 -788k shares
Top ΔOI: P 660 +7,636 ｜ P 650 +1,406
仓位参考: Max Pain 664 ｜ Call Wall 670（+1.9%，弱）（OI 1.2k） ｜ Put Wall 660（+0.4%，弱）（OI 8.2k）
量化解读： 存量 Put 重｜ATM IV 25.8%｜历史 Rank 97%（近端代理）｜IV/RV 0.66×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 788,181 股

📆 12-09 Forward Structure
存量OI: C 28.3k / P 48.4k，今日变化ΔOI: C +4.7k / P +12.0k，平值价格ATM: C $8.36 / P $9.27 ｜ ATM IV 28.0%，净 delta 敞口 -331k shares
Top ΔOI: C 700 +1,253 ｜ P 665 +1,004
仓位参考: Max Pain 665 ｜ Call Wall 665（+1.2%）（OI 3.8k） ｜ Put Wall 650（-1.1%，弱）（OI 2.6k）
量化解读： 存量 Put 重｜ATM IV 28.0%｜历史 Rank 97%（近端代理）｜IV/RV 0.71×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 330,995 股

📆 12-10 Forward Structure
存量OI: C 15.4k / P 33.5k，今日变化ΔOI: C +9.1k / P +24.1k，平值价格ATM: C $10.01 / P $10.61 ｜ ATM IV 29.4%，净 delta 敞口 -549k shares
Top ΔOI: P 585 +3,342 ｜ P 667 +2,540
仓位参考: Max Pain 667 ｜ Call Wall 670（+1.9%，弱）（OI 1.2k） ｜ Put Wall 667（+1.5%，弱）（OI 2.5k）
量化解读： 存量 Put 重｜ATM IV 29.4%｜历史 Rank 97%（近端代理）｜IV/RV 0.75×（近似）｜净 delta 敞口 负 549,191 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/QQQ_morning.json