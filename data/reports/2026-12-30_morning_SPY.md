# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $673.17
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
🟡 **近现价集中开仓**: 12-31 755C ΔOI -26,040（距现价 +2.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 736.27 → 今开 736.42（+0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 736.98 ｜ 低 735.59

Options: P/C成交量 1.10 | OI比 0.97 | ATM IV 11.7% | Skew 1.0pp | Term 1.08 | ExpMove ±0.6%（近端） | Rank 36%
量化视角： IV 中性（Rank 36%）｜期限结构正常（Term 1.08）｜保护溢价薄（Skew 1.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.10×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.97×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 75% ｜ P/C OI(近端) 2%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 75%）｜近端持仓极端 Call 重（P/C OI 分位 2%，历史极低区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.6% ｜ 01-04（5D）±0.8% ｜ 01-05（6D）±1.0% ｜ 01-06（7D）±1.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 962,126,325 | GEX Change vs 上次快照 -44,507,287 | Flip: Primary Flip: 732.30（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 2743 / LOW 665 / INVALID 3104
结构观察区: Primary Flip 732.30（全链重定价，覆盖 93%）
Call Wall 750（现价低于该位 1.9%）
最近结构参考: Flip 732（现价高于该位 0.5%）
量化视角： 正 Gamma（9.62亿，历史分位偏正区，比 75% 的交易日更正）｜正 Gamma 减弱（4451万）｜现价位于 Flip 上方 0.47%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 735（MaxPain，仅结算参考）；上方 750（Call Wall）。
• Gamma 区域：切换参考 732（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-30 730.0P — Vol 48,792 | 最新价 $0.33 | OI 5099→25624 (ΔOI +20525张) | ΔOI/Volume 42.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20525张（+402.5% vs前日OI），连续性待观察（方向未知）
12-30 736.0P — Vol 105,533 | 最新价 $1.72 | OI 2052→16981 (ΔOI +14929张) | ΔOI/Volume 14.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14929张（+727.5% vs前日OI），连续性待观察（方向未知）
12-30 736.0C — Vol 92,118 | 最新价 $1.82 | OI 1655→16444 (ΔOI +14789张) | ΔOI/Volume 16.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14789张（+893.6% vs前日OI），连续性待观察（方向未知）
12-30 735.0P — Vol 100,738 | 最新价 $1.34 | OI 2533→15904 (ΔOI +13371张) | ΔOI/Volume 13.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13371张（+527.9% vs前日OI），连续性待观察（方向未知）
01-08 750.0C — Vol 14,698 | 最新价 $0.88 | OI 163582→175099 (ΔOI +11517张) | ΔOI/Volume 78.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11517张（+7.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 75,131 张（Put 48,825 / Call 26,306），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $4M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 214.9k / P 209.3k，今日成交量: C 475.9k / P 522.8k，平值价格ATM: C $0.82 / P $1.04 ｜ ATM IV 11.7%，预期波动 ±0.3%，Max Pain 735
Top ΔOI: P 730 +20,525 ｜ P 736 +14,929 ｜ C 736 +14,789

📆 Forward Expiration Structure

12-31  C +14.9k / P +42.5k ｜ Activity HIGH ｜ 1D
01-04  C +18.4k / P +6.8k ｜ Activity HIGH ｜ 5D
01-05  C +18.6k / P +13.7k ｜ Activity HIGH ｜ 6D
01-06  C +7.9k / P +5.9k ｜ Activity HIGH ｜ 7D

📆 12-31 Forward Structure
存量OI: C 1079.1k / P 1216.1k，今日变化ΔOI: C +14.9k / P +42.5k，平值价格ATM: C $2.24 / P $2.13 ｜ ATM IV 12.6%，净 delta 敞口 225k shares
Top ΔOI: C 755 -26,040 ｜ P 730 +10,580 ｜ C 745 -9,462
仓位参考: Max Pain 730 ｜ Call Wall 745（+1.3%，弱）（OI 63.7k） ｜ Put Wall 730（-0.8%，弱）（OI 43.7k）
量化解读： 存量两侧均衡｜ATM IV 12.6%｜历史 Rank 36%（近端代理）｜IV/RV 0.58×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 225,339 股

📆 01-04 Forward Structure
存量OI: C 115.9k / P 74.2k，今日变化ΔOI: C +18.4k / P +6.8k，平值价格ATM: C $3.21 / P $3.02 ｜ ATM IV 8.8%，净 delta 敞口 325k shares
Top ΔOI: P 725 +3,424 ｜ P 730 -3,296 ｜ P 735 -3,071
仓位参考: Max Pain 735 ｜ Call Wall 750（+1.9%）（OI 13.8k） ｜ Put Wall 729（-0.9%，弱）（OI 6.5k）
量化解读： 存量 Call 重｜ATM IV 8.8%｜历史 Rank 36%（近端代理）｜IV/RV 0.41×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 325,044 股

📆 01-05 Forward Structure
存量OI: C 47.2k / P 40.2k，今日变化ΔOI: C +18.6k / P +13.7k，平值价格ATM: C $3.88 / P $3.55 ｜ ATM IV 9.6%，净 delta 敞口 56k shares
Top ΔOI: C 743 +4,572 ｜ C 749 +4,567 ｜ P 706 +2,027
仓位参考: Max Pain 734 ｜ Call Wall 749（+1.8%，弱）（OI 4.8k） ｜ Put Wall 734（-0.2%，弱）（OI 6.2k）
量化解读： 存量两侧均衡｜ATM IV 9.6%｜历史 Rank 36%（近端代理）｜IV/RV 0.44×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 56,412 股

📆 01-06 Forward Structure
存量OI: C 30.2k / P 21.3k，今日变化ΔOI: C +7.9k / P +5.9k，平值价格ATM: C $4.42 / P $4.00 ｜ ATM IV 10.1%，净 delta 敞口 34k shares
Top ΔOI: P 675 +996 ｜ C 752 +943 ｜ C 738 +858
仓位参考: Max Pain 736 ｜ Call Wall 750（+1.9%）（OI 4.7k） ｜ Put Wall 715（-2.8%，弱）（OI 2.3k）
量化解读： 存量 Call 重｜ATM IV 10.1%｜历史 Rank 36%（近端代理）｜IV/RV 0.47×（近似）｜净 delta 敞口 正 33,549 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/SPY_morning.json