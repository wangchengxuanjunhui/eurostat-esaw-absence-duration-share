# 阶段 2 · 数据字典：Eurostat ESAW 非致死事故缺勤时长时间面板（2008–2024）

> 2026-12-23 ｜ round-007 候选 1 ｜ 离线构建自阶段 1 缓存 `../阶段1-Eurostat缺勤时长/_cache/hsw_mi02_NR_T.json`、`hsw_mi01_DGE4_TOTAL_RTSINC.json`，以及本目录 `_cache/hsw_mi02_NR_sex_MF.json`、`_cache/hsw_mi02_NR_age5.json`（均为只读 Eurostat dissemination API 原始响应）
> 脚本：`build_absence_panel.py` → `absence_duration_panel.csv`、`results_stage2.json`

## 1. 数据来源与口径

- 主数据集：Eurostat ESAW `hsw_mi02`，标题 "Accidents at work by days lost, sex and age (NACE Rev. 2 activity A, C-N)"，DOI 10.2908/HSW_MI02，官方更新时间 2026-09-25。
- 筛选：`unit=NR`，`nace_r2=A_C-N`（仅此一个口径，农业、工业与建筑业不含采矿、商业经济服务业），主查询 `age=TOTAL`、`sex=T`，`severity` 取七段时长 `D4-6`、`D7-13`、`D14-20`、`D21-M1`、`M1-3`、`M3-6`、`D_GE183_PI` 加 `D_GE4`、`FAT`、`TOTAL`、`NSP`、`UNK`，`geo` 保留两字母国家代码，`time` 为 2008–2024。
- `D_GE4`：非致死事故（事故后至少 4 个完整日历日缺勤）官方计数值。`FAT`：致死事故（事故后 1 年内死亡）。`NSP`：未指明，`UNK`：未知。
- `unit=PC` 在 2024 年每个类别均为 100（FR 的 UNK 为 0），不能用作份额，份额一律由 NR 计数自算。
- 配对变量：`hsw_mi01` 的 `D_GE4`、`RT_SINC`、`age=TOTAL`、`sex=T` 标准化发生率（官方按经济活动结构标准化，不是按年龄或性别），用于同国同年配对 Spearman。
- 分层取数：`sex=M/F`（`age=TOTAL`）与 `age=Y18-24/Y25-34/Y35-44/Y45-54/Y55-64`（`sex=T`），`severity` 取七段加 `D_GE4`、`FAT`，2008–2024。

## 2. 面板规模

- `absence_duration_panel.csv`：31 国 × 17 年（2008–2024）共 516 个有任一 severity NR 值的国家年，其中 485 个国年七段合计大于 0 且 `D_GE4` 有值，可算份额（`valid_share=1`）。其余 31 个国年七段全为 0，剔除（NO 11、DE 9、UK 5、HR 3、IS 3）。
- 覆盖国家：AT BE BG CH CY CZ DE DK EE EL ES FI FR HR HU IE IS IT LT LU LV MT NL NO PL PT RO SE SI SK UK。
- `results_stage2.json` 的 `results` 存主分析、门槛敏感性、2020 单列、分层初算与配对结果，`assertions` 存与阶段 1 的 11 项对账断言（全部通过）。

## 3. 字段说明（absence_duration_panel.csv）

| 字段 | 类型 | 说明 |
|---|---|---|
| geo | 字符 | 两字母国家代码 |
| year | 整数 | 年份，2008–2024 |
| total_n | 数值 | `TOTAL`（全部事故）NR 计数 |
| d_ge4_n | 数值 | `D_GE4` 非致死事故计数，官方定义至少 4 个完整日历日缺勤 |
| fat_n | 数值 | `FAT` 致死事故计数 |
| nsp_n | 数值 | `NSP` 未指明计数 |
| unk_n | 数值 | `UNK` 未知计数 |
| n_D4_6 等 7 个 | 数值 | 七个时长分段的 NR 计数，字段名把连字符换成下划线 |
| share_D4_6 等 7 个 | 数值 | 各段占七段合计的份额，七段合计为 0 时为空 |
| seg_sum | 数值 | 七段计数合计 |
| coverage_ratio | 数值 | `seg_sum / d_ge4_n`，七段合计为 0 或 `D_GE4` 缺失时为空 |
| long21_share | 数值 | 长期缺勤份额，`(D21-M1 + M1-3 + M3-6 + D_GE183_PI) / seg_sum`，即 21 天及以上 |
| long1m_share | 数值 | ≥1 个月份额，`(M1-3 + M3-6 + D_GE183_PI) / seg_sum` |
| valid_share | 0/1 | 七段合计大于 0 且 `D_GE4` 有值 |
| flag_b | 0/1 | 该国年任一 severity 单元格带 `b`（时间序列断点）旗标 |
| flag_u | 0/1 | 该国年任一 severity 单元格带 `u` 旗标 |
| main_90_ex2020 | 0/1 | 主样本：`valid_share=1`、`coverage_ratio≥0.90` 且年份不是 2020 |
| rate_rtsinc | 数值 | 同国同年 `hsw_mi01` `D_GE4` `RT_SINC` 标准化发生率，缺失为空 |

## 4. 缺失与旗标实测

- 516 国年中 485 国年有效。31 个剔除国年七段全为 0，其中 28 个国年 `NSP` 等于 `D_GE4`，3 个国年（NO 2020/2023/2024）以 `UNK` 代替 `NSP`。
- 国家年层面带 `b` 旗标的共 40 个国年，年份分布：2011 年 2、2013 年 1、2014 年 4、2017 年 2、2019 年 1、2020 年 28、2022 年 1、2023 年 1。2020 年 29 个有效国年中 28 个带 `b`。
- 覆盖比值 `seg_sum / D_GE4`：中位 0.9901，Q1 0.8606，Q3 1.0000，最小 0.0217，最大 1.0004，≥0.90 占 65.36%，>1.0 占 1.44%（最大 1.0004，属舍入误差）。
- 2024 年未达 0.90 的 10 国：LV、CZ、IS、SE、SK、CY、HU、LT、SI、EL。

## 5. 分层数据的口径

- `sex=M/F` 与 `age=五组` 的分层样本同样按每个分层自身的 `seg_sum / D_GE4 ≥ 0.90` 设门槛，份额分母为分层七段合计。
- 分层只作初算，不改变主样本定义。

## 6. 与阶段 1 的一致性

`build_absence_panel.py` 内置 11 项断言，把本面板复算的 485 有效国年、31 国、覆盖中位与分位、2024/2008 覆盖≥90% 中位、2024 国别两端、2008 与 2024 共同国家 15 国差值、2024 年 Spearman 与逐国中位对阶段 1 结果逐项比对，全部通过。逐国中位按阶段 1 自己的 `supplemental_absence.json` 复算为 −0.4246，阶段 1 简报与 PROGRESS 所写 −0.4206 系误取 PT 单国值，已在阶段 2 结果与 PROGRESS 更正。
