# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:21） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 95.31 → 今开 95.04（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 97.29 ｜ 低 94.52

Options: P/C成交量 0.61 | OI比 0.57 | ATM IV 95.3% | Skew 0.0pp | Term 0.88 | ExpMove ±7.9%（近端） | Rank 32%
量化视角： IV 中性（Rank 32%）｜期限结构倒挂（Term 0.88，近月 IV 高于远月）｜保护溢价薄（Skew 0.0pp）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.61×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±7.9% ｜ 01-08（15D）±12.8% ｜ 01-15（22D）±16.4% ｜ 01-22（29D）±19.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 11,684,908 | GEX Change vs 上次快照 9,124,732 | Flip: Primary Flip: 90.49（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 449 / LOW 135 / INVALID 230
结构观察区: Primary Flip 90.49（全链重定价，覆盖 95%）
Call Wall 100（弱结构｜现价低于该位 3.6%）
最近结构参考: Call Wall 100（现价低于该位 3.6%）
量化视角： 正 Gamma（1168万，无历史分位）｜正 Gamma 增强（+912万）｜现价位于 Flip 上方 6.56%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 97（MaxPain，仅结算参考） / 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 110.0C — Vol 4,003 | 最新价 $0.64 | OI 2293→5129 (ΔOI +2836张) | ΔOI/Volume 70.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2836张（+123.7% vs前日OI），连续性待观察（方向未知）
01-15 103.0C — Vol 1,642 | 最新价 $5.43 | OI 479→2039 (ΔOI +1560张) | ΔOI/Volume 95.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1560张（+325.7% vs前日OI），连续性待观察（方向未知）
01-15 104.0C — Vol 1,398 | 最新价 $4.92 | OI 204→1412 (ΔOI +1208张) | ΔOI/Volume 86.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1208张（+592.2% vs前日OI），连续性待观察（方向未知）
01-15 95.0C — Vol 1,177 | 最新价 $8.65 | OI 4142→5077 (ΔOI +935张) | ΔOI/Volume 79.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增935张（+22.6% vs前日OI），连续性待观察（方向未知）
12-24 100.0C — Vol 4,504 | 最新价 $0.33 | OI 4015→4784 (ΔOI +769张) | ΔOI/Volume 17.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增769张（+19.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,308 张（Put 0 / Call 7,308），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 52.9k / P 30.1k，今日成交量: C 6.0k / P 3.7k，平值价格ATM: C $0.56 / P $0.89 ｜ ATM IV 95.3%，预期波动 ±1.5%，Max Pain 97
Top ΔOI: C 100 +769 ｜ C 101 +588 ｜ C 92 +543

📆 Forward Expiration Structure

12-31  C +5.8k / P +1.9k ｜ Activity MEDIUM △ ｜ 7D
01-08  C +1.2k / P +0.2k ｜ Activity MEDIUM △ ｜ 15D
01-15  C +5.6k / P -1.3k ｜ Activity MEDIUM △ ｜ 22D
01-22  C +0.3k / P +1.3k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 43.4k / P 24.8k，今日变化ΔOI: C +5.8k / P +1.9k，平值价格ATM: C $4.02 / P $3.61 ｜ ATM IV 69.9%，净 delta 敞口 151k shares
Top ΔOI: C 110 +2,836 ｜ C 105 -762 ｜ C 91 +751
仓位参考: Max Pain 95 ｜ Call Wall 100（+3.7%，弱）（OI 5.4k） ｜ Put Wall 95（-1.5%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 69.9%｜历史 Rank 32%（近端代理）｜IV/RV 0.59×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 150,905 股

01-08（MEDIUM △）Top ΔOI: 100C +243 ｜ 101C +232
01-08（MEDIUM △）仓位参考: Max Pain 96 ｜ Call Wall 105（+8.9%，弱）（OI 2.0k） ｜ Put Wall 90（-6.7%，弱）（OI 1.1k）

01-15（MEDIUM △）Top ΔOI: 103C +1,560 ｜ 104C +1,208
01-15（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 100（+3.7%，弱）（OI 10.8k） ｜ Put Wall 100（+3.7%，弱）（OI 10.2k）

📆 01-22 Forward Structure
存量OI: C 2.8k / P 4.9k，今日变化ΔOI: C +0.3k / P +1.3k，平值价格ATM: C $9.75 / P $9.40 ｜ ATM IV 84.2%，净 delta 敞口 -15k shares
Top ΔOI: P 75 +586 ｜ P 80 +492
仓位参考: Max Pain 100 ｜ Call Wall 100（+3.7%，弱）（OI 0.3k） ｜ Put Wall 100（+3.7%，弱）（OI 0.4k）
量化解读： 存量 Put 重｜ATM IV 84.2%｜历史 Rank 32%（近端代理）｜IV/RV 0.71×（近似）｜净 delta 敞口 负 14,998 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/NBIS_morning.json