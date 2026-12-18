# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $718.86 ｜ QQQ $668.70
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-21 670C ΔOI +7,680（距现价 +0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 667.39 → 今开 664.88（-0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 669.15 ｜ 低 663.34

Options: P/C成交量 0.90 | OI比 0.88 | ATM IV 32.4% | Skew 4.5pp | Term 0.69 | ExpMove ±1.3%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.69，近月 IV 高于远月）｜保护溢价中性（Skew 4.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.90×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.88×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 86% ｜ P/C OI(近端) 2%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 86%）｜近端持仓极端 Call 重（P/C OI 分位 2%，历史极低区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-21（3D）±1.3% ｜ 12-22（4D）±1.8% ｜ 12-23（5D）±2.0% ｜ 12-24（6D）±0.0%
   ⇒ IV–VIX Spread: +12.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 419,318,936 | GEX Change vs 上次快照 -205,718,904 | Flip: Primary Flip: 659.01（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 88%（带内） ｜ IV 有效性: VALID 2832 / LOW 659 / INVALID 2407
结构观察区: Primary Flip 659.01（全链重定价，覆盖 88%）
最近结构参考: Flip 659（现价高于该位 0.9%）
量化视角： 正 Gamma（4.19亿，历史分位偏正区，比 86% 的交易日更正）｜正 Gamma 减弱（2.06亿）｜现价位于 Flip 上方 0.95%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 651（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 659（全链重定价，覆盖 88%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 600.0P — Vol 62,963 | 最新价 $3.82 | OI 63741→99339 (ΔOI +35598张) | ΔOI/Volume 56.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增35598张（+55.9% vs前日OI），连续性待观察（方向未知）
12-31 620.0P — Vol 33,931 | 最新价 $2.34 | OI 16886→39449 (ΔOI +22563张) | ΔOI/Volume 66.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22563张（+133.6% vs前日OI），连续性待观察（方向未知）
12-18 664.0P — Vol 40,127 | 最新价 $4.26 | OI 722→21599 (ΔOI +20877张) | ΔOI/Volume 52.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20877张（+2891.6% vs前日OI），连续性待观察（方向未知）
12-31 640.0P — Vol 23,980 | 最新价 $5.05 | OI 19241→37883 (ΔOI +18642张) | ΔOI/Volume 77.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18642张（+96.9% vs前日OI），连续性待观察（方向未知）
12-18 651.0P — Vol 74,050 | 最新价 $1.20 | OI 546→16656 (ΔOI +16110张) | ΔOI/Volume 21.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16110张（+2950.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 113,790 张（Put 113,790 / Call 0），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $39M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 2126.3k / P 1871.6k，今日成交量: C 559.8k / P 502.1k，平值价格ATM: C $0.57 / P $0.43 ｜ ATM IV 32.4%，预期波动 ±0.2%，Max Pain 651
Top ΔOI: C 680 -30,180 ｜ P 664 +20,877 ｜ P 651 +16,110

📆 Forward Expiration Structure

12-21  C +30.7k / P +50.8k ｜ Activity HIGH ｜ 3D
12-22  C +4.1k / P +8.0k ｜ Activity HIGH ｜ 4D
12-23  C +6.9k / P +11.0k ｜ Activity HIGH ｜ 5D
12-24  C +20.9k / P +25.3k ｜ Activity MEDIUM △ ｜ 6D

📆 12-21 Forward Structure
存量OI: C 71.0k / P 158.2k，今日变化ΔOI: C +30.7k / P +50.8k，平值价格ATM: C $4.25 / P $4.62 ｜ ATM IV 16.9%，净 delta 敞口 488k shares
Top ΔOI: C 670 +7,680
仓位参考: Max Pain 650 ｜ Call Wall 650（-2.3%，弱）（OI 9.6k） ｜ Put Wall 650（-2.3%，弱）（OI 4.9k）
量化解读： 存量 Put 重｜ATM IV 16.9%｜历史 Rank 87%（近端代理）｜IV/RV 0.52×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 487,904 股

📆 12-22 Forward Structure
存量OI: C 37.8k / P 59.0k，今日变化ΔOI: C +4.1k / P +8.0k，平值价格ATM: C $5.76 / P $5.99 ｜ ATM IV 19.8%，净 delta 敞口 -163k shares
Top ΔOI: P 655 +971 ｜ C 650 -886
仓位参考: Max Pain 649 ｜ Call Wall 650（-2.3%，弱）（OI 4.2k）
量化解读： 存量 Put 重｜ATM IV 19.8%｜历史 Rank 87%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 162,811 股

📆 12-23 Forward Structure
存量OI: C 35.2k / P 33.7k，今日变化ΔOI: C +6.9k / P +11.0k，平值价格ATM: C $6.69 / P $6.79 ｜ ATM IV 20.7%，净 delta 敞口 -26k shares
Top ΔOI: P 640 +2,670 ｜ C 695 +1,395 ｜ C 676 +1,389
仓位参考: Max Pain 640 ｜ Call Wall 680（+2.2%，弱）（OI 4.6k） ｜ Put Wall 650（-2.3%，弱）（OI 1.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 20.7%｜历史 Rank 87%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 25,707 股

12-24（MEDIUM △）Top ΔOI: 655P +8,902 ｜ 685C +7,759
12-24（MEDIUM △）仓位参考: Max Pain 652 ｜ Call Wall 670（+0.7%，弱）（OI 11.6k） ｜ Put Wall 655（-1.5%，弱）（OI 11.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/QQQ_morning.json