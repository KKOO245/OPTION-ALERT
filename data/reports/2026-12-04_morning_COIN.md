# 期权晨报 2026-12-04（快照 10:20 ET）

📊 市场环境

SPY $731.36 ｜ QQQ $654.70
VIX 21.16 ↑14.6%（5D -11.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 39.5（fear）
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
🔴 **Vol Regime 升档**: NORMAL → ELEVATED（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-11 90P ΔOI +2,372（距现价 -3.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## COIN

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 97.38 → 今开 95.33（-2.1%） | 较昨收变动（含盘初走势） ｜ 今日高 98.08 ｜ 低 92.60

Options: P/C成交量 0.36 | OI比 0.68 | ATM IV 151.4% | Skew 9.1pp | Term 0.57 | ExpMove ±10.3%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.57，近月 IV 高于远月）｜保护溢价显著（Skew 9.1pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.68）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.36×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.68×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±10.3% ｜ 12-18（14D）±14.8% ｜ 12-24（20D）±16.3% ｜ 12-31（27D）±19.8%
   ⇒ IV–VIX Spread: +130.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -3,786,329 | GEX Change vs 上次快照 2,654,764 | Flip: Primary Flip: 95.94（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 87%（带内） ｜ IV 有效性: VALID 349 / LOW 205 / INVALID 372
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 95.94（全链重定价，覆盖 87%）
最近结构参考: Flip 96（现价低于该位 2.3%）
量化视角： 负 Gamma（379万，无历史分位）｜负 Gamma 缓解（+265万）｜现价位于 Flip 下方 2.35%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 101（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 96（全链重定价，覆盖 87%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 101.0P — Vol 6,191 | 最新价 $7.70 | OI 18→5610 (ΔOI +5592张) | ΔOI/Volume 90.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5592张（+31066.7% vs前日OI），连续性待观察（方向未知）
12-11 87.0P — Vol 6,212 | 最新价 $2.00 | OI 24→5610 (ΔOI +5586张) | ΔOI/Volume 89.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5586张（+23275.0% vs前日OI），连续性待观察（方向未知）
12-11 90.0P — Vol 3,533 | 最新价 $2.55 | OI 928→3300 (ΔOI +2372张) | ΔOI/Volume 67.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2372张（+255.6% vs前日OI），连续性待观察（方向未知）
12-11 100.0C — Vol 2,957 | 最新价 $4.30 | OI 141→2403 (ΔOI +2262张) | ΔOI/Volume 76.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2262张（+1604.3% vs前日OI），连续性待观察（方向未知）
12-11 104.0C — Vol 2,132 | 最新价 $2.81 | OI 149→2158 (ΔOI +2009张) | ΔOI/Volume 94.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2009张（+1348.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 17,821 张（Put 13,550 / Call 4,271），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $6M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 73.5k / P 50.1k，今日成交量: C 22.7k / P 8.1k，平值价格ATM: C $1.34 / P $1.66 ｜ ATM IV 151.4%，预期波动 ±3.2%，Max Pain 101
Top ΔOI: P 116 -2,194 ｜ P 90 +1,733 ｜ C 99 +1,530

📆 Forward Expiration Structure

12-11  C +9.8k / P +21.3k ｜ Activity HIGH ｜ 7D
12-18  C +3.4k / P +1.2k ｜ Activity HIGH ｜ 14D
12-24  C +1.8k / P +2.0k ｜ Activity HIGH ｜ 20D
12-31  C +1.6k / P +0.6k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 23.7k / P 34.1k，今日变化ΔOI: C +9.8k / P +21.3k，平值价格ATM: C $5.20 / P $4.50 ｜ ATM IV 98.7%，净 delta 敞口 -504k shares
Top ΔOI: P 101 +5,592 ｜ P 87 +5,586 ｜ P 90 +2,372
仓位参考: Max Pain 101 ｜ Call Wall 100（+6.7%，弱）（OI 2.4k） ｜ Put Wall 87（-7.1%，弱）（OI 5.6k）
量化解读： 存量 Put 重｜ATM IV 98.7%｜历史 Rank 98%（近端代理）｜IV/RV 1.46×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 503,994 股

📆 12-18 Forward Structure
存量OI: C 146.0k / P 67.3k，今日变化ΔOI: C +3.4k / P +1.2k，平值价格ATM: C $6.85 / P $7.05 ｜ ATM IV 94.7%，净 delta 敞口 214k shares
Top ΔOI: P 80 +1,884 ｜ P 85 +1,860
仓位参考: Max Pain 130 ｜ Put Wall 85（-9.3%，弱）（OI 3.1k）
量化解读： 存量 Call 重｜ATM IV 94.7%｜历史 Rank 98%（近端代理）｜IV/RV 1.40×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 213,549 股

📆 12-24 Forward Structure
存量OI: C 7.6k / P 6.8k，今日变化ΔOI: C +1.8k / P +2.0k，平值价格ATM: C $7.50 / P $7.80 ｜ ATM IV 90.2%，净 delta 敞口 -41k shares
Top ΔOI: C 120 +990 ｜ P 95 +832 ｜ P 90 +822
仓位参考: Max Pain 105 ｜ Call Wall 100（+6.7%，弱）（OI 0.4k） ｜ Put Wall 90（-3.9%，弱）（OI 1.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 90.2%｜历史 Rank 98%（近端代理）｜IV/RV 1.34×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 40,670 股

📆 12-31 Forward Structure
存量OI: C 5.4k / P 16.2k，今日变化ΔOI: C +1.6k / P +0.6k，平值价格ATM: C $9.23 / P $9.34 ｜ ATM IV 86.9%，净 delta 敞口 16k shares
Top ΔOI: C 120 +745 ｜ P 80 +182 ｜ C 100 +173
仓位参考: Max Pain 110
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 86.9%｜历史 Rank 98%（近端代理）｜IV/RV 1.29×（近似）｜净 delta 敞口 正 15,752 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/COIN_morning.json