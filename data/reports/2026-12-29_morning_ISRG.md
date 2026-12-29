# 期权晨报 2026-12-29（快照 10:21 ET）

📊 市场环境

SPY $737.48 ｜ QQQ $678.34
VIX 15.54 ↑0.7%（5D -8.6%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 51.4（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## ISRG---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
ISRG  昨收 436.40 → 今开 435.10（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 438.00 ｜ 低 433.99

Options: P/C成交量 0.93 | OI比 0.92 | ATM IV 35.0% | Skew -11.7pp | Term 1.34 | ExpMove ±2.4%（近端） | Rank 28%
量化视角： IV 中性（Rank 28%）｜期限结构正常偏陡（Term 1.34）｜Put 保护异常便宜（Skew -11.7pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.93×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.92×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（2D）±2.4% ｜ 01-08（10D）±3.8% ｜ 01-15（17D）±7.9% ｜ 01-22（24D）±9.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 285 / LOW 151 / INVALID 34
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 425（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-31  C N/A / P N/A ｜ Activity N/A ｜ 2D
01-08  C N/A / P N/A ｜ Activity N/A ｜ 10D
01-15  C N/A / P N/A ｜ Activity N/A ｜ 17D
01-22  C N/A / P N/A ｜ Activity N/A ｜ 24D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 2 个交易日；ΔOI 是 3 天累计值而非日环比，不出数

📆 12-31 Forward Structure
存量OI: C 1.5k / P 1.3k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $7.27 / P $3.00 ｜ ATM IV 35.0%
仓位参考: Max Pain 425 ｜ Call Wall 450（+3.2%，弱）（OI 0.2k） ｜ Put Wall 400（-8.3%）（OI 0.3k）
量化解读： 存量两侧均衡｜ATM IV 35.0%｜历史 Rank 28%（近端代理）｜IV/RV 1.36×（近似）｜期限正常（远月高于近端）

01-08（Activity LOW）仓位参考: Max Pain 420 ｜ Call Wall 445（+2.1%，弱）（OI 90） ｜ Put Wall 422.5（-3.1%，弱）（OI 24）

01-15（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 430（-1.4%，弱）（OI 0.7k） ｜ Put Wall 395（-9.4%，弱）（OI 2.0k）

01-22（Activity LOW）仓位参考: Max Pain 440 ｜ Call Wall 440（+0.9%，弱）（OI 0.2k） ｜ Put Wall 440（+0.9%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/ISRG_morning.json