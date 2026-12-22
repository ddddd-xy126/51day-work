# WDP MCP 快速配置指南

把本文档直接发给 AI 助手，让它帮你在**任意项目**里快速配置 WDP MCP 服务。

---

## 一、给 AI 的指令（复制这段）

> 请帮我在当前项目配置 WDP MCP 服务，按以下要求：
> 1. 在工作区根目录创建 `.vscode/mcp.json`（已存在则合并 `servers` 字段，不要覆盖其它服务）。
> 2. 入口脚本用 `${workspaceFolder}` 变量指向项目内自带的 `remote-client/mcp-proxy-client.js`，不要写死绝对路径。
> 3. 先用 `Test-Path` 确认脚本文件存在，再写配置；若路径不同，按实际位置调整。
> 4. 配好后提醒我在 VS Code 里重启/启动该 MCP 服务。

---

## 二、标准配置内容

在工作区根目录新建 `.vscode/mcp.json`：

```jsonc
{
  "servers": {
    "wdp-mcp-proxy": {
      "type": "stdio",
      "command": "node",
      "args": [
        "${workspaceFolder}/.github/51webFrontend_BS_webDev_skill/remote-client/mcp-proxy-client.js"
      ],
      "env": {
        "WDP_SERVER_URL": "http://code.51aes.com",
        "WDP_KNOWLEDGE_TOKEN": "f5PW0AceuZjbG12Hw94QY6CqTFn8E7ri"
      }
    }
  }
}
```

> `${workspaceFolder}` 是 VS Code 工作区变量，会自动解析为当前打开的项目根目录，因此**每个项目都能用自己那份脚本**，无需手改路径。

---

## 三、入口脚本位置

真实脚本随每个项目附带，常见位置（以实际为准）：

```
<项目根>/.github/51webFrontend_BS_webDev_skill/remote-client/mcp-proxy-client.js
```

> 注意：所有业务逻辑都在远程服务器（`WDP_SERVER_URL`），客户端只是代理，无需更新。

---

## 四、为什么用工作区配置而不是全局

| 方式 | 优点 | 缺点 |
|---|---|---|
| 工作区 `.vscode/mcp.json` + `${workspaceFolder}` | 每个项目自动指向自己的脚本，一劳永逸 | 需每个项目放一份配置（可复制） |
| 全局 `User/mcp.json` 写死绝对路径 | 只配一次 | 路径绑死单个项目，换项目就失效（`Process exited with code 1`） |

> **典型故障**：全局配置写死了某个项目路径（如 `D:\project\WDP-MCP\mcp-proxy-client.js`），该目录不存在时 node 启动即退出，报 `Process exited with code 1`。改用工作区 + `${workspaceFolder}` 即可避免。

---

## 五、验证是否成功

1. VS Code 命令面板 → `MCP: List Servers` → 启动 `wdp-mcp-proxy`。
2. 正常启动日志应包含：
   - `MCP 代理客户端启动中...`
   - `已从服务器获取 N 个工具定义`
   - `MCP 代理客户端已就绪，等待连接...`
3. 手动验证（PowerShell，可选）：

   ```powershell
   $env:WDP_SERVER_URL="http://code.51aes.com"
   $env:WDP_KNOWLEDGE_TOKEN="f5PW0AceuZjbG12Hw94QY6CqTFn8E7ri"
   node ".\.github\51webFrontend_BS_webDev_skill\remote-client\mcp-proxy-client.js"
   ```

   能看到「已就绪」即正常（Ctrl+C 退出）。

---

## 六、常见排查

- **`Process exited with code 1`**：先 `Test-Path` 入口脚本路径，多半是路径不存在或写错。
- **找不到脚本**：全盘搜索 `Get-ChildItem -Path D:\ -Filter mcp-proxy-client.js -Recurse -ErrorAction SilentlyContinue`。
- **node 不可用**：`node -v` 确认已安装 Node.js。
- **改了配置不生效**：在 `MCP: List Servers` 里 Restart 对应服务。
