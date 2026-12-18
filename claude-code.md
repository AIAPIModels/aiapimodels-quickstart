# Claude Code 接入 AIAPiModels：从配置到首次调用

本教程使用 macOS / zsh，按 AIAPiModels 现有文档配置 Claude Code。一次测试会产生模型请求，费用与可用模型以平台实时页面为准。

## 准备
- 已安装并能在终端运行 Claude Code（安装方式见其官方文档）。
- 已注册 AIAPiModels，取得有权限的 API Key，并确认账户有可用额度。
- 在模型市场确认模型 ID 和价格。本例使用文档中的 `claude-sonnet-5-5`；若不可用，替换为市场中的 Claude 模型 ID。
- 使用测试目录和非敏感内容。请求会经过 AIAPiModels；先了解其数据处理政策。

## 1. 在当前终端配置
以下配置只作用于当前 shell，不修改启动文件。输入 Key 时不会回显；不要把真实 Key 写入教程、仓库或截图。

```zsh
printf 'AIAPiModels API Key: '
read -rs ANTHROPIC_AUTH_TOKEN
echo
export ANTHROPIC_AUTH_TOKEN
export ANTHROPIC_BASE_URL="https://api.aiapimodels.com"
export ANTHROPIC_MODEL="claude-sonnet-5-5"
```

注意：Claude Code 的 `ANTHROPIC_BASE_URL` 不加 `/v1`。它与 Cursor / OpenAI 兼容接口的 URL 不同。

## 2. 启动并验证
在同一个终端进入一个可安全测试的项目目录，运行：

```zsh
claude
```

输入一个简单提示，例如“用一句话介绍这个空项目”。收到模型回复后，到平台用量页面核对是否出现该次调用。首次请求可能产生费用；不要把成功响应当作完整功能或性能测试。

## 3. 常见问题
- 无法启动 `claude`：先确认安装完成、命令在 PATH 中，并按 Claude Code 官方说明排查。
- 认证失败（如 401）：检查 Key 是否完整、有效及是否在启动 Claude 的同一个终端中设置；不要把 Key 粘贴给他人排查。
- 模型不可用或权限错误：核对模型市场中的精确 ID、账户权限和额度。
- 限流 / 配额错误（如 429）：检查账户余额、速率或配额；稍后再试。服务端错误或超时可检查状态及网络后重试。
- 地址错误：确认 Claude Code 使用的是无 `/v1` 的地址，且没有拼写错误。

## 4. 恢复
退出 Claude Code 后，在同一终端执行以下命令，或关闭该终端窗口。若自己另行写入了 shell 启动文件或 `~/.claude/settings.json`，还需手动移除对应配置；已有配置请先备份并合并，不要直接覆盖。

```zsh
unset ANTHROPIC_AUTH_TOKEN ANTHROPIC_BASE_URL ANTHROPIC_MODEL
```

来源：AIAPiModels 文档 https://www.aiapimodels.com/docs#claude-code ；Claude Code 官方文档 https://code.claude.com/docs/ 。整理日期：2026-12-18。示例未经带真实 Key 的端到端测试。