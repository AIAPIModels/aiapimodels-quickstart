# AIAPiModels 接入示例

两篇面向开发者的接入教程与一个 OpenAI 兼容接口的最小 Python 示例。此目录是待发布的 GitHub 示例草稿；不含 API Key，也尚未使用真实 Key 进行端到端测试。

## 内容
- [Claude Code 教程](claude-code.md)：当前终端配置、验证和恢复。
- [Cursor 教程](cursor.md)：自定义接口设置、验证和限制。
- [example.py](example.py)：使用 OpenAI Python SDK 调用 AIAPiModels 文本模型。

## 运行示例（macOS / zsh）
需要 Python 3、网络、有效的 AIAPiModels Key、模型权限和可用额度。以下命令在本目录运行；安装 `openai` 包来自 PyPI。请求可能产生费用，请先查看平台当前价格。

```zsh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install openai
printf 'AIAPiModels API Key: '
read -rs AIAPIMODELS_API_KEY
echo
export AIAPIMODELS_API_KEY
export AIAPIMODELS_MODEL="gpt-6.2-sol"
python example.py
unset AIAPIMODELS_API_KEY AIAPIMODELS_MODEL
deactivate
```

将模型环境变量换成模型市场中可用的精确 ID。脚本从环境变量读取 Key，向 `https://api.aiapimodels.com/v1` 发一次聊天请求并打印回复；不设置模型时默认 `gpt-6.2-sol`。成功时终端显示一段回复，并可在平台用量页核对调用。

若出现 `KeyError: AIAPIMODELS_API_KEY`，请在运行脚本的同一个终端重新设置 Key。认证、模型、额度或限流错误请核对 Key、模型 ID、权限及余额；不要公开报错中的敏感内容。示例仅验证 API，不证明 Cursor 或 Claude Code 已接入。

## 发布前
不要提交 Key、`.env`、虚拟环境或真实请求日志。检查目录内容和历史；如 Key 泄露，请撤销并更换。教程中的模型、界面和价格可能变化，发布前请按当前产品版本实测并更新。

参考：[AIAPiModels 文档](https://www.aiapimodels.com/docs) · 整理日期：2026-12-18。