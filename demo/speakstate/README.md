# SpeakState 最小 API（证据位 B）

> 对齐 `docs/report/04-incremental-v2.md` §4 · 公开/合成示意，无精确 RUL。

## 启动

```powershell
cd d:\match\FeiShu-ai\demo\speakstate
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8765
```

浏览器可开：http://127.0.0.1:8765/docs

## 截证据 A（看板，对接 B）

服务启动后浏览器打开：

http://127.0.0.1:8765/board#phm

默认加载 **P-01**（UHS=69 / 平行不对中 / WO-20260719-001），与 `/health/P-01` 同源。截 PHM「解释卡」区域即可。

## 截证据 B（推荐 curl）

**主截图用这条（与增量 §4 一致）：**

```powershell
curl.exe -s -i http://127.0.0.1:8765/health/P-01
```

应看到 `HTTP/1.1 200`，以及 `uhs: 69`、`level: yellow`、`平行不对中`、`WO-20260719-001`。

其它样例：

```powershell
curl.exe -s http://127.0.0.1:8765/health/P-00   # 健康绿 · 无工单
curl.exe -s http://127.0.0.1:8765/health/P-07   # 汽蚀 · WO-20260719-002
curl.exe -s http://127.0.0.1:8765/pumps
```

截图保存为：`docs/report/evidence/evidence-B-speakstate-api.png`（终端里要能看到 URL + 状态码 + JSON 关键字段）。

## 路由

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/board` | 证据 A 看板 HTML（拉同源 SpeakState） |
| GET | `/health/{pump_id}` | SpeakState 对象 |
| GET | `/pumps` | 列表摘要 |
| GET | `/` | 服务说明 |
