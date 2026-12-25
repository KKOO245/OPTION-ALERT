# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 736C ΔOI +10,033（距现价 -0.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 734.44 → 今开 736.62（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 739.97 ｜ 低 736.28

Options: P/C成交量 0.33 | OI比 0.92 | ATM IV 13.1% | Skew 0.3pp | Term 0.91 | ExpMove ±0.6%（近端） | Rank 48%
量化视角： IV 中性（Rank 48%）｜期限结构正常（Term 0.91）｜保护溢价薄（Skew 0.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.33×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.92×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 90% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 90%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-28（4D）±0.6% ｜ 12-29（5D）±0.7% ｜ 12-30（6D）±0.9% ｜ 12-31（7D）±1.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,954,907,574 | GEX Change vs 上次快照 673,444,739 | Flip: Primary Flip: 728.70（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 2372 / LOW 611 / INVALID 3185
结构观察区: Primary Flip 728.70（全链重定价，覆盖 91%）
Call Wall 750（现价低于该位 1.5%）
最近结构参考: Flip 729（现价高于该位 1.4%）
量化视角： 正 Gamma（19.55亿，历史分位偏正区，比 90% 的交易日更正）｜正 Gamma 增强（+6.73亿）｜现价位于 Flip 上方 1.41%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 727（MaxPain，仅结算参考）；上方 750（Call Wall）。
• Gamma 区域：切换参考 729（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 698.0P — Vol 26,367 | 最新价 $1.83 | OI 1538→26878 (ΔOI +25340张) | ΔOI/Volume 96.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25340张（+1647.6% vs前日OI），连续性待观察（方向未知）
12-24 737.0C — Vol 64,296 | 最新价 $0.70 | OI 7841→19818 (ΔOI +11977张) | ΔOI/Volume 18.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11977张（+152.8% vs前日OI），连续性待观察（方向未知）
12-24 729.0C — Vol 48,106 | 最新价 $6.23 | OI 2331→13436 (ΔOI +11105张) | ΔOI/Volume 23.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11105张（+476.4% vs前日OI），连续性待观察（方向未知）
12-24 740.0C — Vol 63,320 | 最新价 $0.19 | OI 16206→26959 (ΔOI +10753张) | ΔOI/Volume 17.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10753张（+66.3% vs前日OI），连续性待观察（方向未知）
12-28 736.0C — Vol 14,029 | 最新价 $2.00 | OI 348→10381 (ΔOI +10033张) | ΔOI/Volume 71.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10033张（+2883.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 69,208 张（Put 25,340 / Call 43,868），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 504.3k / P 464.3k，今日成交量: C 1167.9k / P 389.7k，平值价格ATM: C $0.92 / P $0.64 ｜ ATM IV 13.1%，预期波动 ±0.2%，Max Pain 727
Top ΔOI: C 737 +11,977 ｜ C 729 +11,105 ｜ C 740 +10,753

📆 Forward Expiration Structure

12-28  C +42.9k / P +19.1k ｜ Activity HIGH ｜ 4D
12-29  C +19.6k / P +22.7k ｜ Activity HIGH ｜ 5D
12-30  C +7.7k / P +19.5k ｜ Activity HIGH ｜ 6D
12-31  C +28.1k / P +51.6k ｜ Activity HIGH ｜ 7D

📆 12-28 Forward Structure
存量OI: C 133.0k / P 95.4k，今日变化ΔOI: C +42.9k / P +19.1k，平值价格ATM: C $2.21 / P $1.87 ｜ ATM IV 6.3%，净 delta 敞口 2.0M shares
Top ΔOI: C 736 +10,033 ｜ C 731 +5,394 ｜ C 735 +3,911
仓位参考: Max Pain 725 ｜ Call Wall 736（-0.4%，弱）（OI 10.4k） ｜ Put Wall 725（-1.9%，弱）（OI 4.6k）
量化解读： 存量 Call 重｜ATM IV 6.3%｜历史 Rank 48%（近端代理）｜IV/RV 0.28×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 2,035,351 股

📆 12-29 Forward Structure
存量OI: C 71.1k / P 61.4k，今日变化ΔOI: C +19.6k / P +22.7k，平值价格ATM: C $2.92 / P $2.52 ｜ ATM IV 7.7%，净 delta 敞口 651k shares
Top ΔOI: P 724 +5,191 ｜ P 719 +4,704 ｜ C 743 +2,978
仓位参考: Max Pain 725 ｜ Call Wall 750（+1.5%，弱）（OI 3.9k） ｜ Put Wall 724（-2.0%，弱）（OI 5.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 7.7%｜历史 Rank 48%（近端代理）｜IV/RV 0.34×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 651,026 股

📆 12-30 Forward Structure
存量OI: C 63.5k / P 49.2k，今日变化ΔOI: C +7.7k / P +19.5k，平值价格ATM: C $3.65 / P $3.10 ｜ ATM IV 8.7%，净 delta 敞口 79k shares
Top ΔOI: P 729 +4,728 ｜ P 724 +4,584 ｜ C 735 +1,803
仓位参考: Max Pain 727 ｜ Call Wall 725（-1.9%，弱）（OI 3.9k） ｜ Put Wall 729（-1.4%，弱）（OI 5.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 8.7%｜历史 Rank 48%（近端代理）｜IV/RV 0.39×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 79,261 股

📆 12-31 Forward Structure
存量OI: C 977.3k / P 1080.8k，今日变化ΔOI: C +28.1k / P +51.6k，平值价格ATM: C $4.54 / P $3.77 ｜ ATM IV 9.7%，净 delta 敞口 561k shares
Top ΔOI: P 712 +9,505 ｜ P 707 +8,827 ｜ C 749 +7,496
仓位参考: Max Pain 725 ｜ Call Wall 745（+0.8%，弱）（OI 64.6k） ｜ Put Wall 730（-1.2%，弱）（OI 29.4k）
量化解读： 存量两侧均衡｜ATM IV 9.7%｜历史 Rank 48%（近端代理）｜IV/RV 0.43×（近似）｜净 delta 敞口 正 561,277 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/SPY_morning.json