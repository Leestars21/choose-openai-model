# 选择适合你的 OpenAI 模型

中文 | [English](README.en.md) · [项目主页](https://github.com/Leestars21/choose-openai-model)

这个 Codex skill 根据你的任务、预算和账号条件，帮助你选择 ChatGPT、Codex 或 OpenAI API 的模型与推理档位。建议结合当前官方资料，说明可用性和证据中的不确定性。

## 能做什么

- 针对科研、编程和日常任务比较合适的模型，不同账号分别考虑。
- 区分 API 价格、订阅额度、基准成本和个人实际用量，不推断账号权限。
- 按需比较公开评测；经授权后可汇总部分本地结构化使用记录。
- 根据问题直接回答；只有要求报告时才生成详细文件。周期性研究需用户明确提出。

## 安装与使用

在 Codex 中输入：

```text
请从 https://github.com/Leestars21/choose-openai-model 安装 choose-openai-model skill。
```

也可克隆仓库，把其中 `choose-openai-model/` 复制到 `~/.codex/skills/choose-openai-model`；Windows 为 `%USERPROFILE%\.codex\skills\choose-openai-model`。安装后开启新会话。

```text
我主要做科研写作和代码调试，预算有限，帮我选择适合的 Codex 模型和推理档位。
```

## 依赖与限制

需要支持 skill 的 Codex 和网络；可选本地统计工具使用 Python 3.9+ 标准库。用量记录可能不完整，无法据此推断所有账号的额度或任务成功率；公开评测不保证个人任务表现。运行 `python -m unittest discover -s tests` 可验证项目，也可使用 `skill-creator` 的 `quick_validate.py` 验证 skill。欢迎提交 Issue 或 Pull Request，请勿公开密钥、私人日志或对话。MIT 许可，见 [LICENSE](LICENSE)。
