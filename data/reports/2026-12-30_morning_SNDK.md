# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $672.75
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 88C ΔOI +1,676（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 86.52 → 今开 87.98（+1.7%） | 较昨收变动（含盘初走势） ｜ 今日高 89.60 ｜ 低 86.32

Options: P/C成交量 0.58 | OI比 0.66 | ATM IV 84.0% | Skew 1.5pp | Term 1.02 | ExpMove ±4.0%（近端） | Rank 36%
量化视角： IV 中性（Rank 36%）｜期限结构正常（Term 1.02）｜保护溢价薄（Skew 1.5pp）｜存量 Call 偏重（OI比 0.66）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.66×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±4.0% ｜ 01-08（9D）±10.4% ｜ 01-15（16D）±14.1% ｜ 01-22（23D）±16.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 24,999,282 | GEX Change vs 上次快照 21,156,897 | Flip: Primary Flip: 85.39（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 459 / LOW 447 / INVALID 364
结构观察区: Primary Flip 85.39（全链重定价，覆盖 97%）
最近结构参考: Flip 85（现价高于该位 3.2%）
量化视角： 正 Gamma（2500万，无历史分位）｜正 Gamma 增强（+2116万）｜现价位于 Flip 上方 3.23%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 88（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 85（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 80.0C — Vol 2,095 | 最新价 $9.89 | OI 3625→5632 (ΔOI +2007张) | ΔOI/Volume 95.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2007张（+55.4% vs前日OI），连续性待观察（方向未知）
01-08 100.0C — Vol 4,842 | 最新价 $0.85 | OI 6336→8066 (ΔOI +1730张) | ΔOI/Volume 35.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1730张（+27.3% vs前日OI），连续性待观察（方向未知）
12-31 88.0C — Vol 5,322 | 最新价 $1.38 | OI 2177→3853 (ΔOI +1676张) | ΔOI/Volume 31.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1676张（+77.0% vs前日OI），连续性待观察（方向未知）
01-15 75.0C — Vol 1,571 | 最新价 $13.60 | OI 4188→5421 (ΔOI +1233张) | ΔOI/Volume 78.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1233张（+29.4% vs前日OI），连续性待观察（方向未知）
01-08 65.0P — Vol 1,228 | 最新价 $0.05 | OI 1635→2590 (ΔOI +955张) | ΔOI/Volume 77.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增955张（+58.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,601 张（Put 955 / Call 6,646），跨 3 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +2.6k / P +1.8k ｜ Activity MEDIUM △ ｜ 1D
01-08  C +6.3k / P +4.3k ｜ Activity HIGH ｜ 9D
01-15  C +4.1k / P -2.7k ｜ Activity HIGH ｜ 16D
01-22  C +0.7k / P +0.6k ｜ Activity HIGH ｜ 23D

📆 12-31 Forward Structure
存量OI: C 140.3k / P 92.4k，今日变化ΔOI: C +2.6k / P +1.8k，平值价格ATM: C $1.68 / P $1.84 ｜ ATM IV 84.0%，净 delta 敞口 29k shares
Top ΔOI: C 88 +1,676 ｜ C 80 -1,408 ｜ C 75 -894
仓位参考: Max Pain 88 ｜ Call Wall 90（+2.1%，弱）（OI 11.4k） ｜ Put Wall 88.75（+0.7%，弱）（OI 8.7k）
量化解读： 存量 Call 重｜ATM IV 84.0%｜历史 Rank 36%（近端代理）｜IV/RV 1.03×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 28,990 股

📆 01-08 Forward Structure
存量OI: C 40.0k / P 27.3k，今日变化ΔOI: C +6.3k / P +4.3k，平值价格ATM: C $4.70 / P $4.50 ｜ ATM IV 81.3%，净 delta 敞口 151k shares
Top ΔOI: C 100 +1,730 ｜ C 86 +753
仓位参考: Max Pain 86 ｜ Call Wall 90（+2.1%，弱）（OI 3.2k） ｜ Put Wall 80（-9.2%，弱）（OI 3.8k）
量化解读： 存量 Call 重｜ATM IV 81.3%｜历史 Rank 36%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 150,915 股

📆 01-15 Forward Structure
存量OI: C 922.8k / P 897.6k，今日变化ΔOI: C +4.1k / P -2.7k，平值价格ATM: C $6.50 / P $5.90 ｜ ATM IV 82.7%，净 delta 敞口 640k shares
Top ΔOI: C 80 +2,007 ｜ P 138 -1,430 ｜ C 75 +1,233
仓位参考: Max Pain 90 ｜ Call Wall 88.75（+0.7%，弱）（OI 22.8k） ｜ Put Wall 87.5（-0.7%，弱）（OI 23.1k）
量化解读： 存量两侧均衡｜ATM IV 82.7%｜历史 Rank 36%（近端代理）｜IV/RV 1.02×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 640,394 股

📆 01-22 Forward Structure
存量OI: C 13.6k / P 9.5k，今日变化ΔOI: C +0.7k / P +0.6k，平值价格ATM: C $6.40 / P $7.90 ｜ ATM IV 79.5%，净 delta 敞口 6k shares
Top ΔOI: C 95 +164
仓位参考: Max Pain 90 ｜ Call Wall 90（+2.1%，弱）（OI 1.4k） ｜ Put Wall 85（-3.6%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 79.5%｜历史 Rank 36%（近端代理）｜IV/RV 0.98×（近似）｜净 delta 敞口 正 6,278 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/SNDK_morning.json