# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $673.11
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
🟡 **近现价集中开仓**: 12-31 695P ΔOI -6,714（距现价 +2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 674.72 → 今开 676.36（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 677.92 ｜ 低 674.95

Options: P/C成交量 0.82 | OI比 1.38 | ATM IV 17.8% | Skew 2.0pp | Term 1.03 | ExpMove ±0.9%（近端） | Rank 43%
量化视角： IV 中性（Rank 43%）｜期限结构正常（Term 1.03）｜保护溢价中性（Skew 2.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.82×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.38×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 85% ｜ P/C OI(近端) 27%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 85%）｜近端持仓结构中性（P/C OI 分位 27%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.9% ｜ 01-04（5D）±1.3% ｜ 01-05（6D）±1.5% ｜ 01-06（7D）±1.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 397,040,477 | GEX Change vs 上次快照 157,608,236 | Flip: Primary Flip: 671.34（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 2582 / LOW 586 / INVALID 2962
结构观察区: Primary Flip 671.34（全链重定价，覆盖 95%）
最近结构参考: Flip 671（现价高于该位 0.8%）
量化视角： 正 Gamma（3.97亿，历史分位偏正区，比 85% 的交易日更正）｜正 Gamma 增强（+1.58亿）｜现价位于 Flip 上方 0.77%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 675（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 671（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-30 600.0P — Vol 7,311 | 最新价 $0.01 | OI 317→6924 (ΔOI +6607张) | ΔOI/Volume 90.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6607张（+2084.2% vs前日OI），连续性待观察（方向未知）
12-30 610.0P — Vol 6,288 | 最新价 $0.01 | OI 505→6439 (ΔOI +5934张) | ΔOI/Volume 94.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5934张（+1175.0% vs前日OI），连续性待观察（方向未知）
01-29 675.0P — Vol 6,119 | 最新价 $13.85 | OI 1598→7117 (ΔOI +5519张) | ΔOI/Volume 90.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5519张（+345.4% vs前日OI），连续性待观察（方向未知）
01-29 650.0P — Vol 6,095 | 最新价 $6.72 | OI 3145→8529 (ΔOI +5384张) | ΔOI/Volume 88.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5384张（+171.2% vs前日OI），连续性待观察（方向未知）
12-30 678.0C — Vol 38,275 | 最新价 $0.84 | OI 625→5943 (ΔOI +5318张) | ΔOI/Volume 13.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5318张（+850.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 28,762 张（Put 23,444 / Call 5,318），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $11M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 103.2k / P 142.7k，今日成交量: C 402.9k / P 334.8k，平值价格ATM: C $1.55 / P $1.08 ｜ ATM IV 17.8%，预期波动 ±0.4%，Max Pain 675
Top ΔOI: P 600 +6,607 ｜ P 610 +5,934 ｜ C 678 +5,318

📆 Forward Expiration Structure

12-31  C +2.9k / P +7.7k ｜ Activity MEDIUM △ ｜ 1D
01-04  C +11.0k / P +7.6k ｜ Activity HIGH ｜ 5D
01-05  C +3.6k / P +8.8k ｜ Activity HIGH ｜ 6D
01-06  C +2.3k / P +3.4k ｜ Activity HIGH ｜ 7D

📆 12-31 Forward Structure
存量OI: C 552.6k / P 660.6k，今日变化ΔOI: C +2.9k / P +7.7k，平值价格ATM: C $3.30 / P $2.58 ｜ ATM IV 18.4%，净 delta 敞口 915k shares
Top ΔOI: P 695 -6,714 ｜ P 670 +3,155 ｜ C 700 -2,723
仓位参考: Max Pain 667 ｜ Call Wall 680（+0.5%，弱）（OI 23.1k）
量化解读： 存量 Put 重｜ATM IV 18.4%｜历史 Rank 43%（近端代理）｜IV/RV 0.64×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 915,470 股

📆 01-04 Forward Structure
存量OI: C 55.1k / P 76.6k，今日变化ΔOI: C +11.0k / P +7.6k，平值价格ATM: C $4.78 / P $3.88 ｜ ATM IV 13.2%，净 delta 敞口 142k shares
Top ΔOI: C 680 +2,402 ｜ C 688 +1,475 ｜ C 700 +1,308
仓位参考: Max Pain 675 ｜ Call Wall 688（+1.7%，弱）（OI 8.7k） ｜ Put Wall 660（-2.4%，弱）（OI 3.0k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 13.2%｜历史 Rank 43%（近端代理）｜IV/RV 0.46×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 141,897 股

📆 01-05 Forward Structure
存量OI: C 16.6k / P 23.9k，今日变化ΔOI: C +3.6k / P +8.8k，平值价格ATM: C $5.65 / P $4.68 ｜ ATM IV 14.4%，净 delta 敞口 -48k shares
Top ΔOI: P 670 +1,062 ｜ P 678 +804 ｜ C 682 +637
仓位参考: Max Pain 673 ｜ Call Wall 674（-0.4%，弱）（OI 1.7k） ｜ Put Wall 660（-2.4%）（OI 2.2k）
量化解读： 存量 Put 重｜ATM IV 14.4%｜历史 Rank 43%（近端代理）｜IV/RV 0.50×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 48,493 股

📆 01-06 Forward Structure
存量OI: C 24.2k / P 13.2k，今日变化ΔOI: C +2.3k / P +3.4k，平值价格ATM: C $6.37 / P $5.24 ｜ ATM IV 15.1%，净 delta 敞口 13k shares
Top ΔOI: P 655 +499 ｜ P 665 +339 ｜ P 625 +324
仓位参考: Max Pain 675 ｜ Call Wall 690（+2.0%，弱）（OI 7.6k） ｜ Put Wall 660（-2.4%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 15.1%｜历史 Rank 43%（近端代理）｜IV/RV 0.52×（近似）｜净 delta 敞口 正 13,483 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/QQQ_morning.json