# 备赛文档与留档说明

> 更新日期：2026-07-19  
> Cursor 规则：`.cursor/rules/feishu-ai-docs-archive.mdc`（始终生效）、`feishu-ai-docs-format.mdc`（编辑 docs 时生效）

## 原则

讨论中形成的分析、表格、术语、选型与方案要点，一律写入本目录，不以聊天记录为唯一存档。

## 目录结构

| 目录 | 用途 |
|------|------|
| [match-msg/](./match-msg/) | 赛道总览、全量命题表、术语释义 |
| [leo/](./leo/) | **当前主攻**：利欧水泵 PHM 开题与技术方案 |
| [report/](./report/) | **海选提交包**：开题粘贴稿、主方案 PDF、L1/L2 对照、增量材料 |
| `../../backup/`（仓库根下） | 他题方案归档（希沃/乐道/天鹅等到家等），备查不默认迭代 |

## 当前文档

### match-msg · 赛题总览

| 文件 | 内容 |
|------|------|
| [match-msg/pre-match.md](./match-msg/pre-match.md) | 六大赛道侧重、学生友好命题备选、冲刺短名单 |
| [match-msg/challenge-tables.md](./match-msg/challenge-tables.md) | 全量命题分赛道表格 |
| [match-msg/glossary.md](./match-msg/glossary.md) | 赛道表内专业名词释义 |

### leo · 利欧（主攻）

| 文件 | 内容 |
|------|------|
| [leo/leo-challenge-brief.md](./leo/leo-challenge-brief.md) | 利欧命题页原文要点 + 外部 PHM/竞品/痛点素材 + 存疑（开题用） |
| [leo/open-proposal-leo.md](./leo/open-proposal-leo.md) | 利欧开题报告 Part1/Part2 可粘贴稿（**已对齐 LEO.pdf**） |
| [leo/tech-plan-leo.md](./leo/tech-plan-leo.md) | 利欧 PHM 技术方案（**主方向=LEO.pdf**；含 L1/L2 分层） |
| [leo/architecture-leo.md](./leo/architecture-leo.md) | 利欧 PHM 架构分析（边缘云·UHS·飞书五阶段） |
| [leo/LEO.pdf](./leo/LEO.pdf) | **主方向设计方案 PDF**（加分附件主交） |
| [leo/leo-supplement-materials.md](./leo/leo-supplement-materials.md) | 加分附件：交 LEO.pdf + L1/L2 对照 |

### report · 海选提交包

| 文件 | 内容 |
|------|------|
| [report/00-README.md](./report/00-README.md) | 提交清单索引 |
| [report/01-open-proposal.md](./report/01-open-proposal.md) | 开题 Part1/Part2（表单粘贴） |
| [report/02-main-plan-LEO.pdf](./report/02-main-plan-LEO.pdf) | 主方案 PDF（附件主交） |
| [report/目标架构与备赛Demo对照说明.md](./report/目标架构与备赛Demo对照说明.md) / [pdf](./report/目标架构与备赛Demo对照说明.pdf) | L1/L2 对照（评审用 PDF 已导出） |
| [report/04-incremental.md](./report/04-incremental.md) / [增量材料.pdf](./report/增量材料.pdf) | 增量：解释卡·UHS·SpeakState·飞书（评审用 PDF） |
| [report/05-links-and-checklist.md](./report/05-links-and-checklist.md) | 链接栏与自检 |

### 归档备查（backup）

他题详案与比选已迁至仓库根目录 [`backup/`](../../backup/)，例如：`topic-candidates-six.md`、`topic-compare-leo-seewo-tianer.md`、`tech-plan-seewo.md`、`tech-plan-tianer.md`、`tech-plan-ledao.md`、希沃/渝欧/招投标相关文档等。

## 后续讨论建议落盘到

- 开题正文迭代 → `leo/open-proposal-leo.md`（对齐 LEO.pdf）
- 技术方案/Demo 计划 → `leo/tech-plan-leo.md`（L1=PDF，L2=Demo）
- 架构图 → `leo/architecture-leo.md`
- 加分附件 → 主交 `leo/LEO.pdf` + L1/L2 对照（见 `leo-supplement-materials.md`）
- **海选打包提交** → `docs/report/`（开题 + 主方案 + 对照 + 增量）
- 命题理解与外部调研 → `leo/leo-challenge-brief.md`
- 最终选题与理由 → `topic-decision.md`（可从 backup 中三方案比选抽「为何选利欧」落地）
- 会议或组队备忘 → `team-notes.md`
