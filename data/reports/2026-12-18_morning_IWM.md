# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $726.59 ｜ QQQ $675.54
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-21 270C ΔOI +2,349（距现价 +1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 264.92 → 今开 264.36（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 266.61 ｜ 低 263.77

Options: P/C成交量 0.60 | OI比 1.98 | ATM IV 24.2% | Skew 1.1pp | Term 0.73 | ExpMove ±1.0%（近端） | Rank 37%
量化视角： IV 中性（Rank 37%）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价薄（Skew 1.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.60×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.98×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-21（3D）±1.0% ｜ 12-22（4D）±1.3% ｜ 12-23（5D）±1.5% ｜ 12-24（6D）±1.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -900,534,582 | GEX Change vs 上次快照 203,894,379 | Flip: Primary Flip: 270.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 86%（带内） ｜ IV 有效性: VALID 1185 / LOW 247 / INVALID 2054
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.67（全链重定价，覆盖 86%）
Put Wall 250（弱结构｜现价高于该位 6.3%）
最近结构参考: Flip 271（现价低于该位 1.8%）
量化视角： 负 Gamma（9.01亿，无历史分位）｜负 Gamma 缓解（+2.04亿）｜现价位于 Flip 下方 1.84%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构）；上方 267（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 86%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 252.0P — Vol 25,355 | 最新价 $1.91 | OI 8057→29412 (ΔOI +21355张) | ΔOI/Volume 84.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21355张（+265.1% vs前日OI），连续性待观察（方向未知）
01-15 249.0P — Vol 72,960 | 最新价 $1.61 | OI 10430→30785 (ΔOI +20355张) | ΔOI/Volume 27.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20355张（+195.2% vs前日OI），连续性待观察（方向未知）
01-15 251.0P — Vol 20,151 | 最新价 $1.79 | OI 3802→20586 (ΔOI +16784张) | ΔOI/Volume 83.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16784张（+441.4% vs前日OI），连续性待观察（方向未知）
12-24 259.0P — Vol 10,948 | 最新价 $0.88 | OI 646→11068 (ΔOI +10422张) | ΔOI/Volume 95.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10422张（+1613.3% vs前日OI），连续性待观察（方向未知）
12-24 249.0P — Vol 10,737 | 最新价 $0.15 | OI 4457→14790 (ΔOI +10333张) | ΔOI/Volume 96.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10333张（+231.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 79,249 张（Put 79,249 / Call 0），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $10M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 1082.7k / P 2146.2k，今日成交量: C 146.8k / P 88.6k，平值价格ATM: C $0.59 / P $0.81 ｜ ATM IV 24.2%，预期波动 ±0.5%，Max Pain 267
Top ΔOI: P 263 -15,795 ｜ P 262 -11,949 ｜ P 265 -11,304

📆 Forward Expiration Structure

12-21  C +5.3k / P +4.8k ｜ Activity HIGH ｜ 3D
12-22  C +1.0k / P -1.9k ｜ Activity HIGH ｜ 4D
12-23  C +2.8k / P +0.9k ｜ Activity HIGH ｜ 5D
12-24  C +3.0k / P +11.5k ｜ Activity HIGH ｜ 6D

📆 12-21 Forward Structure
存量OI: C 16.3k / P 27.1k，今日变化ΔOI: C +5.3k / P +4.8k，平值价格ATM: C $1.16 / P $1.38 ｜ ATM IV 12.8%，净 delta 敞口 32k shares
Top ΔOI: C 270 +2,349 ｜ P 264 +2,318 ｜ P 260 +944
仓位参考: Max Pain 263 ｜ Call Wall 270（+1.6%）（OI 2.9k） ｜ Put Wall 250（-5.9%）（OI 8.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 12.8%｜历史 Rank 37%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 32,403 股

📆 12-22 Forward Structure
存量OI: C 7.9k / P 9.5k，今日变化ΔOI: C +1.0k / P -1.9k，平值价格ATM: C $1.57 / P $1.79 ｜ ATM IV 14.3%，净 delta 敞口 11k shares
Top ΔOI: P 250 -1,369 ｜ P 255 -1,325 ｜ C 275 +374
仓位参考: Max Pain 262 ｜ Call Wall 275（+3.5%，弱）（OI 0.9k） ｜ Put Wall 250（-5.9%，弱）（OI 1.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 14.3%｜历史 Rank 37%（近端代理）｜IV/RV 0.68×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 10,563 股

📆 12-23 Forward Structure
存量OI: C 9.3k / P 8.5k，今日变化ΔOI: C +2.8k / P +0.9k，平值价格ATM: C $1.89 / P $2.06 ｜ ATM IV 15.2%，净 delta 敞口 85k shares
Top ΔOI: C 265 +1,485 ｜ C 274 +233 ｜ C 277 +200
仓位参考: Max Pain 260 ｜ Call Wall 265（-0.3%）（OI 1.8k） ｜ Put Wall 247.5（-6.8%，弱）（OI 0.5k）
量化解读： 存量两侧均衡｜ATM IV 15.2%｜历史 Rank 37%（近端代理）｜IV/RV 0.72×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 84,923 股

📆 12-24 Forward Structure
存量OI: C 59.0k / P 99.7k，今日变化ΔOI: C +3.0k / P +11.5k，平值价格ATM: C $2.10 / P $2.20 ｜ ATM IV 15.2%，净 delta 敞口 -99k shares
Top ΔOI: P 259 +10,422 ｜ P 249 +10,333 ｜ P 242 -6,048
仓位参考: Max Pain 262 ｜ Call Wall 291（+9.5%，弱）（OI 9.4k） ｜ Put Wall 249（-6.3%，弱）（OI 14.8k）
量化解读： 存量 Put 重｜ATM IV 15.2%｜历史 Rank 37%（近端代理）｜IV/RV 0.72×（近似）｜净 delta 敞口 负 98,692 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/IWM_morning.json