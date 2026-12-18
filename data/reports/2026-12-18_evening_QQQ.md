# 期权晚报 2026-12-18（快照 16:41 ET）

📊 市场环境

SPY $727.39 ｜ QQQ $677.90
VIX 17.39 ↓14.7%（5D -25.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-21 670C ΔOI +7,680（距现价 -1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 656.1）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 664.88 → 收盘 677.90（+2.0%） ｜ 今日高 677.90 ｜ 低 663.34 ｜ 昨收 667.39 → 收盘 677.90（+1.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.89 | OI比 0.88 | ATM IV 22.0% | Skew 1.1pp | Term 0.90 | ExpMove ±0.9%（近端） | Rank 63%
量化视角： IV 中性（Rank 63%）｜期限结构正常（Term 0.90）｜保护溢价薄（Skew 1.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.89×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.88×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 97% ｜ P/C OI(近端) 2%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 97%）｜近端持仓极端 Call 重（P/C OI 分位 2%，历史极低区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-21（3D）±0.9% ｜ 12-22（4D）±1.3% ｜ 12-23（5D）±1.5% ｜ 12-24（6D）±1.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 861,144,171 | GEX Change vs 上次快照 441,825,236 | Flip: Candidates 656.11 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 78%（带内） ｜ IV 有效性: VALID 2495 / LOW 518 / INVALID 2885
结构观察区: ≈656（全链重定价，覆盖 78%，CONDITIONAL）
最近结构参考: Flip 656（现价高于该位 3.3%）
量化视角： 正 Gamma（8.61亿，历史分位偏正区，比 97% 的交易日更正）｜正 Gamma 增强（+4.42亿）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 651（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 656（全链重定价，覆盖 78%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 650.0C — Vol 5,181 | 最新价 $28.21 | OI 15842→24845 (ΔOI +9003张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9003张（+56.8% vs前日OI），连续性待观察（方向未知）
01-15 620.0C — Vol 44 | 最新价 $52.50 | OI 4196→12364 (ΔOI +8168张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8168张（+194.7% vs前日OI），连续性待观察（方向未知）
12-21 500.0P — Vol 47 | 最新价 $0.01 | OI 6459→13813 (ΔOI +7354张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7354张（+113.9% vs前日OI），连续性待观察（方向未知）
12-31 625.0P — Vol 6,013 | 最新价 $2.75 | OI 36807→43224 (ΔOI +6417张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增6417张（+17.4% vs前日OI），值得跟踪（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 30,942 张（Put 13,771 / Call 17,171），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-21  C +30.7k / P +50.8k ｜ Activity HIGH ｜ 3D
12-22  C +4.1k / P +8.0k ｜ Activity HIGH ｜ 4D
12-23  C +6.9k / P +11.0k ｜ Activity HIGH ｜ 5D
12-24  C +20.9k / P +25.3k ｜ Activity HIGH ｜ 6D

📆 12-21 Forward Structure
存量OI: C 71.0k / P 158.2k，今日变化ΔOI: C +30.7k / P +50.8k，平值价格ATM: C $2.40 / P $3.69 ｜ ATM IV 11.0%，净 delta 敞口 1.8M shares
Top ΔOI: C 670 +7,680
仓位参考: Max Pain 650 ｜ Call Wall 670（-1.2%，弱）（OI 8.6k）
量化解读： 存量 Put 重｜ATM IV 11.0%｜历史 Rank 63%（近端代理）｜IV/RV 0.34×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 1,831,199 股

📆 12-22 Forward Structure
存量OI: C 37.8k / P 59.0k，今日变化ΔOI: C +4.1k / P +8.0k，平值价格ATM: C $3.68 / P $4.94 ｜ ATM IV 14.7%，净 delta 敞口 11k shares
Top ΔOI: P 655 +971 ｜ C 650 -886
仓位参考: Max Pain 649 ｜ Call Wall 660（-2.6%，弱）（OI 3.1k）
量化解读： 存量 Put 重｜ATM IV 14.7%｜历史 Rank 63%（近端代理）｜IV/RV 0.46×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 11,323 股

📆 12-23 Forward Structure
存量OI: C 35.2k / P 33.7k，今日变化ΔOI: C +6.9k / P +11.0k，平值价格ATM: C $4.61 / P $5.80 ｜ ATM IV 16.2%，净 delta 敞口 162k shares
Top ΔOI: P 640 +2,670 ｜ C 695 +1,395 ｜ C 676 +1,389
仓位参考: Max Pain 640 ｜ Call Wall 680（+0.3%，弱）（OI 4.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 16.2%｜历史 Rank 63%（近端代理）｜IV/RV 0.50×（近似）｜净 delta 敞口 正 161,877 股

📆 12-24 Forward Structure
存量OI: C 151.8k / P 191.5k，今日变化ΔOI: C +20.9k / P +25.3k，平值价格ATM: C $5.41 / P $6.26 ｜ ATM IV 16.6%，净 delta 敞口 475k shares
Top ΔOI: P 655 +8,902 ｜ C 685 +7,759
仓位参考: Max Pain 652 ｜ Call Wall 670（-1.2%，弱）（OI 11.6k）
量化解读： 存量 Put 重｜ATM IV 16.6%｜历史 Rank 63%（近端代理）｜IV/RV 0.52×（近似）｜净 delta 敞口 正 474,834 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/QQQ_evening.json