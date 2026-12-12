# 选择适合你的 OpenAI 模型

中文 · [English](README.en.md) · [项目主页](https://github.com/Leestars21/choose-openai-model)

根据任务、预算和账号条件，帮助你选择 ChatGPT、Codex 或 OpenAI API 的模型与推理档位。每次建议都核对相关的当前官方资料，说明哪些结论来自公开证据、哪些仍取决于你的账号。

[安装](#安装) · [使用示例](#使用示例) · [资料与隐私](#资料与隐私) · [反馈](https://github.com/Leestars21/choose-openai-model/issues)

## 适合什么任务

- 为科研写作、代码调试或日常任务比较模型与推理档位。
- 在不同账号、产品与预算之间作选择，分别考虑可用性和额度。
- 比较相关公开评测；明确区分 API 单价、评测任务成本、订阅额度与个人使用记录。
- 按需汇总已授权的本地结构化用量，或建立用户明确要求的周期研究。

普通问题直接在会话中回答；详细报告、文件输出和周期任务均按你的请求创建。

## 安装

需要支持 Agent Skills 的 Codex 环境。可以将以下请求交给 Codex：

```text
请从 https://github.com/Leestars21/choose-openai-model 安装仓库中的
choose-openai-model/ Skill 到我的用户级 Skill 目录。
先检查同名安装；已有目录时保留内容，说明如何更新。
```

也可以下载或克隆仓库，将其中的 `choose-openai-model/` 整个目录复制到当前环境支持的用户级 Skill 目录。支持 `~/.codex/skills` 的环境可使用 `~/.codex/skills/choose-openai-model/`；Windows 对应 `%USERPROFILE%\.codex\skills\choose-openai-model\`。

安装后在新会话检查 `$choose-openai-model` 是否可用。

## 使用示例

说明使用的产品、任务、预算与已知账号条件即可，不需要提供密钥或凭据。

```text
使用 $choose-openai-model 帮我选择 Codex 模型和推理档位。
我主要做科研写作和代码调试，预算有限。
请比较适合这些任务的选择，并标明账号额度仍需确认的部分。
```

```text
使用 $choose-openai-model 比较我已授权使用的 API 模型。
考虑回答质量、延迟和单位价格，给出来源与适用任务。
先在会话中回答，不生成报告或执行付费测试。
```

需要详细报告、本地统计或定期研究时，另外说明输出位置、允许读取的记录和执行范围。

## 资料与隐私

建议需要联网核验官方资料，并按任务选择可比的独立评测。公开型号或评测条目不能证明你的账号拥有该模型；评测表现也不能直接当作个人任务的成功率。

可选的本地统计仅处理明确授权的结构化记录，不导出对话正文。记录可能不完整，不能据此推断整个账号的额度、订阅扣减或任务成功率。该 Skill 不要求提供 API Key，也不会自行购买额度、执行付费测试或发布个人资料。

详细方法见：

- [证据与报告方法](choose-openai-model/references/research-method.md)
- [可选本地用量统计](choose-openai-model/references/local-usage.md)
- [周期研究的授权与验证](choose-openai-model/references/recurring-research.md)

## 开发与验证

仓库中的可选统计和维护脚本使用 Python 3.9+ 标准库。安装 Skill 本身不需要安装 Python 包。修改后运行：

```text
python -m unittest discover -s tests
```

支持 Skill Creator 的环境还可对 `choose-openai-model/` 运行其 `quick_validate.py`。维护约定见 [AGENTS.md](AGENTS.md)，新模型资料的维护流程见 [发布资料维护](choose-openai-model/references/release-maintenance.md)。

## 反馈与许可

通过 [Issues](https://github.com/Leestars21/choose-openai-model/issues) 反馈错误、证据缺口或建议，也欢迎 Pull Request。附上任务类型、已脱敏的输入、实际结果和期望行为；不要公开密钥、私人日志或对话。

本项目使用 [MIT 许可证](LICENSE)。
