# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $718.86 ｜ QQQ $668.65
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 78C ΔOI +8,645（距现价 +3.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-21 81C ΔOI +1,871 占该期限总 OI 27.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 77.26 → 今开 75.24（-2.6%） | 较昨收变动（含盘初走势） ｜ 今日高 76.34 ｜ 低 74.94

Options: P/C成交量 1.43 | OI比 0.85 | ATM IV 54.0% | Skew 3.7pp | Term 0.80 | ExpMove ±3.3%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价中性（Skew 3.7pp）｜⚠️ 重点观察：存量 Call 重（OI比 0.85）+ 当日成交偏 Put（P/C量 1.43）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.43×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.85×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-21（3D）±3.3% ｜ 12-23（5D）±4.9% ｜ 12-24（6D）±3.2% ｜ 12-28（10D）±6.5%
   ⇒ IV–VIX Spread: +34.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -102,831,239 | GEX Change vs 上次快照 -16,331,817 | Flip: Primary Flip: 78.18（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 84%（带内） ｜ IV 有效性: VALID 515 / LOW 265 / INVALID 536
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 78.18（全链重定价，覆盖 84%）
Put Wall 75（现价高于该位 0.8%）
最近结构参考: Put Wall 75（现价高于该位 0.8%）
量化视角： 负 Gamma（1.03亿，无历史分位）｜负 Gamma 加深（1633万）｜现价位于 Flip 下方 3.33%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall）；上方 78（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 78（全链重定价，覆盖 84%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 81.0C — Vol 10,350 | 最新价 $0.43 | OI 135→10217 (ΔOI +10082张) | ΔOI/Volume 97.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10082张（+7468.1% vs前日OI），连续性待观察（方向未知）
12-24 78.0C — Vol 10,104 | 最新价 $1.33 | OI 1828→10473 (ΔOI +8645张) | ΔOI/Volume 85.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8645张（+472.9% vs前日OI），连续性待观察（方向未知）
12-24 81.5C — Vol 5,061 | 最新价 $0.40 | OI 31→5089 (ΔOI +5058张) | ΔOI/Volume 99.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5058张（+16316.1% vs前日OI），连续性待观察（方向未知）
12-24 78.5C — Vol 5,055 | 最新价 $1.15 | OI 42→5065 (ΔOI +5023张) | ΔOI/Volume 99.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5023张（+11959.5% vs前日OI），连续性待观察（方向未知）
12-21 81.0C — Vol 2,004 | 最新价 $0.19 | OI 233→2104 (ΔOI +1871张) | ΔOI/Volume 93.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1871张（+803.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 30,679 张（Put 0 / Call 30,679），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 436.0k / P 369.2k，今日成交量: C 2.1k / P 3.0k，平值价格ATM: C $0.28 / P $0.66 ｜ ATM IV 54.0%，预期波动 ±1.2%，Max Pain 78
Top ΔOI: P 76 -4,910 ｜ P 82 -4,699 ｜ C 79 -2,354

📆 Forward Expiration Structure

12-21  C +1.2k / P +0.4k ｜ Activity HIGH ｜ 3D
12-23  C +99 / P +67 ｜ Activity MEDIUM △ ｜ 5D
12-24  C +29.5k / P +2.0k ｜ Activity HIGH ｜ 6D
12-28  C +0.1k / P +26 ｜ Activity MEDIUM △ ｜ 10D

📆 12-21 Forward Structure
存量OI: C 4.6k / P 2.1k，今日变化ΔOI: C +1.2k / P +0.4k，平值价格ATM: C $0.50 / P $2.00 ｜ ATM IV 28.9%，净 delta 敞口 -5k shares
Top ΔOI: C 81 +1,871 ｜ C 80 -798 ｜ P 72 +195
仓位参考: Max Pain 80 ｜ Call Wall 80（+5.9%，弱）（OI 0.9k） ｜ Put Wall 72（-4.7%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 28.9%｜历史 Rank 84%（近端代理）｜IV/RV 0.66×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 4,870 股

12-23（MEDIUM △）Top ΔOI: 79C +49 ｜ 76P +23
12-23（MEDIUM △）仓位参考: Max Pain 79 ｜ Call Wall 80（+5.9%，弱）（OI 88） ｜ Put Wall 80（+5.9%，弱）（OI 44）

📆 12-24 Forward Structure
存量OI: C 52.8k / P 10.4k，今日变化ΔOI: C +29.5k / P +2.0k，平值价格ATM: C $1.10 / P $1.34 ｜ ATM IV 39.5%，净 delta 敞口 353k shares
Top ΔOI: C 81 +10,082 ｜ C 78 +8,645 ｜ C 81 +5,058
仓位参考: Max Pain 78 ｜ Call Wall 78（+3.2%，弱）（OI 10.5k） ｜ Put Wall 80（+5.9%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 39.5%｜历史 Rank 84%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 352,551 股

12-28（MEDIUM △）Top ΔOI: 78C +44 ｜ 83C +23
12-28（MEDIUM △）仓位参考: Max Pain 76 ｜ Call Wall 80（+5.9%）（OI 86） ｜ Put Wall 74（-2.1%）（OI 17）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/GDX_morning.json