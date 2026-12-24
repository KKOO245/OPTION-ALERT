# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $739.52 ｜ QQQ $682.39
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.1（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 670P ΔOI +8,126（距现价 -1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-30 530P ΔOI +7,988 占该期限总 OI 10.5%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 677.26 → 今开 679.04（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 683.25 ｜ 低 678.54

Options: P/C成交量 0.41 | OI比 1.22 | ATM IV 19.5% | Skew 0.3pp | Term 0.88 | ExpMove ±0.8%（近端） | Rank 52%
量化视角： IV 中性（Rank 52%）｜期限结构倒挂（Term 0.88，近月 IV 高于远月）｜保护溢价薄（Skew 0.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.41×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.22×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 96% ｜ P/C OI(近端) 16%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 96%）｜近端持仓结构中性（P/C OI 分位 16%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-28（4D）±0.8% ｜ 12-29（5D）±1.1% ｜ 12-30（6D）±1.4% ｜ 12-31（7D）±1.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 746,996,805 | GEX Change vs 上次快照 230,105,865 | Flip: Primary Flip: 671.45（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 2318 / LOW 518 / INVALID 3078
结构观察区: Primary Flip 671.45（全链重定价，覆盖 93%）
Call Wall 700（弱结构｜现价低于该位 2.5%）
最近结构参考: Flip 671（现价高于该位 1.6%）
量化视角： 正 Gamma（7.47亿，历史分位偏正区，比 96% 的交易日更正）｜正 Gamma 增强（+2.30亿）｜现价位于 Flip 上方 1.62%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 671（MaxPain，仅结算参考）；上方 700（Call Wall，弱结构）。
• Gamma 区域：切换参考 671（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-28 670.0P — Vol 12,673 | 最新价 $1.04 | OI 1238→9364 (ΔOI +8126张) | ΔOI/Volume 64.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8126张（+656.4% vs前日OI），连续性待观察（方向未知）
12-30 530.0P — Vol 8,017 | 最新价 $0.01 | OI 26→8014 (ΔOI +7988张) | ΔOI/Volume 99.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7988张（+30723.1% vs前日OI），连续性待观察（方向未知）
12-24 680.0C — Vol 62,502 | 最新价 $0.99 | OI 10184→17968 (ΔOI +7784张) | ΔOI/Volume 12.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7784张（+76.4% vs前日OI），连续性待观察（方向未知）
01-06 690.0C — Vol 7,669 | 最新价 $3.24 | OI 0→7587 (ΔOI +7587张) | ΔOI/Volume 98.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7587张（前日OI缺失），连续性待观察（方向未知）
12-24 677.0P — Vol 19,510 | 最新价 $1.37 | OI 1078→7470 (ΔOI +6392张) | ΔOI/Volume 32.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6392张（+593.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 37,877 张（Put 22,506 / Call 15,371），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 266.9k / P 326.6k，今日成交量: C 649.5k / P 265.9k，平值价格ATM: C $1.44 / P $0.72 ｜ ATM IV 19.5%，预期波动 ±0.3%，Max Pain 671
Top ΔOI: C 680 +7,784 ｜ P 677 +6,392 ｜ C 676 +5,647

📆 Forward Expiration Structure

12-28  C +21.8k / P +40.6k ｜ Activity HIGH ｜ 4D
12-29  C +7.7k / P +9.0k ｜ Activity HIGH ｜ 5D
12-30  C +9.2k / P +16.3k ｜ Activity HIGH ｜ 6D
12-31  C +6.4k / P -2.4k ｜ Activity HIGH ｜ 7D

📆 12-28 Forward Structure
存量OI: C 68.6k / P 112.6k，今日变化ΔOI: C +21.8k / P +40.6k，平值价格ATM: C $3.20 / P $2.43 ｜ ATM IV 9.5%，净 delta 敞口 752k shares
Top ΔOI: P 670 +8,126 ｜ P 650 +4,911 ｜ C 690 +4,721
仓位参考: Max Pain 669 ｜ Call Wall 690（+1.1%，弱）（OI 6.7k） ｜ Put Wall 670（-1.8%，弱）（OI 9.4k）
量化解读： 存量 Put 重｜ATM IV 9.5%｜历史 Rank 52%（近端代理）｜IV/RV 0.30×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 751,873 股

📆 12-29 Forward Structure
存量OI: C 50.5k / P 68.4k，今日变化ΔOI: C +7.7k / P +9.0k，平值价格ATM: C $4.20 / P $3.42 ｜ ATM IV 11.5%，净 delta 敞口 308k shares
Top ΔOI: P 660 +2,215 ｜ C 685 +1,985 ｜ P 645 +1,780
仓位参考: Max Pain 665 ｜ Call Wall 670（-1.8%）（OI 18.3k） ｜ Put Wall 665（-2.5%）（OI 21.2k）
量化解读： 存量 Put 重｜ATM IV 11.5%｜历史 Rank 52%（近端代理）｜IV/RV 0.36×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 308,395 股

📆 12-30 Forward Structure
存量OI: C 34.5k / P 42.0k，今日变化ΔOI: C +9.2k / P +16.3k，平值价格ATM: C $4.99 / P $4.50 ｜ ATM IV 12.9%，净 delta 敞口 313k shares
Top ΔOI: C 675 +2,226 ｜ C 687 +1,806
仓位参考: Max Pain 667 ｜ Call Wall 695（+1.9%，弱）（OI 4.7k） ｜ Put Wall 662（-3.0%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 12.9%｜历史 Rank 52%（近端代理）｜IV/RV 0.41×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 312,850 股

📆 12-31 Forward Structure
存量OI: C 515.0k / P 604.4k，今日变化ΔOI: C +6.4k / P -2.4k，平值价格ATM: C $6.17 / P $4.98 ｜ ATM IV 14.3%，净 delta 敞口 203k shares
Top ΔOI: P 640 -3,626 ｜ C 680 -3,301
仓位参考: Max Pain 665 ｜ Call Wall 700（+2.6%，弱）（OI 26.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 14.3%｜历史 Rank 52%（近端代理）｜IV/RV 0.45×（近似）｜净 delta 敞口 正 202,760 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/QQQ_morning.json