# 利欧方案上传 GitHub（520-bailv/leo）

更新日期：2026-07-19

目标仓库：[https://github.com/520-bailv/leo](https://github.com/520-bailv/leo)

## 现状

| 项 | 说明 |
|---|---|
| 远端 | 已有：`open-proposal-leo.md`、`leo-challenge-brief(1).md`、`leo-supplement-materials(1).md`、`tech-plan-leo(3).md` |
| 本地 | `docs/leo/` 有更新版 md（无 `(1)/(3)` 后缀），另有 `architecture-leo.md`、`code_artifact.html`、`LEO.pdf` |
| 本地 git | `FeiShu-ai/` 目前**不是** git 仓库 |
| 本机工具 | 可用 `git`；未装 `gh` CLI（可选） |

## 方式一：网页拖拽（最快，适合改几个文件）

1. 浏览器打开 [https://github.com/520-bailv/leo](https://github.com/520-bailv/leo)（需已登录且对该仓有写权限）
2. 点 **Add file → Upload files**
3. 把本地 `docs/leo/` 里要上传的文件拖进去
4. 填写 Commit message（如：`同步利欧开题与技术方案`）→ **Commit changes**

注意：网页上传会新增/覆盖同名文件；远端带 `(1)/(3)` 的旧文件名与本地不一致，建议上传后删掉旧文件，或统一改成无后缀名。

## 方式二：Git 命令推送（推荐，可持续同步）

在 PowerShell 中执行（路径按本机调整）：

```powershell
# 1. 克隆远端（若本机还没有该仓的副本）
cd D:\match
git clone https://github.com/520-bailv/leo.git
cd leo

# 2. 把本地最新文档拷进去（覆盖同名；新文件一并带上）
Copy-Item D:\match\FeiShu-ai\docs\leo\*.md .
Copy-Item D:\match\FeiShu-ai\docs\leo\code_artifact.html . -ErrorAction SilentlyContinue
# 大文件 LEO.pdf 按需：Copy-Item D:\match\FeiShu-ai\docs\leo\LEO.pdf .

# 3. 可选：删除远端旧命名，避免重复
# Remove-Item "leo-challenge-brief(1).md","leo-supplement-materials(1).md","tech-plan-leo(3).md" -ErrorAction SilentlyContinue

# 4. 提交并推送
git add .
git status
git commit -m "同步利欧备赛文档"
git push origin main
```

若 `git push` 要求登录：用 GitHub 账号 + [Personal Access Token](https://github.com/settings/tokens) 作密码，或先装 [GitHub Desktop](https://desktop.github.com/) / 配置 SSH。

## 建议上传清单

| 本地文件 | 是否建议上传 | 备注 |
|---|---|---|
| `open-proposal-leo.md` | ✅ | 开题稿 |
| `tech-plan-leo.md` | ✅ | 技术方案（替换远端 `tech-plan-leo(3).md`） |
| `leo-challenge-brief.md` | ✅ | 替换远端带 `(1)` 的版本 |
| `leo-supplement-materials.md` | ✅ | 替换远端带 `(1)` 的版本 |
| `architecture-leo.md` | ✅ | 本地新增，远端尚无 |
| `code_artifact.html` | 按需 | 代码/演示产物 |
| `LEO.pdf` | 按需 | 约 2.7MB，官网 PDF 素材 |

## 权限说明

- 必须用对 `520-bailv/leo` 有 **push** 权限的 GitHub 账号登录
- 若仓是别人建的：让对方把你加成 Collaborator，或你 fork 后提 PR

## 待确认

- 比赛提交是否要求「公开仓库链接」指向该仓（以赛方规则为准）
- 是否需要把 `FeiShu-ai` 整仓建 git，还是仅维护独立的 `leo` 仓
