# 利欧 · 可选团队补充材料：怎么准备、交什么

> 更新日期：2026-07-19  
> 官网：[2026 AI 先锋未来人才大赛](https://activity.feishu.cn/future-talent#challenge) · [利欧命题](https://activity.feishu.cn/future-talent?detail=lioujituan)  
> **主附件默认**：[LEO.pdf](./LEO.pdf)  
> 关联：[open-proposal-leo.md](./open-proposal-leo.md) · [tech-plan-leo.md](./tech-plan-leo.md) · [architecture-leo.md](./architecture-leo.md)

---

## 1. 评委在看什么

| 证明点 | 一眼看到 |
|--------|----------|
| **懂命题** | 三痛点 + 边缘云/UHS/飞书（与 PDF 一致） |
| **能落地** | **L1 愿景 / L2 Demo** 分层；不假装已上线 RUL |
| **队能干活** | 分工、两周路径、SpeakState 契约 |

原则：**LEO.pdf（主方向）+ 1 页 L1/L2 对照 + 公开链接**。

---

## 2. 推荐提交包

### 方案 A：最小加分包 ★ 推荐

| # | 材料 | 说明 |
|---|------|------|
| 1 | **[LEO.pdf](./LEO.pdf)** | 主方向设计全文（已有） |
| 2 | **《L1/L2 对照说明》1 页 PDF** | 见下方模板；防口径冲突 |
| 3 | 链接栏 | 飞书/Notion 索引；可选 GitHub |

**对照页建议目录（半页～1 页）**

```text
标题：利欧 PHM · 目标架构与备赛 Demo 对照
队名 / 三人角色 A·B·C
L1（=LEO.pdf）：边缘–云 · UHS · 机理谱 · 飞书五阶段 · 合规 · 双碳
L2（本队两周交付）：特征/CSV 回放 · 简化 UHS · ≥2 类规则诊断 · SpeakState API
                 · 飞书落表+通知+回填（五阶段子集）
明确未在 Demo 承诺：精确 RUL、CNN-LSTM 上线、真边缘网关、欧盟节点
数据边界：公开/合成验证；非利欧生产机密数据
详案：tech-plan-leo.md / architecture-leo.md
```

### 方案 B：加深（任选）

| 材料 | 作用 |
|------|------|
| UHS 场景权重表示意 | 证明懂数据孤岛解法 |
| 机理故障谱 2 类 + 解释卡样例 | 对齐 PDF 故障表 |
| 飞书五阶段流程图（标出 Demo 已做步骤） | 贴合飞书 AI |
| 特征趋势图（健康 vs 注入劣化） | 非纯 PPT |
| GitHub：SpeakState schema + 样例 CSV | 工程痕迹 |

### 方案 C：项目经历

每人半页可迁移能力；无则用课设/开源，勿硬编。

---

## 3. 链接栏文案模板

```text
主设计方案：见附件 LEO.pdf（边缘云协同 PHM + 飞书 AI）
对照说明：见附件《L1_L2对照》；开题 Part1/Part2 已填
详案索引：https://xxx（飞书/Notion，含 architecture 图）
（可选）代码样例：https://github.com/xxx/leo-phm-demo
```

---

## 4. 仓库文件 → 附件用法

| 文件 | 用法 |
|------|------|
| **LEO.pdf** | **主交** |
| open-proposal-leo | 表单正文；附件可再贴 |
| tech-plan / architecture | 对照页与答辩备份；勿整份替代 PDF |
| leo-challenge-brief | 参考资料 1 页 |
| 本文 | 队内 checklist，一般不交 |

---

## 5. 命名与禁忌

```text
利欧PHM_队名_LEO设计方案.pdf          （可用现成 LEO.pdf 重命名）
利欧PHM_队名_L1L2对照说明_v1.pdf
```

| 不要 | 原因 |
|------|------|
| 只交 PDF 不写 L2 边界 | 被问「RUL/孪生做了吗」易崩 |
| 表单写弱 RUL、PDF 暗示已精确寿命且无对照 | 口径冲突 |
| 声称已用利欧机密现场数据 | 诚信风险 |
| 私有链打不开 | 等于没交 |

---

## 6. 两人冲刺（有 PDF 时）

| 成员 | 任务 |
|------|------|
| C | 写 1 页 L1/L2 对照 + 统一 Part1/2 已改稿 |
| B | 公开索引页挂 LEO.pdf + 对照 PDF |
| A | 审对照页「未承诺」清单与数据边界 |

---

## 7. 交前自检

- [ ] 附件含 LEO.pdf（或同等主设计）  
- [ ] 有 L1/L2 对照或等价声明  
- [ ] Part1/Part2 已按 PDF 主方向改过  
- [ ] 未承诺未做的 RUL/欧盟节点/真边缘  
- [ ] 公开链接可打开  

---

## 8. 只交一件时

**交 LEO.pdf**，并在表单链接或 PDF 首页加三行：

> Demo 子集：UHS 简化 + 规则诊断 + 飞书工单闭环；深度孪生/RUL/真边缘为路线图；数据为公开/合成。

---

## 变更记录

| 日期 | 变更 |
|------|------|
| 2026-07-17 | 首版 |
| 2026-07-19 | **改版**：以 LEO.pdf 为主附件；强制 L1/L2 对照页 |
