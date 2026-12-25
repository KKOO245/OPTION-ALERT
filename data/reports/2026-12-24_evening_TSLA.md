# 期权晚报 2026-12-24（快照 21:01 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-25 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 405C ΔOI +1,410（距现价 +2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-04 250P ΔOI +8,001 占该期限总 OI 40.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 399.00 → 收盘 393.52（-1.4%） ｜ 今日高 399.41 ｜ 低 393.03 ｜ 昨收 394.02 → 收盘 393.52（-0.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.40 | OI比 0.57 | ATM IV 18.4% | Skew 0.9pp | Term 1.83 | ExpMove ±1.6%（近端） | Rank 20%
量化视角： IV 历史低位（Rank 20%，期权偏便宜）｜期限结构正常偏陡（Term 1.83）｜保护溢价薄（Skew 0.9pp）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.40×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±1.6% ｜ 12-30（6D）±2.7% ｜ 12-31（7D）±3.3% ｜ 01-04（11D）±4.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 90,693,475 | GEX Change vs 上次快照 -72,691,640 | Flip: Primary Flip: 375.75（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 993 / LOW 341 / INVALID 1158
结构观察区: Primary Flip 375.75（全链重定价，覆盖 100%）
最近结构参考: Flip 376（现价高于该位 4.7%）
量化视角： 正 Gamma（9069万，无历史分位）｜正 Gamma 减弱（7269万）｜现价位于 Flip 上方 4.73%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 388（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 376（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-04 250.0P — Vol 0 | 最新价 $0.06 | OI 0→8001 (ΔOI +8001张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增8001张（前日OI缺失），值得跟踪（方向未知）
01-15 150.0P — Vol 21 | 最新价 $0.01 | OI 14817→21666 (ΔOI +6849张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6849张（+46.2% vs前日OI），连续性待观察（方向未知）
01-15 195.0P — Vol 1,170 | 最新价 $0.03 | OI 3427→7028 (ΔOI +3601张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3601张（+105.1% vs前日OI），连续性待观察（方向未知）
12-31 400.0C — Vol 10,633 | 最新价 $3.65 | OI 8966→12389 (ΔOI +3423张) | ΔOI/Volume 32.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3423张（+38.2% vs前日OI），连续性待观察（方向未知）
12-31 402.5C — Vol 953 | 最新价 $2.85 | OI 806→3628 (ΔOI +2822张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2822张（+350.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,696 张（Put 18,451 / Call 6,245），跨 3 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-28  C +6.8k / P +3.7k ｜ Activity HIGH ｜ 4D
12-30  C +4.2k / P +6.9k ｜ Activity HIGH ｜ 6D
12-31  C +17.9k / P +3.4k ｜ Activity HIGH ｜ 7D
01-04  C +2.6k / P +11.9k ｜ Activity HIGH ｜ 11D

📆 12-28 Forward Structure
存量OI: C 23.3k / P 13.2k，今日变化ΔOI: C +6.8k / P +3.7k，平值价格ATM: C $3.56 / P $2.63 ｜ ATM IV 18.4%，净 delta 敞口 52k shares
Top ΔOI: C 405 +1,410 ｜ C 402 +920 ｜ P 385 +691
仓位参考: Max Pain 388 ｜ Call Wall 400（+1.6%，弱）（OI 2.8k） ｜ Put Wall 385（-2.2%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 18.4%｜历史 Rank 20%（近端代理）｜IV/RV 0.36×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 52,132 股

📆 12-30 Forward Structure
存量OI: C 15.6k / P 10.4k，今日变化ΔOI: C +4.2k / P +6.9k，平值价格ATM: C $5.75 / P $5.05 ｜ ATM IV 26.7%，净 delta 敞口 -153k shares
Top ΔOI: P 400 +2,575
仓位参考: Max Pain 398 ｜ Call Wall 397.5（+1.0%）（OI 5.3k） ｜ Put Wall 400（+1.6%）（OI 2.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 26.7%｜历史 Rank 20%（近端代理）｜IV/RV 0.52×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 152,743 股

📆 12-31 Forward Structure
存量OI: C 119.8k / P 96.0k，今日变化ΔOI: C +17.9k / P +3.4k，平值价格ATM: C $6.97 / P $5.85 ｜ ATM IV 28.9%，净 delta 敞口 564k shares
Top ΔOI: C 400 +3,423 ｜ C 402 +2,822 ｜ C 395 +2,644
仓位参考: Max Pain 380 ｜ Call Wall 400（+1.6%，弱）（OI 12.4k） ｜ Put Wall 390（-0.9%，弱）（OI 5.1k）
量化解读： 存量 Call 重｜ATM IV 28.9%｜历史 Rank 20%（近端代理）｜IV/RV 0.57×（近似）｜净 delta 敞口 正 564,396 股

📆 01-04 Forward Structure
存量OI: C 6.0k / P 14.0k，今日变化ΔOI: C +2.6k / P +11.9k，平值价格ATM: C $8.85 / P $6.96 ｜ ATM IV 29.6%，净 delta 敞口 66k shares
仓位参考: Max Pain 385 ｜ Call Wall 390（-0.9%）（OI 1.3k）
量化解读： 存量 Put 重｜ATM IV 29.6%｜历史 Rank 20%（近端代理）｜IV/RV 0.58×（近似）｜净 delta 敞口 正 65,926 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/TSLA_evening.json