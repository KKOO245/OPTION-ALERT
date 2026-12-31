# 免费方向性流量代理研究报告

> 数据：本地 IAMBDCLASS 全链（SPY/QQQ/IWM，2008–2025）与 ThetaData 原始 EOD 报价（23 标的，2023-06~2026-12）
> 口径：日频报价位置代理（last 相对 bid/ask 位置）+ 成交量/OI/ΔOI×delta/IV 日变化/挂单尺寸失衡。
> 纪律：代理 ≠ 成交时 NBBO 主动方向；以下结果均为候选/观察级，未做 Episode 独立性与聚类置信区间，不构成信号。

## A. IAMBDCLASS 三只 ETF（2008–2025）

| 特征 | 分组 | split | n | 3日均值% | 跌≥2%命中% | 涨≥2%命中% | 相对全样本跌命中pp |
|---|---|---|---|---|---|---|---|
| net_flow_ratio | high | test | 925 | +0.18% | 13.3 | 16.5 | +0.2 |
| net_flow_ratio | high | train | 1273 | +0.18% | 14.8 | 17.0 | +1.7 |
| net_flow_ratio | low | test | 779 | +0.25% | 11.2 | 14.0 | -1.9 |
| net_flow_ratio | low | train | 1273 | +0.08% | 14.4 | 15.2 | +1.3 |
| put_call_vol_ratio | high | test | 507 | +0.11% | 15.0 | 17.4 | +1.9 |
| put_call_vol_ratio | high | train | 1273 | +0.17% | 11.4 | 14.2 | -1.7 |
| put_call_vol_ratio | low | test | 2405 | +0.08% | 12.7 | 11.6 | -0.4 |
| put_call_vol_ratio | low | train | 1273 | +0.05% | 14.7 | 14.5 | +1.6 |
| vol_oi_ratio | high | test | 3507 | +0.14% | 14.7 | 16.6 | +1.6 |
| vol_oi_ratio | high | train | 1273 | +0.25% | 14.3 | 19.9 | +1.2 |
| vol_oi_ratio | low | test | 484 | +0.15% | 7.2 | 8.9 | -5.9 |
| vol_oi_ratio | low | train | 1273 | +0.12% | 12.6 | 13.8 | -0.4 |
| delta_vol_imbalance | high | test | 2070 | +0.02% | 12.0 | 11.9 | -1.1 |
| delta_vol_imbalance | high | train | 1273 | +0.08% | 11.7 | 11.4 | -1.3 |
| delta_vol_imbalance | low | test | 1114 | +0.47% | 14.6 | 24.5 | +1.5 |
| delta_vol_imbalance | low | train | 1273 | +0.39% | 15.3 | 23.4 | +2.3 |
| put_call_oi_ratio | high | test | 1203 | +0.12% | 9.6 | 11.6 | -3.5 |
| put_call_oi_ratio | high | train | 1273 | +0.07% | 11.2 | 10.0 | -1.8 |
| put_call_oi_ratio | low | test | 841 | +0.13% | 17.4 | 20.1 | +4.3 |
| put_call_oi_ratio | low | train | 1273 | -0.00% | 21.4 | 21.4 | +8.3 |
| quote_size_imbalance | high | test | 1376 | +0.10% | 16.1 | 17.7 | +3.0 |
| quote_size_imbalance | high | train | 1273 | +0.04% | 15.2 | 17.0 | +2.1 |
| quote_size_imbalance | low | test | 299 | +0.33% | 12.4 | 18.4 | -0.7 |
| quote_size_imbalance | low | train | 1273 | +0.11% | 14.6 | 14.3 | +1.6 |
| put_iv_change_w | high | test | 1109 | +0.01% | 16.8 | 17.3 | +3.7 |
| put_iv_change_w | high | train | 1273 | +0.14% | 15.7 | 18.2 | +2.7 |
| put_iv_change_w | low | test | 2846 | +0.26% | 13.6 | 18.1 | +0.5 |
| put_iv_change_w | low | train | 1273 | +0.29% | 13.7 | 19.7 | +0.7 |
| call_iv_change_w | high | test | 979 | +0.22% | 15.4 | 19.9 | +2.3 |
| call_iv_change_w | high | train | 1273 | +0.24% | 15.3 | 19.9 | +2.3 |
| call_iv_change_w | low | test | 3026 | +0.17% | 13.6 | 16.4 | +0.5 |
| call_iv_change_w | low | train | 1273 | +0.02% | 14.8 | 15.7 | +1.8 |
| delta_doi_imbalance | high | test | 1576 | +0.17% | 15.2 | 18.6 | +2.1 |
| delta_doi_imbalance | high | train | 1273 | +0.16% | 17.4 | 21.4 | +4.4 |
| delta_doi_imbalance | low | test | 959 | +0.18% | 13.5 | 15.1 | +0.3 |
| delta_doi_imbalance | low | train | 1273 | +0.13% | 10.8 | 11.6 | -2.2 |

（test 全样本基率：跌≥2% 13.1% ｜ 涨≥2% 15.4% ｜ 3日均值 +0.17% ｜ n=6362）

## B. ThetaData 23 标的 EOD 报价（2023-06~2026-12）

| 特征 | 分组 | split | n | 3日均值% | 跌≥2%命中% | 涨≥2%命中% | 相对全样本跌命中pp |
|---|---|---|---|---|---|---|---|
| net_flow_ratio | high | test | 1593 | +0.12% | 28.8 | 30.3 | -3.0 |
| net_flow_ratio | high | train | 1653 | +0.78% | 30.6 | 34.0 | -0.1 |
| net_flow_ratio | low | test | 1301 | +0.48% | 31.1 | 33.2 | -0.7 |
| net_flow_ratio | low | train | 1425 | +0.94% | 29.9 | 35.1 | -0.8 |
| put_call_vol_ratio | high | test | 1656 | +0.73% | 33.9 | 36.9 | +2.1 |
| put_call_vol_ratio | high | train | 1426 | +1.00% | 28.0 | 36.3 | -2.7 |
| put_call_vol_ratio | low | test | 1411 | +0.31% | 28.3 | 26.5 | -3.5 |
| put_call_vol_ratio | low | train | 1607 | +0.82% | 32.4 | 33.9 | +1.8 |
| avg_trade_size | high | test | 1271 | +0.38% | 31.5 | 37.5 | -0.3 |
| avg_trade_size | high | train | 1426 | +1.34% | 27.2 | 35.8 | -3.4 |
| avg_trade_size | low | test | 3185 | +0.20% | 33.3 | 30.2 | +1.4 |
| avg_trade_size | low | train | 1501 | +0.32% | 33.9 | 32.6 | +3.3 |
| put_avg_trade_size | high | test | 1211 | +0.20% | 32.9 | 35.5 | +1.0 |
| put_avg_trade_size | high | train | 1425 | +0.94% | 28.5 | 33.3 | -2.2 |
| put_avg_trade_size | low | test | 2936 | +0.13% | 32.1 | 28.8 | +0.2 |
| put_avg_trade_size | low | train | 1607 | +0.17% | 34.4 | 32.1 | +3.8 |
| quote_size_imbalance | high | test | 1263 | +0.01% | 29.3 | 27.5 | -2.6 |
| quote_size_imbalance | high | train | 1425 | +0.73% | 30.5 | 33.5 | -0.2 |
| quote_size_imbalance | low | test | 1556 | +0.38% | 30.1 | 32.9 | -1.7 |
| quote_size_imbalance | low | train | 1425 | +0.75% | 31.0 | 33.8 | +0.4 |

（test 全样本基率：跌≥2% 31.8% ｜ 涨≥2% 33.0% ｜ 3日均值 +0.40% ｜ n=7071）

## 读表说明

- 每个特征按标的前半段样本定 20%/80% 分位阈值，`test` 为后半段样本外结果；`all` 为全样本参考。
- `high` = 特征高分组（≥80 分位），`low` = 低分组（≤20 分位）。
- 关注：`test` 中 high/low 的 `收益均值` 与 `跌≥2%命中率` 是否相对全样本基率稳定分化；若正负号与 train 一致且幅度合理才进入下一步 Episode 级检验。
- 样本为日频、3 日收益窗口重叠，命中率差异未做聚类校正，不能直接当统计显著结论。
