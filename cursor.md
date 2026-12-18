# Cursor 接入 AIAPiModels：自定义接口与首次对话

本文依据 AIAPiModels 的 OpenAI 兼容接口说明，介绍 Cursor 的配置思路。不同 Cursor 版本的入口、模型支持与验证规则可能不同；先以当前版本界面和官方说明为准。本示例未经带真实 Key 的端到端测试。

## 准备
- 已安装 Cursor，且能打开模型相关设置。
- 已在 AIAPiModels 获取有效 API Key，确认额度、模型权限和价格。
- 从模型市场复制准确的模型 ID；示例使用文档中的 `claude-sonnet-5-5`。如果当前 Cursor 不接受该 ID，选用双方都支持的模型，不要只改显示名称。
- 使用非敏感的测试项目。请求可能涉及 Cursor 和 AIAPiModels 的处理；先确认适用的数据政策。

## 1. 填写接口
1. 打开 Cursor Settings，进入 Models / API Keys 一类的模型设置。不同版本的标签可能不同。
2. 找到 OpenAI API Key 与自定义或 Override OpenAI Base URL 的入口。填入以下值，保存并按界面提示验证：

| 字段 | 值 |
| --- | --- |
| Base URL | `https://api.aiapimodels.com/v1` |
| API Key | 你的 AIAPiModels Key（不要放进仓库） |
| Model | 模型市场中的完整 ID，例如 `claude-sonnet-5-5` |

3. 如果界面提供添加自定义模型，使用该精确 ID 添加并启用，再在聊天模型选择器中选中它。不要将 `/v1` 再次重复拼接。
4. 如果当前版本没有自定义 Base URL、拒绝验证或不支持所选模型，这条路径可能不可用。先查 Cursor 当前文档与 AIAPiModels 支持说明，不要声称所有 Cursor 功能都通过该接口工作。

## 2. 发起一次测试
打开测试项目的 Chat，确认选中的模型后输入：“请用一句话介绍这个项目。”收到回复后，在 AIAPiModels 用量页核对是否出现调用。也可使用本目录的 `example.py` 独立验证 API；脚本成功不代表 Cursor 已正确配置。
测试会产生请求和可能的费用。自动补全、Agent 或其他专有功能是否使用自定义 Key，取决于 Cursor 版本与计划，不应假定全部走同一接口。

## 3. 排查
- 认证失败：检查 Key、空格、权限和账户额度；不要公开 Key 或包含 Key 的截图。
- 模型找不到：核对大小写和完整 ID，检查平台与 Cursor 的支持情况。
- 连接失败：检查地址包含 `/v1`、网络、服务状态和 Cursor 自定义接口是否启用。
- 429 或配额问题：检查余额、限流及配额；5xx 或超时可在检查状态后重试。
- 回复正常但用量不出现：检查聊天中实际选中模型及是否走自定义接口；不要仅凭设置页判断路由。

## 4. 恢复
在 Cursor 的相同设置页关闭自定义 Base URL，清除本次添加的 Key 和模型，或恢复此前记录的值。若 Key 意外泄露，应在平台撤销并更换。

来源：AIAPiModels 文档 https://www.aiapimodels.com/docs#ide ；Cursor 文档 https://cursor.com/docs/ 。整理日期：2026-12-18。