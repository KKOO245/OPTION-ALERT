# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:03） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 88C ΔOI +1,676（距现价 +2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 87.98 → 收盘 85.55（-2.8%） ｜ 今日高 89.60 ｜ 低 85.03 ｜ 昨收 86.52 → 收盘 85.55（-1.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.55 | OI比 0.66 | ATM IV 85.2% | Skew 2.8pp | Term 1.06 | ExpMove ±3.7%（近端） | Rank 37%
量化视角： IV 中性（Rank 37%）｜期限结构正常（Term 1.06）｜保护溢价中性（Skew 2.8pp）｜存量 Call 偏重（OI比 0.66）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.66×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±3.7% ｜ 01-08（9D）±10.4% ｜ 01-15（16D）±14.4% ｜ 01-22（23D）±16.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,047,270 | GEX Change vs 上次快照 -23,952,013 | Flip: Primary Flip: 85.43（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 471 / LOW 453 / INVALID 346
结构观察区: Primary Flip 85.43（全链重定价，覆盖 97%）
最近结构参考: Flip 85（现价高于该位 0.1%）
量化视角： 正 Gamma（105万，无历史分位）｜正 Gamma 减弱（2395万）｜现价位于 Flip 上方 0.15%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 88（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 85（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 85.0P — Vol 3,719 | 最新价 $1.30 | OI 2580→7403 (ΔOI +4823张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4823张（+186.9% vs前日OI），连续性待观察（方向未知）
01-15 90.0C — Vol 1,699 | 最新价 $4.70 | OI 15211→19986 (ΔOI +4775张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4775张（+31.4% vs前日OI），连续性待观察（方向未知）
12-31 86.0C — Vol 1,987 | 最新价 $2.30 | OI 766→3761 (ΔOI +2995张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2995张（+391.0% vs前日OI），连续性待观察（方向未知）
12-31 90.0C — Vol 8,021 | 最新价 $0.78 | OI 8424→10901 (ΔOI +2477张) | ΔOI/Volume 30.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2477张（+29.4% vs前日OI），连续性待观察（方向未知）
12-31 87.0P — Vol 1,286 | 最新价 $2.25 | OI 565→2915 (ΔOI +2350张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2350张（+415.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 17,420 张（Put 7,173 / Call 10,247），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +2.6k / P +1.8k ｜ Activity MEDIUM △ ｜ 1D
01-08  C +6.3k / P +4.3k ｜ Activity HIGH ｜ 9D
01-15  C +4.1k / P -2.7k ｜ Activity HIGH ｜ 16D
01-22  C +0.7k / P +0.6k ｜ Activity HIGH ｜ 23D

📆 12-31 Forward Structure
存量OI: C 140.3k / P 92.4k，今日变化ΔOI: C +2.6k / P +1.8k，平值价格ATM: C $1.35 / P $1.80 ｜ ATM IV 85.2%，净 delta 敞口 -91k shares
Top ΔOI: C 88 +1,676 ｜ C 80 -1,408 ｜ C 75 -894
仓位参考: Max Pain 88 ｜ Call Wall 90（+5.2%，弱）（OI 11.4k） ｜ Put Wall 88.75（+3.7%，弱）（OI 8.7k）
量化解读： 存量 Call 重｜ATM IV 85.2%｜历史 Rank 37%（近端代理）｜IV/RV 1.05×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 91,322 股

📆 01-08 Forward Structure
存量OI: C 40.0k / P 27.3k，今日变化ΔOI: C +6.3k / P +4.3k，平值价格ATM: C $4.25 / P $4.65 ｜ ATM IV 82.2%，净 delta 敞口 87k shares
Top ΔOI: C 100 +1,730 ｜ C 86 +753
仓位参考: Max Pain 86 ｜ Call Wall 90（+5.2%，弱）（OI 3.2k） ｜ Put Wall 80（-6.5%，弱）（OI 3.8k）
量化解读： 存量 Call 重｜ATM IV 82.2%｜历史 Rank 37%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 87,179 股

📆 01-15 Forward Structure
存量OI: C 922.8k / P 897.6k，今日变化ΔOI: C +4.1k / P -2.7k，平值价格ATM: C $5.90 / P $6.41 ｜ ATM IV 85.1%，净 delta 敞口 614k shares
Top ΔOI: C 80 +2,007 ｜ P 138 -1,430 ｜ C 75 +1,233
仓位参考: Max Pain 90 ｜ Call Wall 88.75（+3.7%，弱）（OI 22.8k） ｜ Put Wall 87.5（+2.3%，弱）（OI 23.1k）
量化解读： 存量两侧均衡｜ATM IV 85.1%｜历史 Rank 37%（近端代理）｜IV/RV 1.05×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 614,079 股

📆 01-22 Forward Structure
存量OI: C 13.6k / P 9.5k，今日变化ΔOI: C +0.7k / P +0.6k，平值价格ATM: C $7.50 / P $6.82 ｜ ATM IV 83.7%，净 delta 敞口 2k shares
Top ΔOI: C 95 +164
仓位参考: Max Pain 90 ｜ Call Wall 90（+5.2%，弱）（OI 1.4k） ｜ Put Wall 85（-0.6%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 83.7%｜历史 Rank 37%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 2,130 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/SNDK_evening.json