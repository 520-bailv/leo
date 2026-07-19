# 利欧水泵 PHM · 备赛仓库

> 边缘–云协同感知 · UHS 健康评估 · SpeakState 统一对外 · 飞书运维闭环  
> [2026 AI 先锋未来人才大赛](https://activity.feishu.cn/future-talent#challenge) · [利欧命题：智慧预测与健康管理](https://activity.feishu.cn/future-talent?detail=lioujituan)

让每一台泵主动「说出」运行需求：边缘只上传特征，云端用 UHS + 机理故障谱给出可解释结论，经飞书自动落单协同。

## 方案要点

| 要点 | 说明 |
|------|------|
| 边缘–云协同 | 边缘滤波 / RMS / FFT，特征上云；不全量波形上云 |
| UHS 分场景 | 百分制健康分 + 场景动态权重 → 绿 / 黄 / 红 |
| 机理故障谱 | 不对中、汽蚀、轴承等假说 + 证据，非黑盒寿命天数 |
| SpeakState | 统一对外健康对象（泵态 / 等级 / 假说 / 工单号） |
| 飞书五阶段 | 落表 → 富化 → 通知/拉群 → 知识库决策卡 → 回填校准 |

**口径**：备赛 Demo 使用公开 / 合成数据；不承诺精确 RUL。对外叙事以 L1 目标架构（`LEO.pdf`）为准，可运行子集为 L2。

## 仓库地图

```
leo/
├── README.md                 ← 本文件
├── docs/                     ← 备赛文档与交件源稿
│   ├── match-msg/            # 赛道总览、命题表、术语
│   ├── leo/                  # 开题、技术方案、架构、主方案 PDF
│   ├── report/               # 海选源稿、导出脚本、证据位
│   └── upload/               # ★ 评委交件包（四件套）
├── demo/
│   └── speakstate/           # SpeakState 最小 API + 解释卡看板
└── .cursor/rules/            # 文档留档与格式规则
```

| 路径 | 用途 |
|------|------|
| [docs/README.md](./docs/README.md) | 文档总索引与落盘约定 |
| [docs/leo/](./docs/leo/) | 主攻详案（开题 / 技术方案 / 架构 / LEO.pdf） |
| [docs/upload/](./docs/upload/) | 海选交件四件套 |
| [demo/speakstate/](./demo/speakstate/) | L2 Demo：SpeakState API |

## 快速开始 · SpeakState Demo

```powershell
cd demo/speakstate
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8765
```

- API 文档：http://127.0.0.1:8765/docs  
- 解释卡看板（证据 A）：http://127.0.0.1:8765/board#phm  
- 健康接口示例：`GET /health/P-01`（UHS=69 / 平行不对中 / WO-20260719-001）

完整截图与 curl 说明见 [demo/speakstate/README.md](./demo/speakstate/README.md)。

## 海选交件

评委交件请用 [`docs/upload/`](./docs/upload/)，清单见 [00-提交清单.md](./docs/upload/00-提交清单.md)：

| 序号 | 文件 | 交法 |
|------|------|------|
| 1 | `01-open-proposal-v2.md` | 只粘贴 Part1 / Part2 正文 |
| 2 | `02-系统架构设计方案.pdf` | 加分附件（主方案） |
| 3 | `03-目标架构与备赛Demo对照说明.pdf` | 加分附件 |
| 4 | `04-增量材料.pdf` | 加分附件（含 A/B/C 证据） |

源稿、导出脚本与队内留档在 [`docs/report/`](./docs/report/)。

## 文档入口（队内）

| 想找什么 | 去哪 |
|----------|------|
| 开题粘贴稿 | [docs/leo/open-proposal-leo.md](./docs/leo/open-proposal-leo.md) 或 upload 开题 |
| 技术方案 / L1·L2 | [docs/leo/tech-plan-leo.md](./docs/leo/tech-plan-leo.md) |
| 架构切片 | [docs/leo/architecture-leo.md](./docs/leo/architecture-leo.md) |
| 命题素材与存疑 | [docs/leo/leo-challenge-brief.md](./docs/leo/leo-challenge-brief.md) |
| 赛道总览 / 术语 | [docs/match-msg/](./docs/match-msg/) |
| 交前自检 / 证据位 | [docs/report/05-links-and-checklist.md](./docs/report/05-links-and-checklist.md) · [08-完成证据位操作指南.md](./docs/report/08-完成证据位操作指南.md) |

讨论结论请写入 `docs/`，勿只留在聊天里（见 `.cursor/rules/feishu-ai-docs-archive.mdc`）。
