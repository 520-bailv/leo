# 利欧 PHM · 架构分析

> 更新日期：2026-07-19  
> 官网：[2026 AI 先锋未来人才大赛](https://activity.feishu.cn/future-talent#challenge) · [利欧命题](https://activity.feishu.cn/future-talent?detail=lioujituan)  
> **主方向**：[02-main-plan-LEO.pdf](./02-main-plan-LEO.pdf) · 详案：[02b-tech-plan.md](./02b-tech-plan.md)  
> 性质：把 PDF 目标架构收成可答辩的层视图；Demo 为同契约子集  
> 注：由 `docs/leo/architecture-leo.md` 复制入提交包。

---

## 1. 一句话结论

主方向是 **「边缘感知 → 云端 UHS + 机理诊断 → SpeakState 说话 → 飞书五阶段协同」**，并叠加 **跨境合规** 与 **能效/双碳** 增强；备赛 Demo 跑通同契约下的简化 UHS、规则故障谱与飞书落表回填，深度孪生/CNN-LSTM/精确 RUL 标为 L1 路线图。

对齐命题：**故障预警 · 健康评估 · 运维决策优化**。

---

## 2. 逻辑架构（对齐 PDF）

```mermaid
flowchart TB
  subgraph Edge["边缘层 Edge"]
    Sen["多维传感\n振动·压力·温度·电参"]
    GW["边缘网关\n滤波·RMS·FFT·就地越限"]
    Sen --> GW
  end
  subgraph Cloud["云端 PHM"]
    UHS["UHS 统一健康分\n场景动态权重"]
    Mech["机理故障谱匹配"]
    Twin["目标：孪生+CNN-LSTM+RUL"]
    Speak["SpeakState\nuhs/level/hypotheses/actions"]
    GW -->|"特征+异常片段"| UHS
    UHS --> Mech --> Speak
    Twin -.-> Speak
  end
  subgraph Feishu["飞书 AI 协同"]
    T1["1 预警落表"]
    T2["2 AI 富化"]
    T3["3 拉群/通知"]
    T4["4 决策卡+知识库"]
    T5["5 回填校准"]
    Speak --> T1 --> T2 --> T3 --> T4 --> T5
    T5 -.->|"标注/误报"| Mech
  end
  subgraph Cross["横切"]
    Comp["跨境合规分流"]
    Carbon["BEP/能效告警"]
  end
  Cloud -.-> Comp
  UHS -.-> Carbon
```

| 层 | PDF 职责 | L2 Demo |
|----|----------|---------|
| 边缘 | 高频就地算、异常才上传 | 用「预计算特征 CSV」模拟 |
| UHS | 四类分量 + 场景权重 | 配置表加权 + 阈值 |
| 机理谱 | 1×/2×/汽蚀等 | ≥2 类规则 |
| 双驱动 | 孪生样本 + 深度模型 + RUL | 路线图；可选 IF/Prophet 辅 |
| SpeakState | 统一说话对象 | API 冻结字段 |
| 飞书 | 五阶段全流程 | 落表+通知+回填必做 |
| 合规/双碳 | GDPR 等 · 能效医生 | 策略表 + 叙事；有数据再量化 |

---

## 3. 数据流（一次红灯）

```text
边缘/CSV特征 → UHS 破红线 → SpeakState
        → 飞书多维表建单 →（可选 AI 富化）
        → 机器人通知/拉群 → 知识库决策卡
        → 现场回填 → 误报/案例入库 →（目标）纠偏孪生
```

告警：微越限观察 → 多指标/持续 N 窗变黄 → UHS 红立即落表；24h 合并防刷屏。

---

## 4. SpeakState 契约（中枢）

| 字段 | 说明 |
|------|------|
| `uhs` / `level` | 百分制健康分与绿黄红（场景阈值） |
| `components` | vib/thermal/hydraulic/electrical 分量（可解释） |
| `hypotheses[].evidence` | 必填；对齐机理谱，禁空 |
| `actions[]` | 可执行；供工单勾选 |
| `scene` | 驱动权重表 |

LLM/飞书 AI：**只润色已有字段**，不得新增未提供的寿命天数或频段结论。

---

## 5. Demo vs 目标部署

```mermaid
flowchart LR
  subgraph L2["L2 备赛 Demo"]
    CSV["特征/合成 CSV"] --> API["FastAPI"]
    API --> UI["看板"]
    API --> FS["飞书子集闭环"]
  end
  subgraph L1["L1 PDF 目标"]
    E["边缘网关"] --> C["云端 PHM+孪生"]
    C --> F5["飞书五阶段"]
    C --> REG["区域合规节点"]
  end
  L2 -->|"同一 SpeakState"| L1
```

---

## 6. 痛点映射

| 命题痛点 | 架构落点 |
|----------|----------|
| 故障滞后 | 边缘自保 + UHS 趋势 + 飞书秒级落单 |
| 数据孤岛 | 台账场景标签 + UHS 动态权重 |
| 全球运维成本 | 远程说话 + 飞书跨国协同（目标）/值班群（Demo） |

---

## 7. 三人切面

| 切面 | 负责人 | 冻结物 |
|------|--------|--------|
| UHS/特征/评测 | A | 权重版本、评测表 |
| API·看板·飞书 | B | SpeakState、Webhook |
| 故障谱·PDF 口径·合规话术 | C | 解释卡、L1/L2 声明 |

---

## 8. 优势与缺口

**优势**：与 [02-main-plan-LEO.pdf](./02-main-plan-LEO.pdf) 同构，海选附件可直接交主方案 PDF；Demo 有清晰子集。

**缺口**：契约 OpenAPI 样例、验证/演示分目录、五阶段中「拉群/多模态」未做时须在答辩标明「目标态」。

---

## 9. 文档关系

| 文件 | 读法 |
|------|------|
| LEO.pdf / 02-main-plan-LEO.pdf | L1 全文主方向 |
| 02b-tech-plan.md | L1+L2 权威说明与 RACI |
| 本文 | 图与契约切片 |
| 01-open-proposal.md | 表单短文，须与分层口径一致 |
| 目标架构与备赛Demo对照说明.md | 提交用对照页 |

---

## 变更记录

| 日期 | 变更 |
|------|------|
| 2026-07-19 | 首版六层 Demo 向架构 |
| 2026-07-19 | **改版**：以 LEO.pdf 为主方向（边缘云·UHS·飞书五阶段·合规双碳） |
