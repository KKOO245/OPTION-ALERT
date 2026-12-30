# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:03） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 152P ΔOI +15,320（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-04 160C ΔOI +2,658 占该期限总 OI 11.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 154.49 → 收盘 151.00（-2.3%） ｜ 今日高 155.24 ｜ 低 148.19 ｜ 昨收 154.50 → 收盘 151.00（-2.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.69 | OI比 0.61 | ATM IV 50.6% | Skew 3.2pp | Term 1.24 | ExpMove ±0.0%（近端） | Rank 32%
量化视角： IV 中性（Rank 32%）｜期限结构正常偏陡（Term 1.24）｜保护溢价中性（Skew 3.2pp）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.0% ｜ 01-04（5D）±3.1% ｜ 01-06（7D）±4.1% ｜ 01-08（9D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 39,063,669 | GEX Change vs 上次快照 -73,701,795 | Flip: Primary Flip: 147.78（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 516 / LOW 205 / INVALID 1665
结构观察区: Primary Flip 147.78（全链重定价，覆盖 93%）
Call Wall 160（弱结构｜现价低于该位 5.6%）
最近结构参考: Flip 148（现价高于该位 2.2%）
量化视角： 正 Gamma（3906万，无历史分位）｜正 Gamma 减弱（7370万）｜现价位于 Flip 上方 2.18%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 155（MaxPain，仅结算参考） / 160（Call Wall，弱结构）。
• Gamma 区域：切换参考 148（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 162.5C — Vol 23,090 | 最新价 $0.15 | OI 4652→34999 (ΔOI +30347张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增30347张（+652.3% vs前日OI），连续性待观察（方向未知）
12-31 165.0C — Vol 12,952 | 最新价 $0.07 | OI 8613→36825 (ΔOI +28212张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增28212张（+327.6% vs前日OI），连续性待观察（方向未知）
01-15 152.5C — Vol 1,109 | 最新价 $6.50 | OI 539→8312 (ΔOI +7773张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7773张（+1442.1% vs前日OI），连续性待观察（方向未知）
01-22 175.0C — Vol 1,020 | 最新价 $0.99 | OI 3492→9110 (ΔOI +5618张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5618张（+160.9% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 71,950 张（Put 0 / Call 71,950），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C -1.5k / P +20.4k ｜ Activity HIGH ｜ 1D
01-04  C +7.4k / P +3.2k ｜ Activity HIGH ｜ 5D
01-06  C +2.7k / P +1.1k ｜ Activity HIGH ｜ 7D
01-08  C +7.5k / P +2.1k ｜ Activity HIGH ｜ 9D

📆 12-31 Forward Structure
存量OI: C 189.6k / P 150.9k，今日变化ΔOI: C -1.5k / P +20.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 52.6%，净 delta 敞口 -2.4M shares
Top ΔOI: P 152 +15,320 ｜ C 162 +3,801 ｜ C 120 -3,712
仓位参考: Max Pain 152 ｜ Call Wall 165（+9.3%，弱）（OI 39.0k） ｜ Put Wall 152.5（+1.0%，弱）（OI 20.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 52.6%｜历史 Rank 32%（近端代理）｜IV/RV 1.98×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 2,359,500 股

📆 01-04 Forward Structure
存量OI: C 15.3k / P 7.4k，今日变化ΔOI: C +7.4k / P +3.2k，平值价格ATM: C $2.90 / P $1.74 ｜ ATM IV 32.3%，净 delta 敞口 -112k shares
Top ΔOI: C 160 +2,658 ｜ C 157 +1,206 ｜ C 162 +814
仓位参考: Max Pain 155 ｜ Call Wall 160（+6.0%）（OI 4.1k） ｜ Put Wall 155（+2.6%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 32.3%｜历史 Rank 32%（近端代理）｜IV/RV 1.22×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 111,807 股

📆 01-06 Forward Structure
存量OI: C 6.5k / P 3.0k，今日变化ΔOI: C +2.7k / P +1.1k，平值价格ATM: C $3.75 / P $2.50 ｜ ATM IV 37.3%，净 delta 敞口 -21k shares
Top ΔOI: C 160 +1,659 ｜ P 152 +529 ｜ C 165 +521
仓位参考: Max Pain 155 ｜ Call Wall 160（+6.0%）（OI 2.5k） ｜ Put Wall 155（+2.6%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 37.3%｜历史 Rank 32%（近端代理）｜IV/RV 1.41×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 21,433 股

📆 01-08 Forward Structure
存量OI: C 72.0k / P 46.4k，今日变化ΔOI: C +7.5k / P +2.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 91.8%，净 delta 敞口 17k shares
Top ΔOI: C 160 +1,463 ｜ P 150 +1,062 ｜ C 165 +779
仓位参考: Max Pain 145 ｜ Call Wall 160（+6.0%，弱）（OI 15.3k） ｜ Put Wall 145（-4.0%，弱）（OI 4.1k）
量化解读： 存量 Call 重｜ATM IV 91.8%｜历史 Rank 32%（近端代理）｜IV/RV 3.46×（近似）｜净 delta 敞口 正 16,544 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/SPCX_evening.json