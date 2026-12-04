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
🟡 **近现价集中开仓**: 12-07 733P ΔOI +4,828（距现价 +0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SPY

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 739.18 → 今开 734.11（-0.7%） | 较昨收变动（含盘初走势） ｜ 今日高 736.20 ｜ 低 728.92

Options: P/C成交量 1.36 | OI比 1.10 | ATM IV 29.4% | Skew 4.2pp | Term 0.56 | ExpMove ±1.1%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.56，近月 IV 高于远月）｜保护溢价中性（Skew 4.2pp）｜当日成交偏 Put（P/C量 1.36）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.36×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.10×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 44% ｜ P/C OI(近端) 4%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 44%）｜近端持仓极端 Call 重（P/C OI 分位 4%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-07（3D）±1.1% ｜ 12-08（4D）±1.4% ｜ 12-09（5D）±1.7% ｜ 12-10（6D）±2.0%
   ⇒ IV–VIX Spread: +8.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -535,094,033 | GEX Change vs 上次快照 -727,318,866 | Flip: Primary Flip: 736.94（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 3098 / LOW 410 / INVALID 2884
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 736.94（全链重定价，覆盖 95%）
最近结构参考: Flip 737（现价低于该位 0.7%）
量化视角： 负 Gamma（5.35亿，历史分位 44%，中性区）｜由正转负（7.27亿）｜现价位于 Flip 下方 0.70%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 734（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 737（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-10 730.0P — Vol 36,126 | 最新价 $3.08 | OI 5909→40277 (ΔOI +34368张) | ΔOI/Volume 95.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增34368张（+581.6% vs前日OI），连续性待观察（方向未知）
12-10 715.0P — Vol 34,058 | 最新价 $1.08 | OI 2315→36067 (ΔOI +33752张) | ΔOI/Volume 99.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增33752张（+1458.0% vs前日OI），连续性待观察（方向未知）
12-18 706.0P — Vol 19,302 | 最新价 $2.22 | OI 10540→26285 (ΔOI +15745张) | ΔOI/Volume 81.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15745张（+149.4% vs前日OI），连续性待观察（方向未知）
12-10 760.0C — Vol 12,751 | 最新价 $0.29 | OI 4700→14951 (ΔOI +10251张) | ΔOI/Volume 80.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10251张（+218.1% vs前日OI），连续性待观察（方向未知）
12-10 758.0C — Vol 10,569 | 最新价 $0.43 | OI 0→10135 (ΔOI +10135张) | ΔOI/Volume 95.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10135张（前日OI缺失），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 104,251 张（Put 83,865 / Call 20,386），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $18M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 523.6k / P 573.9k，今日成交量: C 658.6k / P 898.4k，平值价格ATM: C $1.67 / P $3.08 ｜ ATM IV 29.4%，预期波动 ±0.6%，Max Pain 734
Top ΔOI: P 735 +9,881 ｜ P 730 +8,214 ｜ C 752 -7,563

📆 Forward Expiration Structure

12-07  C +39.0k / P +35.4k ｜ Activity HIGH ｜ 3D
12-08  C +10.1k / P +20.1k ｜ Activity HIGH ｜ 4D
12-09  C +5.9k / P +32.0k ｜ Activity HIGH ｜ 5D
12-10  C +64.9k / P +96.4k ｜ Activity HIGH ｜ 6D

📆 12-07 Forward Structure
存量OI: C 121.0k / P 130.9k，今日变化ΔOI: C +39.0k / P +35.4k，平值价格ATM: C $3.40 / P $4.79 ｜ ATM IV 14.8%，净 delta 敞口 -684k shares
Top ΔOI: P 733 +4,828 ｜ C 740 +4,779 ｜ P 728 +4,641
仓位参考: Max Pain 735 ｜ Call Wall 750（+2.5%，弱）（OI 7.7k） ｜ Put Wall 710（-3.0%，弱）（OI 7.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 14.8%｜历史 Rank 95%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 683,780 股

📆 12-08 Forward Structure
存量OI: C 49.2k / P 81.4k，今日变化ΔOI: C +10.1k / P +20.1k，平值价格ATM: C $4.45 / P $5.55 ｜ ATM IV 16.1%，净 delta 敞口 -341k shares
Top ΔOI: P 715 +5,032 ｜ P 700 +4,723 ｜ P 717 +1,725
仓位参考: Max Pain 735 ｜ Call Wall 749（+2.4%，弱）（OI 4.0k） ｜ Put Wall 715（-2.3%，弱）（OI 5.9k）
量化解读： 存量 Put 重｜ATM IV 16.1%｜历史 Rank 95%（近端代理）｜IV/RV 0.63×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 341,247 股

📆 12-09 Forward Structure
存量OI: C 93.2k / P 153.4k，今日变化ΔOI: C +5.9k / P +32.0k，平值价格ATM: C $5.65 / P $6.87 ｜ ATM IV 17.5%，净 delta 敞口 -514k shares
Top ΔOI: C 770 -9,976 ｜ C 754 +7,198 ｜ C 765 -4,977
仓位参考: Max Pain 738 ｜ Call Wall 747（+2.1%，弱）（OI 5.8k）
量化解读： 存量 Put 重｜ATM IV 17.5%｜历史 Rank 95%（近端代理）｜IV/RV 0.68×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 513,746 股

📆 12-10 Forward Structure
存量OI: C 85.7k / P 140.9k，今日变化ΔOI: C +64.9k / P +96.4k，平值价格ATM: C $7.00 / P $7.74 ｜ ATM IV 18.5%，净 delta 敞口 -2.4M shares
Top ΔOI: P 730 +34,368 ｜ P 715 +33,752 ｜ C 760 +10,251
仓位参考: Max Pain 740 ｜ Call Wall 750（+2.5%，弱）（OI 11.3k） ｜ Put Wall 730（-0.2%，弱）（OI 40.3k）
量化解读： 存量 Put 重｜ATM IV 18.5%｜历史 Rank 95%（近端代理）｜IV/RV 0.72×（近似）｜净 delta 敞口 负 2,425,937 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SPY_morning.json