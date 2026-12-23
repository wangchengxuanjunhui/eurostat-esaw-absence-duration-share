# 门禁核验 v0.2 — Eurostat ESAW 非致死事故缺勤时长

- 日期：2026-12-23
- 对象：`Manuscript_draft_v0.2.md`（回应 Gate B 的修订稿）
- 对照：`Manuscript_draft_v0.1.md`（保留）

| 检查 | 命令 | 结果 |
|---|---|---|
| 数字、措辞与引文断言 | `python check_numbers_v02.py` | FAILS 0；摘要 200 词（≤200）；引文首现顺序 1–15；15 条文献齐全；Industrial Health 本刊自引 3 条；v0.2 断言覆盖 bootstrap 全部区间、国家级汇总、年龄/性别标准化、EU27 与年等权基准、b 旗标敏感性、Table S1 状态数、PC 单位与禁用词 |
| 中文写作规范 | `python _ops/scripts/writing_check.py Manuscript_draft_v0.2.md` | 通过：字数 39077，引号 0、破折号 0、分号 0、省略号 0、AI 腔词无 |
| 投稿机械门禁 | `python ~/.dsh/skills/submission-gate/scripts/gate_text.py Manuscript_draft_v0.2.md` | FAIL 0 / WARN 0（可交付；口径清单 9 条人工核对通过：2024 n=19、285/271/287 子样本、Table 4C 七段、Table 4D 各配对 n、图 3/图 4 n=19） |
| 写作门禁 | `python ~/.dsh/tools/writing-gate/writing-gate.py Manuscript_draft_v0.2.md` | PASS_WITH_WARN；AI 率 63.0 low（警告阈值 60 略高）；0 AI 腔命中；1 处防御性提示（局限段合法边界表述，人工复核保留） |

## 备注

- 本轮只出 v0.2 稿件与校验脚本，未改 Table S1、图件、数据与投稿锁。
- 下一步：STROBE v0.2、公开仓库更新至 v0.2、v0.2_submission 与 IH 排版、门 A 目检后投稿。
