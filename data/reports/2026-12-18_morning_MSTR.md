# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $727.25 ｜ QQQ $677.90
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 59C ΔOI +9,559（距现价 +3.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 58.80 → 今开 55.41（-5.8%） | 较昨收变动（含盘初走势） ｜ 今日高 57.70 ｜ 低 55.38

Options: P/C成交量 1.37 | OI比 0.54 | ATM IV 122.8% | Skew 8.0pp | Term 0.80 | ExpMove ±9.8%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价显著（Skew 8.0pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.54）+ 当日成交偏 Put（P/C量 1.37）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.37×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±9.8% ｜ 12-31（13D）±13.8% ｜ 01-08（21D）±18.2% ｜ 01-15（28D）±21.7%
   ⇒ IV–VIX Spread: +103.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 22,694,273 | GEX Change vs 上次快照 31,980,348 | Flip: Primary Flip: 54.58（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 402 / LOW 228 / INVALID 550
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 54.58（全链重定价，覆盖 92%）
最近结构参考: Flip 55（现价高于该位 4.1%）
量化视角： 正 Gamma（2269万，无历史分位）｜由负转正（+3198万）｜现价位于 Flip 上方 4.11%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 61（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 55（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 60.0C — Vol 22,857 | 最新价 $2.75 | OI 1603→19659 (ΔOI +18056张) | ΔOI/Volume 79.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18056张（+1126.4% vs前日OI），连续性待观察（方向未知）
12-24 63.5C — Vol 13,825 | 最新价 $1.61 | OI 188→13629 (ΔOI +13441张) | ΔOI/Volume 97.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13441张（+7149.5% vs前日OI），连续性待观察（方向未知）
12-24 59.0C — Vol 11,282 | 最新价 $3.20 | OI 1080→10639 (ΔOI +9559张) | ΔOI/Volume 84.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9559张（+885.1% vs前日OI），连续性待观察（方向未知）
12-24 63.0C — Vol 8,271 | 最新价 $1.71 | OI 502→7962 (ΔOI +7460张) | ΔOI/Volume 90.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7460张（+1486.1% vs前日OI），连续性待观察（方向未知）
12-24 62.0C — Vol 9,359 | 最新价 $2.04 | OI 696→7952 (ΔOI +7256张) | ΔOI/Volume 77.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7256张（+1042.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 55,772 张（Put 0 / Call 55,772），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 479.0k / P 256.7k，今日成交量: C 20.9k / P 28.7k，平值价格ATM: C $0.55 / P $1.00 ｜ ATM IV 122.8%，预期波动 ±2.7%，Max Pain 61
Top ΔOI: P 70 -11,197 ｜ P 53 -2,598 ｜ C 60 +2,278

📆 Forward Expiration Structure

12-24  C +70.3k / P +21.7k ｜ Activity HIGH ｜ 6D
12-31  C +3.0k / P +7.6k ｜ Activity MEDIUM △ ｜ 13D
01-08  C +0.8k / P +2.3k ｜ Activity MEDIUM △ ｜ 21D
01-15  C +2.2k / P +1.3k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 146.1k / P 98.1k，今日变化ΔOI: C +70.3k / P +21.7k，平值价格ATM: C $2.61 / P $2.97 ｜ ATM IV 95.0%，净 delta 敞口 1.2M shares
Top ΔOI: C 60 +18,056 ｜ C 63 +13,441 ｜ C 59 +9,559
仓位参考: Max Pain 57 ｜ Call Wall 60（+5.6%，弱）（OI 19.7k） ｜ Put Wall 55（-3.2%，弱）（OI 7.3k）
量化解读： 存量 Call 重｜ATM IV 95.0%｜历史 Rank 90%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 1,206,144 股

12-31（MEDIUM △）Top ΔOI: 40P +5,598 ｜ 62C +722
12-31（MEDIUM △）仓位参考: Max Pain 65 ｜ Call Wall 60（+5.6%，弱）（OI 0.9k） ｜ Put Wall 55（-3.2%，弱）（OI 5.4k）

01-08（MEDIUM △）Top ΔOI: 45P +715
01-08（MEDIUM △）仓位参考: Max Pain 65 ｜ Call Wall 60（+5.6%，弱）（OI 1.4k） ｜ Put Wall 60（+5.6%，弱）（OI 1.9k）

📆 01-15 Forward Structure
存量OI: C 438.2k / P 225.5k，今日变化ΔOI: C +2.2k / P +1.3k，平值价格ATM: C $7.10 / P $5.22 ｜ ATM IV 98.8%，净 delta 敞口 355k shares
Top ΔOI: P 120 -2,896 ｜ P 45 +1,917
仓位参考: Max Pain 85 ｜ Put Wall 60（+5.6%，弱）（OI 10.6k）
量化解读： 存量 Call 重｜ATM IV 98.8%｜历史 Rank 90%（近端代理）｜IV/RV 1.07×（近似）｜净 delta 敞口 正 354,678 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/MSTR_morning.json