# 期权晨报 2026-12-01（快照 10:20 ET）

📊 市场环境

SPY $734.87 ｜ QQQ $662.20
VIX 20.39 ↓7.2%（5D -22.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.9（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-01

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 55.4 ｜ 前值 55.5　✅ 今日已公布
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 7.739 ｜ 前值 7.525　✅ 今日已公布
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-02（1D）ATM IV 57.2% vs 12-04 0.0%（差 +57.2pp），覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-02 140C ΔOI +2,786（距现价 +0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 137.92 → 今开 139.13（+0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 140.41 ｜ 低 138.26

Options: P/C成交量 0.38 | OI比 0.63 | ATM IV 57.2% | Skew 7.9pp | Term N/A | ExpMove ±2.7%（近端） | Rank 46%
量化视角： IV 中性（Rank 46%）｜保护溢价显著（Skew 7.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.38×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-02（1D）±2.7% ｜ 12-04（3D）±0.0% ｜ 12-07（6D）±5.1% ｜ 12-09（8D）±6.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 97,034,506 | GEX Change vs 上次快照 58,028,197 | Flip: Primary Flip: 131.49（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 769 / LOW 221 / INVALID 1004
结构观察区: Primary Flip 131.49（全链重定价，覆盖 99%）
Call Wall 150（弱结构｜现价低于该位 7.1%）
最近结构参考: Flip 131（现价高于该位 6.0%）
量化视角： 正 Gamma（9703万，无历史分位）｜正 Gamma 增强（+5803万）｜现价位于 Flip 上方 5.96%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 131（MaxPain，仅结算参考）；上方 150（Call Wall，弱结构）。
• Gamma 区域：切换参考 131（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 155.0C — Vol 40,321 | 最新价 $0.71 | OI 1784→40148 (ΔOI +38364张) | ΔOI/Volume 95.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增38364张（+2150.4% vs前日OI），连续性待观察（方向未知）
12-04 150.0C — Vol 36,452 | 最新价 $0.32 | OI 8601→35510 (ΔOI +26909张) | ΔOI/Volume 73.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增26909张（+312.9% vs前日OI），连续性待观察（方向未知）
12-04 152.5C — Vol 25,249 | 最新价 $0.18 | OI 1783→24177 (ΔOI +22394张) | ΔOI/Volume 88.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22394张（+1256.0% vs前日OI），连续性待观察（方向未知）
12-04 145.0C — Vol 10,304 | 最新价 $1.04 | OI 6463→12952 (ΔOI +6489张) | ΔOI/Volume 63.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6489张（+100.4% vs前日OI），连续性待观察（方向未知）
12-04 137.0C — Vol 9,078 | 最新价 $4.16 | OI 10942→16535 (ΔOI +5593张) | ΔOI/Volume 61.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5593张（+51.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 99,749 张（Put 0 / Call 99,749），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-02  C +16.3k / P +15.2k ｜ Activity HIGH ｜ 1D
12-04  C +60.0k / P +10.7k ｜ Activity HIGH ｜ 3D
12-07  C +4.8k / P +3.9k ｜ Activity HIGH ｜ 6D
12-09  C +1.5k / P +1.0k ｜ Activity HIGH ｜ 8D

📆 12-02 Forward Structure
存量OI: C 38.5k / P 24.4k，今日变化ΔOI: C +16.3k / P +15.2k，平值价格ATM: C $2.20 / P $1.60 ｜ ATM IV 57.2%，净 delta 敞口 429k shares
Top ΔOI: C 140 +2,786 ｜ C 145 +1,593
仓位参考: Max Pain 131 ｜ Call Wall 150（+7.7%，弱）（OI 4.7k） ｜ Put Wall 130（-6.7%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 57.2%｜历史 Rank 46%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 428,539 股

📆 12-04 Forward Structure
存量OI: C 202.3k / P 133.9k，今日变化ΔOI: C +60.0k / P +10.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 1.4M shares
Top ΔOI: C 150 +26,909 ｜ C 152 +22,394 ｜ C 160 -20,275
仓位参考: Max Pain 135 ｜ Call Wall 150（+7.7%，弱）（OI 35.5k） ｜ Put Wall 140（+0.5%，弱）（OI 11.7k）
量化解读： 存量 Call 重｜净 delta 敞口 正 1,398,216 股

📆 12-07 Forward Structure
存量OI: C 12.6k / P 6.3k，今日变化ΔOI: C +4.8k / P +3.9k，平值价格ATM: C $3.70 / P $3.43 ｜ ATM IV 49.1%，净 delta 敞口 138k shares
Top ΔOI: C 138 +700
仓位参考: Max Pain 131 ｜ Call Wall 145（+4.1%）（OI 4.4k） ｜ Put Wall 130（-6.7%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 49.1%｜历史 Rank 46%（近端代理）｜IV/RV 0.94×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 137,862 股

📆 12-09 Forward Structure
存量OI: C 5.0k / P 2.3k，今日变化ΔOI: C +1.5k / P +1.0k，平值价格ATM: C $4.50 / P $4.23 ｜ ATM IV 53.4%，净 delta 敞口 50k shares
Top ΔOI: C 135 +513 ｜ P 135 +200
仓位参考: Max Pain 127 ｜ Call Wall 146（+4.8%，弱）（OI 0.7k） ｜ Put Wall 135（-3.1%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 53.4%｜历史 Rank 46%（近端代理）｜IV/RV 1.02×（近似）｜净 delta 敞口 正 50,023 股

📅 事件差分（观察，非因果）: 12-02（1D）ATM IV 57.2% vs 12-04 0.0%（差 +57.2pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/SPCX_morning.json