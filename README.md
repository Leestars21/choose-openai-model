# 选择适合你的 OpenAI 模型

中文 | [English](README.en.md)

项目主页：[Leestars21/choose-openai-model](https://github.com/Leestars21/choose-openai-model)

这是一个 Codex skill，帮助你根据自己的 ChatGPT、Codex 或 OpenAI API 使用场景，选择合适的模型和推理档位。它先了解使用需求和账号条件，再结合当前官方资料与可追溯的第三方评测给出建议。

## 功能

- 了解账号订阅、使用量、任务类型、预算、速度和质量需求，对不同账号分别分析。
- 在对话中给出前三项推荐，并提供包含七项候选、模型档位对比、来源和不确定性的详细报告；证据不足时明确说明。
- 同时查看第三方能力和每题 API 基准成本，区分 API 单价、实际费用和订阅额度。
- 允许用户授权后对本地结构化用量记录做脱敏统计；无需提供对话内容、密码或 API Key。
- 按需支持周期性研究；是否设置定时任务由用户决定。

## 依赖

需要可使用 skills 的 Codex 客户端和互联网访问；可选本地统计工具需要 Python 3.9 或更高版本，仅使用标准库。定时运行还需要支持原生自动化的 Codex 环境。公开评测、模型可用性和账号用量可能不完整。

## 安装

### 让 Codex 安装

```text
请从 https://github.com/Leestars21/choose-openai-model 安装 choose-openai-model skill。
```

### 手动安装

克隆本仓库，将仓库内的 `choose-openai-model` 目录复制到 `~/.codex/skills/choose-openai-model`；Windows 用户可使用 `%USERPROFILE%\.codex\skills\choose-openai-model`。重启或重新加载支持 skills 的客户端。

## 使用示例

```text
帮我选择适合科研写作、代码调试和日常问题的 OpenAI 模型，先了解我的订阅和使用情况，再给出前三名和详细报告。
```

也可以说明是否需要定期更新；本技能不会仅因生成报告而自动新建定时任务。

## 验证与限制

可使用 Codex `skill-creator` 的 `quick_validate.py` 验证 skill 目录，或在仓库根目录运行 `python -m unittest discover -s tests`。本地汇总仅支持部分结构化日志格式，覆盖范围不等于整个账户；没有足够数据时，不能计算个人成功率或额度风险。第三方基准是公开测试结果，不保证个人任务结果。

## 反馈

欢迎通过项目的 Issues 或 Pull Requests 反馈问题和建议。请勿提交密钥、账号信息、私人日志或对话内容。

## License

MIT，详见 [LICENSE](LICENSE)。
