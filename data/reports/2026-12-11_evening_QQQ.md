# 期权晚报 2026-12-11（快照 21:00 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-12 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-14 650C ΔOI +3,418（距现价 +1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-17 515P ΔOI +8,111 占该期限总 OI 14.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 633.65 → 收盘 640.57（+1.1%） ｜ 今日高 645.27 ｜ 低 631.67 ｜ 昨收 632.60 → 收盘 640.57（+1.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.27 | OI比 1.71 | ATM IV 22.1% | Skew 4.6pp | Term 1.26 | ExpMove ±1.6%（近端） | Rank 64%
量化视角： IV 中性（Rank 64%）｜期限结构正常偏陡（Term 1.26）｜保护溢价中性（Skew 4.6pp）｜当日成交偏 Put（P/C量 1.27）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.27×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.71×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 18% ｜ P/C OI(近端) 56%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 18%）｜近端持仓结构中性（P/C OI 分位 56%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-14（3D）±1.6% ｜ 12-15（4D）±2.3% ｜ 12-16（5D）±2.8% ｜ 12-17（6D）±3.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -544,436,746 | GEX Change vs 上次快照 158,123,430 | Flip: Primary Flip: 657.38（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 2889 / LOW 471 / INVALID 2078
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 657.38（全链重定价，覆盖 100%）
最近结构参考: Flip 657（现价低于该位 2.6%）
量化视角： 负 Gamma（5.44亿，历史分位偏负区，比 82% 的交易日更负）｜负 Gamma 缓解（+1.58亿）｜现价位于 Flip 下方 2.56%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 646（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 657（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 650.0C — Vol 16,640 | 最新价 $6.99 | OI 27920→38890 (ΔOI +10970张) | ΔOI/Volume 65.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10970张（+39.3% vs前日OI），连续性待观察（方向未知）
12-18 670.0C — Vol 15,648 | 最新价 $1.34 | OI 38870→49512 (ΔOI +10642张) | ΔOI/Volume 68.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10642张（+27.4% vs前日OI），连续性待观察（方向未知）
01-08 650.0C — Vol 352 | 最新价 $15.55 | OI 373→8956 (ΔOI +8583张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8583张（+2301.1% vs前日OI），连续性待观察（方向未知）
01-08 620.0P — Vol 1,064 | 最新价 $11.87 | OI 628→8954 (ΔOI +8326张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8326张（+1325.8% vs前日OI），连续性待观察（方向未知）
12-17 515.0P — Vol 0 | 最新价 $0.16 | OI 3→8114 (ΔOI +8111张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8111张（+270366.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 46,632 张（Put 16,437 / Call 30,195），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $10M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-14  C +24.3k / P +49.1k ｜ Activity HIGH ｜ 3D
12-15  C +23.6k / P +9.0k ｜ Activity HIGH ｜ 4D
12-16  C +6.9k / P +6.7k ｜ Activity HIGH ｜ 5D
12-17  C +9.0k / P +17.1k ｜ Activity HIGH ｜ 6D

📆 12-14 Forward Structure
存量OI: C 63.9k / P 109.3k，今日变化ΔOI: C +24.3k / P +49.1k，平值价格ATM: C $5.31 / P $4.91 ｜ ATM IV 22.1%，净 delta 敞口 297k shares
Top ΔOI: C 650 +3,418
仓位参考: Max Pain 646 ｜ Call Wall 650（+1.5%，弱）（OI 4.4k） ｜ Put Wall 640（-0.1%，弱）（OI 1.9k）
量化解读： 存量 Put 重｜ATM IV 22.1%｜历史 Rank 64%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 297,055 股

📆 12-15 Forward Structure
存量OI: C 45.4k / P 43.1k，今日变化ΔOI: C +23.6k / P +9.0k，平值价格ATM: C $7.48 / P $6.98 ｜ ATM IV 26.8%，净 delta 敞口 277k shares
Top ΔOI: C 655 +6,192 ｜ C 660 +4,459 ｜ C 670 +4,109
仓位参考: Max Pain 650 ｜ Call Wall 655（+2.3%，弱）（OI 6.4k）
量化解读： 存量两侧均衡｜ATM IV 26.8%｜历史 Rank 64%（近端代理）｜IV/RV 0.66×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 276,532 股

📆 12-16 Forward Structure
存量OI: C 24.3k / P 32.1k，今日变化ΔOI: C +6.9k / P +6.7k，平值价格ATM: C $8.94 / P $8.69 ｜ ATM IV 28.6%，净 delta 敞口 18k shares
Top ΔOI: P 590 +1,576 ｜ P 595 +951 ｜ C 667 +826
仓位参考: Max Pain 650 ｜ Call Wall 650（+1.5%，弱）（OI 0.9k） ｜ Put Wall 640（-0.1%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 28.6%｜历史 Rank 64%（近端代理）｜IV/RV 0.71×（近似）｜净 delta 敞口 正 18,048 股

📆 12-17 Forward Structure
存量OI: C 22.2k / P 32.1k，今日变化ΔOI: C +9.0k / P +17.1k，平值价格ATM: C $9.98 / P $9.53 ｜ ATM IV 30.0%，净 delta 敞口 168k shares
Top ΔOI: P 515 +8,111 ｜ C 642 +2,593 ｜ P 590 +1,768
仓位参考: Max Pain 643 ｜ Call Wall 642（+0.2%）（OI 2.7k）
量化解读： 存量 Put 重｜ATM IV 30.0%｜历史 Rank 64%（近端代理）｜IV/RV 0.74×（近似）｜净 delta 敞口 正 168,205 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/QQQ_evening.json