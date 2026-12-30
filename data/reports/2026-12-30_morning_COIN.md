# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $673.10
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 96.40 → 今开 97.69（+1.3%） | 较昨收变动（含盘初走势） ｜ 今日高 98.56 ｜ 低 95.10

Options: P/C成交量 0.05 | OI比 0.50 | ATM IV 70.6% | Skew 3.8pp | Term 0.98 | ExpMove ±3.2%（近端） | Rank 33%
量化视角： IV 中性（Rank 33%）｜期限结构正常（Term 0.98）｜保护溢价中性（Skew 3.8pp）｜存量 Call 偏重（OI比 0.50）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.05×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.50×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±3.2% ｜ 01-08（9D）±8.3% ｜ 01-15（16D）±11.6% ｜ 01-22（23D）±13.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 12,923,339 | GEX Change vs 上次快照 -1,886,151 | Flip: Primary Flip: 94.26（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 346 / LOW 181 / INVALID 281
结构观察区: Primary Flip 94.26（全链重定价，覆盖 99%）
最近结构参考: Flip 94（现价高于该位 1.9%）
量化视角： 正 Gamma（1292万，无历史分位）｜正 Gamma 减弱（189万）｜现价位于 Flip 上方 1.87%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 96（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 94（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 105.0C — Vol 5,693 | 最新价 $0.11 | OI 2417→6344 (ΔOI +3927张) | ΔOI/Volume 69.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3927张（+162.5% vs前日OI），连续性待观察（方向未知）
01-08 70.0P — Vol 1,156 | 最新价 $0.05 | OI 981→1576 (ΔOI +595张) | ΔOI/Volume 51.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增595张（+60.6% vs前日OI），连续性待观察（方向未知）
12-31 90.0P — Vol 1,621 | 最新价 $0.25 | OI 1503→2036 (ΔOI +533张) | ΔOI/Volume 32.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增533张（+35.5% vs前日OI），连续性待观察（方向未知）
12-31 88.0P — Vol 537 | 最新价 $0.13 | OI 697→1185 (ΔOI +488张) | ΔOI/Volume 90.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增488张（+70.0% vs前日OI），连续性待观察（方向未知）
01-29 80.0P — Vol 579 | 最新价 $1.93 | OI 1168→1576 (ΔOI +408张) | ΔOI/Volume 70.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增408张（+34.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,951 张（Put 2,024 / Call 3,927），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +0.3k / P +0.7k ｜ Activity MEDIUM △ ｜ 1D
01-08  C +1.4k / P +1.9k ｜ Activity MEDIUM △ ｜ 9D
01-15  C -93 / P +98 ｜ Activity MEDIUM △ ｜ 16D
01-22  C +0.1k / P -26 ｜ Activity MEDIUM △ ｜ 23D

📆 12-31 Forward Structure
存量OI: C 67.6k / P 34.0k，今日变化ΔOI: C +0.3k / P +0.7k，平值价格ATM: C $1.48 / P $1.58 ｜ ATM IV 70.6%，净 delta 敞口 79k shares
Top ΔOI: C 105 +3,927 ｜ P 110 -544
仓位参考: Max Pain 96 ｜ Call Wall 98（+2.1%，弱）（OI 8.9k） ｜ Put Wall 95（-1.1%，弱）（OI 6.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 70.6%｜历史 Rank 33%（近端代理）｜IV/RV 1.30×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 79,240 股

01-08（MEDIUM △）Top ΔOI: 95C +252
01-08（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 95（-1.1%）（OI 1.8k） ｜ Put Wall 90（-6.3%，弱）（OI 0.7k）

01-15（MEDIUM △）Top ΔOI: 140P -1,132 ｜ 96P +312
01-15（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 100（+4.1%，弱）（OI 4.1k） ｜ Put Wall 90（-6.3%，弱）（OI 4.7k）

01-22（MEDIUM △）Top ΔOI: 100C +71 ｜ 95P -42
01-22（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 105（+9.3%，弱）（OI 1.2k） ｜ Put Wall 90（-6.3%，弱）（OI 0.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/COIN_morning.json