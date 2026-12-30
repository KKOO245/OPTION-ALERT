# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $673.00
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
🟡 **近现价集中开仓**: 12-31 65C ΔOI +3,021（距现价 +1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 62.61 → 今开 64.28（+2.7%） | 较昨收变动（含盘初走势） ｜ 今日高 65.46 ｜ 低 62.99

Options: P/C成交量 0.34 | OI比 0.87 | ATM IV 93.4% | Skew 0.9pp | Term 0.94 | ExpMove ±4.4%（近端） | Rank 68%
量化视角： IV 中性（Rank 68%）｜期限结构正常（Term 0.94）｜保护溢价薄（Skew 0.9pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.34×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.87×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（1D）±4.4% ｜ 01-08（9D）±10.7% ｜ 01-15（16D）±15.0% ｜ 01-22（23D）±17.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 70,328,278 | GEX Change vs 上次快照 22,327,425 | Flip: Primary Flip: 60.57（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 402 / LOW 177 / INVALID 217
结构观察区: Primary Flip 60.57（全链重定价，覆盖 99%）
Call Wall 65（现价低于该位 1.2%）
最近结构参考: Call Wall 65（现价低于该位 1.2%）
量化视角： 正 Gamma（7033万，无历史分位）｜正 Gamma 增强（+2233万）｜现价位于 Flip 上方 6.05%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 61（MaxPain，仅结算参考）；上方 65（Call Wall）。
• Gamma 区域：切换参考 61（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 65.0C — Vol 12,588 | 最新价 $0.75 | OI 23970→26991 (ΔOI +3021张) | ΔOI/Volume 24.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3021张（+12.6% vs前日OI），连续性待观察（方向未知）
12-31 68.0C — Vol 4,461 | 最新价 $0.25 | OI 3491→6164 (ΔOI +2673张) | ΔOI/Volume 59.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2673张（+76.6% vs前日OI），连续性待观察（方向未知）
01-08 71.0C — Vol 1,764 | 最新价 $0.97 | OI 292→1878 (ΔOI +1586张) | ΔOI/Volume 89.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1586张（+543.1% vs前日OI），连续性待观察（方向未知）
01-29 80.0C — Vol 1,746 | 最新价 $1.60 | OI 588→2075 (ΔOI +1487张) | ΔOI/Volume 85.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1487张（+252.9% vs前日OI），连续性待观察（方向未知）
01-15 120.0C — Vol 1,393 | 最新价 $0.04 | OI 14019→15105 (ΔOI +1086张) | ΔOI/Volume 78.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1086张（+7.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 9,853 张（Put 0 / Call 9,853），跨 4 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C -3.1k / P +3.8k ｜ Activity HIGH ｜ 1D
01-08  C +4.4k / P +5.7k ｜ Activity HIGH ｜ 9D
01-15  C -1.8k / P +1.7k ｜ Activity HIGH ｜ 16D
01-22  C +0.3k / P +2.8k ｜ Activity MEDIUM △ ｜ 23D

📆 12-31 Forward Structure
存量OI: C 232.7k / P 202.5k，今日变化ΔOI: C -3.1k / P +3.8k，平值价格ATM: C $1.60 / P $1.20 ｜ ATM IV 93.4%，净 delta 敞口 -56k shares
Top ΔOI: C 65 +3,021 ｜ C 68 +2,673
仓位参考: Max Pain 61 ｜ Call Wall 65（+1.2%，弱）（OI 27.0k） ｜ Put Wall 58（-9.7%，弱）（OI 10.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 93.4%｜历史 Rank 68%（近端代理）｜IV/RV 1.41×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 56,103 股

📆 01-08 Forward Structure
存量OI: C 33.8k / P 72.7k，今日变化ΔOI: C +4.4k / P +5.7k，平值价格ATM: C $3.60 / P $3.30 ｜ ATM IV 85.3%，净 delta 敞口 101k shares
Top ΔOI: C 71 +1,586 ｜ C 64 +860
仓位参考: Max Pain 65 ｜ Call Wall 65（+1.2%）（OI 7.0k） ｜ Put Wall 60（-6.6%，弱）（OI 3.6k）
量化解读： 存量 Put 重｜ATM IV 85.3%｜历史 Rank 68%（近端代理）｜IV/RV 1.29×（近似）｜净 delta 敞口 正 101,472 股

📆 01-15 Forward Structure
存量OI: C 473.2k / P 263.9k，今日变化ΔOI: C -1.8k / P +1.7k，平值价格ATM: C $5.06 / P $4.60 ｜ ATM IV 88.3%，净 delta 敞口 50k shares
Top ΔOI: C 70 -2,188
仓位参考: Max Pain 67 ｜ Call Wall 65（+1.2%，弱）（OI 26.5k） ｜ Put Wall 60（-6.6%，弱）（OI 12.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 88.3%｜历史 Rank 68%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 50,064 股

01-22（MEDIUM △）Top ΔOI: 50P +776
01-22（MEDIUM △）仓位参考: Max Pain 70 ｜ Put Wall 60（-6.6%，弱）（OI 1.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/MSTR_morning.json