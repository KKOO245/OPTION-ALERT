# 期权晨报 2026-12-11（快照 11:06 ET）

📊 市场环境

SPY $707.90 ｜ QQQ $640.57
VIX 24.00 ↓8.5%（5D +10.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 16:06） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-14 273C ΔOI +2,526（距现价 +2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-16 277C ΔOI +3,111 占该期限总 OI 13.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 264.13 → 今开 263.87（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 265.60 ｜ 低 262.33

Options: P/C成交量 1.22 | OI比 1.02 | ATM IV 31.9% | Skew 2.9pp | Term 0.70 | ExpMove ±1.4%（近端） | Rank 68%
量化视角： IV 中性（Rank 68%）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价中性（Skew 2.9pp）｜当日成交偏 Put（P/C量 1.22）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.22×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.02×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-14（3D）±1.4% ｜ 12-15（4D）±1.9% ｜ 12-16（5D）±2.1% ｜ 12-17（6D）±2.4%
   ⇒ IV–VIX Spread: +7.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,324,352,361 | GEX Change vs 上次快照 4,742,738 | Flip: Primary Flip: 278.45（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1208 / LOW 254 / INVALID 1748
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 278.45（全链重定价，覆盖 95%）
Put Wall 250（弱结构｜现价高于该位 6.1%）
最近结构参考: Flip 278（现价低于该位 4.7%）
量化视角： 负 Gamma（13.24亿，无历史分位）｜负 Gamma 缓解（+474万）｜现价位于 Flip 下方 4.71%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构）；上方 270（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 278（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 260.0P — Vol 38,051 | 最新价 $4.63 | OI 10933→45435 (ΔOI +34502张) | ΔOI/Volume 90.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增34502张（+315.6% vs前日OI），连续性待观察（方向未知）
01-15 250.0P — Vol 30,208 | 最新价 $3.44 | OI 125548→143271 (ΔOI +17723张) | ΔOI/Volume 58.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17723张（+14.1% vs前日OI），连续性待观察（方向未知）
12-18 257.0P — Vol 33,736 | 最新价 $2.10 | OI 42931→58173 (ΔOI +15242张) | ΔOI/Volume 45.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15242张（+35.5% vs前日OI），连续性待观察（方向未知）
12-18 258.0P — Vol 85,267 | 最新价 $2.39 | OI 37251→50120 (ΔOI +12869张) | ΔOI/Volume 15.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12869张（+34.5% vs前日OI），连续性待观察（方向未知）
01-15 230.0P — Vol 15,106 | 最新价 $1.18 | OI 22173→32813 (ΔOI +10640张) | ΔOI/Volume 70.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10640张（+48.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 90,976 张（Put 90,976 / Call 0），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $30M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 174.7k / P 178.2k，今日成交量: C 178.5k / P 217.9k，平值价格ATM: C $0.61 / P $0.39 ｜ ATM IV 31.9%，预期波动 ±0.4%，Max Pain 270
Top ΔOI: P 272 -9,518 ｜ P 262 +5,435 ｜ P 271 -3,924

📆 Forward Expiration Structure

12-14  C +14.0k / P +6.1k ｜ Activity HIGH ｜ 3D
12-15  C +2.5k / P +5.7k ｜ Activity HIGH ｜ 4D
12-16  C +5.8k / P +1.9k ｜ Activity HIGH ｜ 5D
12-17  C +1.2k / P +2.8k ｜ Activity HIGH ｜ 6D

📆 12-14 Forward Structure
存量OI: C 28.9k / P 20.2k，今日变化ΔOI: C +14.0k / P +6.1k，平值价格ATM: C $2.07 / P $1.64 ｜ ATM IV 18.6%，净 delta 敞口 331k shares
Top ΔOI: C 273 +2,526 ｜ C 274 +1,820 ｜ P 265 +1,817
仓位参考: Max Pain 268 ｜ Call Wall 275（+3.6%，弱）（OI 3.2k） ｜ Put Wall 265（-0.1%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 18.6%｜历史 Rank 68%（近端代理）｜IV/RV 0.77×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 330,573 股

📆 12-15 Forward Structure
存量OI: C 8.6k / P 22.9k，今日变化ΔOI: C +2.5k / P +5.7k，平值价格ATM: C $2.27 / P $2.88 ｜ ATM IV 19.2%，净 delta 敞口 -88k shares
Top ΔOI: P 254 +1,648 ｜ P 261 +1,060 ｜ P 253 +540
仓位参考: Max Pain 275 ｜ Call Wall 280（+5.5%，弱）（OI 0.8k） ｜ Put Wall 250（-5.8%）（OI 5.9k）
量化解读： 存量 Put 重｜ATM IV 19.2%｜历史 Rank 68%（近端代理）｜IV/RV 0.80×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 87,931 股

📆 12-16 Forward Structure
存量OI: C 8.4k / P 14.0k，今日变化ΔOI: C +5.8k / P +1.9k，平值价格ATM: C $2.51 / P $3.07 ｜ ATM IV 20.7%，净 delta 敞口 -8k shares
Top ΔOI: C 277 +3,111 ｜ C 270 +1,057 ｜ P 265 +551
仓位参考: Max Pain 272 ｜ Call Wall 277（+4.4%）（OI 3.2k） ｜ Put Wall 260（-2.0%）（OI 2.9k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 20.7%｜历史 Rank 68%（近端代理）｜IV/RV 0.86×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 8,288 股

📆 12-17 Forward Structure
存量OI: C 4.1k / P 11.3k，今日变化ΔOI: C +1.2k / P +2.8k，平值价格ATM: C $2.83 / P $3.48 ｜ ATM IV 21.9%，净 delta 敞口 -34k shares
Top ΔOI: P 260 +1,618 ｜ P 257 +262 ｜ P 240 +196
仓位参考: Max Pain 274 ｜ Call Wall 275（+3.6%）（OI 1.0k） ｜ Put Wall 260（-2.0%，弱）（OI 1.9k）
量化解读： 存量 Put 重｜ATM IV 21.9%｜历史 Rank 68%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 负 33,715 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/IWM_morning.json