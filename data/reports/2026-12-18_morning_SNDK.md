# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $726.64 ｜ QQQ $675.77
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-31 85P ΔOI +646（距现价 -1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 96.55 → 今开 89.18（-7.6%） | 较昨收变动（含盘初走势） ｜ 今日高 91.57 ｜ 低 86.36

Options: P/C成交量 0.66 | OI比 0.70 | ATM IV 152.1% | Skew 5.2pp | Term 0.59 | ExpMove ±9.2%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.59，近月 IV 高于远月）｜保护溢价中性（Skew 5.2pp）｜存量 Call 偏重（OI比 0.70）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.66×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.70×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±9.2% ｜ 12-31（13D）±16.4% ｜ 01-08（21D）±17.0% ｜ 01-15（28D）±19.6%
   ⇒ IV–VIX Spread: +132.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,271,945 | GEX Change vs 上次快照 -31,681,311 | Flip: Primary Flip: 86.77（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 672 / LOW 524 / INVALID 916
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 86.77（全链重定价，覆盖 92%）
最近结构参考: Flip 87（现价低于该位 0.3%）
量化视角： 负 Gamma（127万，无历史分位）｜由正转负（3168万）｜现价位于 Flip 下方 0.26%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 90（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 87（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 100.0C — Vol 45,078 | 最新价 $1.69 | OI 18981→25599 (ΔOI +6618张) | ΔOI/Volume 14.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6618张（+34.9% vs前日OI），连续性待观察（方向未知）
12-18 105.0C — Vol 14,742 | 最新价 $0.64 | OI 13597→16620 (ΔOI +3023张) | ΔOI/Volume 20.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3023张（+22.2% vs前日OI），连续性待观察（方向未知）
12-18 92.5P — Vol 9,995 | 最新价 $1.45 | OI 2741→5521 (ΔOI +2780张) | ΔOI/Volume 27.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2780张（+101.4% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 5,947 | 最新价 $5.80 | OI 3157→5844 (ΔOI +2687张) | ΔOI/Volume 45.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2687张（+85.1% vs前日OI），连续性待观察（方向未知）
12-24 110.0C — Vol 6,069 | 最新价 $1.40 | OI 2022→4475 (ΔOI +2453张) | ΔOI/Volume 40.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2453张（+121.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 17,561 张（Put 2,780 / Call 14,781），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 674.6k / P 470.0k，今日成交量: C 41.2k / P 27.0k，平值价格ATM: C $1.70 / P $1.15 ｜ ATM IV 152.1%，预期波动 ±3.3%，Max Pain 90
Top ΔOI: C 100 +6,618 ｜ C 95 -3,462 ｜ C 105 +3,023

📆 Forward Expiration Structure

12-24  C +11.7k / P +4.5k ｜ Activity HIGH ｜ 6D
12-31  C +5.1k / P +1.7k ｜ Activity HIGH ｜ 13D
01-08  C +0.9k / P +0.3k ｜ Activity HIGH ｜ 21D
01-15  C +3.9k / P +1.4k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 79.5k / P 47.8k，今日变化ΔOI: C +11.7k / P +4.5k，平值价格ATM: C $4.27 / P $3.70 ｜ ATM IV 87.9%，净 delta 敞口 -198k shares
Top ΔOI: C 100 +1,806
仓位参考: Max Pain 92 ｜ Call Wall 95（+9.8%，弱）（OI 3.3k） ｜ Put Wall 90（+4.0%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 87.9%｜历史 Rank 90%（近端代理）｜IV/RV 0.78×（近似）｜净 delta 敞口 负 197,674 股

📆 12-31 Forward Structure
存量OI: C 65.3k / P 39.5k，今日变化ΔOI: C +5.1k / P +1.7k，平值价格ATM: C $8.81 / P $5.34 ｜ ATM IV 87.6%，净 delta 敞口 -15k shares
Top ΔOI: C 100 +2,687 ｜ P 85 +646
仓位参考: Max Pain 92 ｜ Call Wall 95（+9.8%，弱）（OI 2.8k） ｜ Put Wall 80（-7.6%，弱）（OI 3.0k）
量化解读： 存量 Call 重｜ATM IV 87.6%｜历史 Rank 90%（近端代理）｜IV/RV 0.78×（近似）｜净 delta 敞口 负 15,223 股

📆 01-08 Forward Structure
存量OI: C 17.6k / P 10.3k，今日变化ΔOI: C +0.9k / P +0.3k，平值价格ATM: C $8.39 / P $6.33 ｜ ATM IV 89.1%，净 delta 敞口 10k shares
Top ΔOI: C 95 +353 ｜ C 100 +237
仓位参考: Max Pain 90 ｜ Call Wall 85（-1.8%，弱）（OI 1.3k） ｜ Put Wall 85（-1.8%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 89.1%｜历史 Rank 90%（近端代理）｜IV/RV 0.79×（近似）｜净 delta 敞口 正 9,950 股

📆 01-15 Forward Structure
存量OI: C 888.9k / P 955.8k，今日变化ΔOI: C +3.9k / P +1.4k，平值价格ATM: C $9.09 / P $7.90 ｜ ATM IV 89.4%，净 delta 敞口 39k shares
Top ΔOI: P 140 +1,488 ｜ C 46 +1,400 ｜ C 97 +1,062
仓位参考: Max Pain 100 ｜ Call Wall 88.75（+2.5%，弱）（OI 22.4k） ｜ Put Wall 87.5（+1.1%，弱）（OI 22.9k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 89.4%｜历史 Rank 90%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 正 38,709 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/SNDK_morning.json