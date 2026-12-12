# Choose OpenAI Model

根据你的任务、预算和账号条件，选择 OpenAI 模型与推理档位。

[English](README.en.md) · [开始使用](#开始使用) · [选择示例](#选择示例) · [资料与隐私](#资料与隐私) · [反馈](https://github.com/Leestars21/choose-openai-model/issues)

## 选择示例

**合成示例 · 2026-12-13。** 以下展示建议的组织方式，尚未执行在线模型研究。

**你的请求**

> 使用 `$choose-openai-model` 帮我选择 Codex 模型和推理档位。
>
> **任务：** 修复一段 Python 数据处理代码，并解释修复原因。
>
> **约束：** 预算有限，优先响应速度；账号可用模型尚未确认。
>
> 先在会话中回答，附来源和核验日期，不执行付费测试。

**建议应回答的三件事**

1. **为什么这样比较：** 针对这类修复，比较响应速度、相关代码评测和 Codex 使用限制。每条理由附原始来源链接、模型与档位、核验日期；本例的来源核验日期为待查。
2. **账号还需确认什么：** 当前可用的模型、推理档位、剩余额度与重置时间。公开资料与这些账号条件分别记录。
3. **下一步选什么：** 在已确认可用的候选中，先比较适合小型修复、延迟可接受的选择；需要跨文件排查时，再比较更高推理档位。具体候选在核验来源与账号条件后给出。

实际回答会给出有依据的推荐、相关备选和待确认项。[查看证据方法](choose-openai-model/references/research-method.md)。

## 开始使用

在支持 Agent Skills 的 Codex 环境中使用；可研究 ChatGPT、Codex 与 OpenAI API 的选择。先让 Codex 安装：

```text
请从 https://github.com/Leestars21/choose-openai-model 安装仓库中的
choose-openai-model/ Skill 到我的用户级 Skill 目录。
先检查同名安装；已有目录时保留内容，说明如何更新。
```

也可以下载或克隆仓库，将其中的 `choose-openai-model/` 整个目录复制到当前环境支持的用户级 Skill 目录。支持 `~/.codex/skills` 的环境可使用 `~/.codex/skills/choose-openai-model/`；Windows 对应 `%USERPROFILE%\.codex\skills\choose-openai-model\`。

安装后在新会话检查 `$choose-openai-model` 是否可用，再发送上面的请求。说明产品、任务、预算和已知账号条件即可，无需提供密钥或凭据。

## 更多选择场景

- **科研写作与日常任务：** 按质量、响应速度和使用频率比较模型与推理档位。
- **多个账号或产品：** 分别判断可用性和额度，不合并为一份账号预算。
- **API 选择：** 比较已授权使用的模型，区分 API 单价、评测任务成本与个人实际成本。

```text
使用 $choose-openai-model 比较我已授权使用的 API 模型。
考虑回答质量、延迟和单位价格，给出来源与适用任务。
先在会话中回答，不生成报告或执行付费测试。
```

普通问题直接在会话中回答。需要详细报告、本地用量统计或定期研究时，另外说明输出位置、允许读取的记录和执行范围。

## 资料与隐私

每次研究联网核验当前官方资料，并按任务选择可比的独立评测，记录来源与核验日期。README 中的示例用于说明判断方式，不固定长期模型排名、价格或账号额度。公开型号或评测条目不能证明你的账号拥有该模型；评测表现也不能直接当作个人任务的成功率。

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
