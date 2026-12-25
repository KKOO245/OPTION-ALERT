# 期权晚报 2026-12-24（快照 21:01 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-24 01:04） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 140P ΔOI -1,066（距现价 -1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 142.40 → 收盘 141.76（-0.4%） ｜ 今日高 143.83 ｜ 低 140.67 ｜ 昨收 143.13 → 收盘 141.76（-1.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.48 | OI比 0.82 | ATM IV 41.1% | Skew 6.0pp | Term 1.17 | ExpMove ±4.0%（近端） | Rank 66%
量化视角： IV 中性（Rank 66%）｜期限结构正常偏陡（Term 1.17）｜保护溢价显著（Skew 6.0pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.82）+ 当日成交偏 Put（P/C量 1.48）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.48×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.82×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（7D）±4.0% ｜ 01-08（15D）±6.5% ｜ 01-15（22D）±8.6% ｜ 01-22（29D）±9.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 30,478,719 | GEX Change vs 上次快照 -23,867,863 | Flip: Primary Flip: 133.46（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 451 / LOW 360 / INVALID 148
结构观察区: Primary Flip 133.46（全链重定价，覆盖 100%）
最近结构参考: Flip 133（现价高于该位 6.2%）
量化视角： 正 Gamma（3048万，无历史分位）｜正 Gamma 减弱（2387万）｜现价位于 Flip 上方 6.22%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 140（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 550.0C — Vol 162 | 最新价 $6.30 | OI 0→16350 (ΔOI +16350张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增16350张（前日OI缺失），值得跟踪（方向未知）
01-15 330.0P — Vol 73 | 最新价 $4.30 | OI 0→11488 (ΔOI +11488张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增11488张（前日OI缺失），值得跟踪（方向未知）
01-15 480.0P — Vol 10 | 最新价 $50.80 | OI 0→9881 (ΔOI +9881张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增9881张（前日OI缺失），值得跟踪（方向未知）
01-15 530.0C — Vol 132 | 最新价 $9.44 | OI 0→8654 (ΔOI +8654张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增8654张（前日OI缺失），值得跟踪（方向未知）
01-15 500.0C — Vol 324 | 最新价 $17.05 | OI 0→8528 (ΔOI +8528张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增8528张（前日OI缺失），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 54,901 张（Put 21,369 / Call 33,532），跨 1 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C -1.1k / P -3.6k ｜ Activity HIGH ｜ 7D
01-08  C -0.7k / P -0.7k ｜ Activity HIGH ｜ 15D
01-15  C -48.7k / P -22.2k ｜ Activity MEDIUM △ ｜ 22D（新行权价 C 67.5k / P 75.1k）
01-22  C -87 / P -0.4k ｜ Activity MEDIUM △ ｜ 29D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-31 Forward Structure
存量OI: C 20.2k / P 16.6k，今日变化ΔOI: C -1.1k / P -3.6k，平值价格ATM: C $2.75 / P $2.95 ｜ ATM IV 41.1%，净 delta 敞口 78k shares
Top ΔOI: P 140 -1,066 ｜ C 150 -563
仓位参考: Max Pain 140 ｜ Call Wall 140（-1.2%，弱）（OI 3.3k） ｜ Put Wall 135（-4.8%，弱）（OI 4.2k）
量化解读： 存量 Call 重｜ATM IV 41.1%｜历史 Rank 66%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 78,138 股

📆 01-08 Forward Structure
存量OI: C 4.7k / P 17.9k，今日变化ΔOI: C -0.7k / P -0.7k，平值价格ATM: C $5.15 / P $4.00 ｜ ATM IV 41.8%，净 delta 敞口 9k shares
Top ΔOI: C 150 -314 ｜ P 139 -98 ｜ P 150 -96
仓位参考: Max Pain 139 ｜ Call Wall 143（+0.9%，弱）（OI 0.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 41.8%｜历史 Rank 66%（近端代理）｜IV/RV 0.56×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 9,356 股

01-15（MEDIUM △）Top ΔOI: 150C -40,772 ｜ 140P -20,962
01-15（MEDIUM △）仓位参考: Max Pain 155 ｜ Call Wall 141.67（-0.1%，弱）（OI 72.2k） ｜ Put Wall 150（+5.8%，弱）（OI 12.8k）

01-22（MEDIUM △）Top ΔOI: 140C +213 ｜ 150C -198
01-22（MEDIUM △）仓位参考: Max Pain 135 ｜ Call Wall 140（-1.2%）（OI 0.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/SOXX_evening.json