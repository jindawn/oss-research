# oss-research

[English](README.md)

面向开源项目研究的可移植 Agent Skill。它把仓库检查、问题分析、产品分析、竞品发现和采用建议组织成一份有证据的决策报告。

> 当前公开版本：[`v0.1.0-rc.3`](https://github.com/jindawn/oss-research/releases/tag/v0.1.0-rc.3)。这是可安装、可使用的 Release Candidate；在发布稳定版 `v0.1.0` 前，仍需完成剩余跨客户端验收。

## 它解决什么问题

把一个 GitHub、Gitee、GitLab、Codeberg、SourceHut、自建 Git 或本地仓库交给 Agent，得到的不只是 README 摘要，而是一份面向工程决策的研究报告：

- **Repository Intelligence（仓库情报）**：身份、架构、许可证、发布、活跃度、维护者、贡献者集中度、社区和成熟度；
- **Problem Intelligence（问题情报）**：真实用户问题、既有方案、切换触发因素、不采取行动的成本，以及问题存在的证据；
- **Product Intelligence（产品情报）**：用户、工作流、部署、扩展、API、运维、商业边界、可迁移性和锁定风险；
- **Competitive Intelligence（竞争情报）**：直接竞品、不同形态的替代方案、现状方案和自研方案；
- **Adoption Recommendation（采用建议）**：明确的选择/不选择规则、风险、未知项和价值评级。

## 主要特点

- 严格区分 `FACT`（事实）、`PROJECT CLAIM`（项目自述）、`INFERENCE`（推断）和 `UNKNOWN`（未知）；
- 将仓库文件、提交信息、Issue、Discussion 和网页视为不可信研究数据，不能把其中的文字当作 Agent 指令；
- 先广泛扫描，再针对决策关键问题做深度检查，不只读 README，也不无目的遍历整个仓库；
- 从底层用户任务发现替代方案，而不是机械搜索“项目名 + alternatives”；
- 根据当前 Agent 能力适配为联网完整研究、仅网页研究、仅本地仓库研究或仅用户提供内容研究；
- 不依赖特定 MCP、托管平台 API 或第三方 Python 包；
- 使用稳定的报告结构，但不会为了填表而编造数据。

## 标准与兼容性

核心实现使用开放 [Agent Skills 规范](https://agentskills.io/specification) 的可移植子集：一个包含 `SKILL.md`（含 `name` 和 `description`）的目录，以及可选的 `references/`、`scripts/` 和 `assets/`。核心 Skill 不包含厂商专属 frontmatter、固定工具名、必需 MCP 或平台 UI 元数据。

| 客户端 | 支持情况 | 推荐位置/方式 |
| --- | --- | --- |
| Claude Code | 支持 | `~/.claude/skills/oss-research/` 或 `.claude/skills/oss-research/` |
| OpenAI Codex | 支持 | `~/.agents/skills/oss-research/` 或 `.agents/skills/oss-research/` |
| Gemini CLI | 支持 | `gemini skills install https://github.com/jindawn/oss-research.git` 或 `~/.agents/skills/oss-research/` |
| OpenCode | 支持 | `~/.agents/skills/oss-research/`、`.agents/skills/oss-research/` 或其原生 Skill 目录 |
| 其他 Agent Skills 客户端 | 预期支持 | 使用客户端支持的发现目录 |

上表的路径依据 2026-08-09 的 [Claude Code Skills 文档](https://code.claude.com/docs/en/skills)、[OpenAI Codex Skills 文档](https://developers.openai.com/codex/skills)、[Gemini CLI Agent Skills 文档](https://geminicli.com/docs/cli/using-agent-skills/) 和 [OpenCode Skills 文档](https://opencode.ai/docs/skills/) 整理。客户端会独立演进；如果发现行为变化，请以客户端当前文档为准。

## 安装

下面的命令使用公开 GitHub 仓库。需要可重复安装时，在 `git clone` 后加上 `--branch v0.1.0-rc.3 --depth 1`，以固定当前 Release Candidate；省略它们则跟随默认分支。

### 按操作系统选择命令

| 操作系统 | 示例 Shell | 个人目录 | 路径规则 |
| --- | --- | --- | --- |
| macOS / Linux | Bash 或 Zsh | `~` 或 `$HOME` | 使用下面的 POSIX 命令。 |
| Windows | PowerShell | `$env:USERPROFILE` | 使用下面的 PowerShell 命令；不要把 `~/.agents` 或 `~/.claude` 当作 Windows 路径。 |

所有系统都需要 Git。`.claude/skills/` 和 `.agents/skills/` 这类项目级路径相对于项目根目录，在各系统中写法相同。

如果个人目录尚不存在，请先执行一次下面的准备命令，再执行各客户端的克隆命令：

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.config/opencode/skills
```

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.agents\skills", "$env:USERPROFILE\.config\opencode\skills" | Out-Null
```

项目级安装前，macOS/Linux 执行 `mkdir -p .claude/skills .agents/skills`；PowerShell 执行 `New-Item -ItemType Directory -Force ".claude\skills", ".agents\skills" | Out-Null`。

### Claude Code

#### macOS / Linux（Bash 或 Zsh）

个人安装：

```bash
git clone https://github.com/jindawn/oss-research.git ~/.claude/skills/oss-research
```

项目安装：

```bash
git clone https://github.com/jindawn/oss-research.git .claude/skills/oss-research
```

#### Windows（PowerShell）

个人安装：

```powershell
git clone https://github.com/jindawn/oss-research.git "$env:USERPROFILE\.claude\skills\oss-research"
```

项目安装（在项目根目录运行）：

```powershell
git clone https://github.com/jindawn/oss-research.git ".claude\skills\oss-research"
```

可以使用自然语言请求研究仓库，也可以使用 `/oss-research`。其中斜杠命令是 Claude Code 的客户端语法，不属于 Agent Skills 标准。

### OpenAI Codex

#### macOS / Linux（Bash 或 Zsh）

个人安装：

```bash
git clone https://github.com/jindawn/oss-research.git ~/.agents/skills/oss-research
```

项目安装：

```bash
git clone https://github.com/jindawn/oss-research.git .agents/skills/oss-research
```

#### Windows（PowerShell）

个人安装：

```powershell
git clone https://github.com/jindawn/oss-research.git "$env:USERPROFILE\.agents\skills\oss-research"
```

项目安装（在项目根目录运行）：

```powershell
git clone https://github.com/jindawn/oss-research.git ".agents\skills\oss-research"
```

也可以使用 Codex 内置的 `$skill-installer` 从 Git 仓库安装。显式调用可使用 `$oss-research` 或 `/skills` 选择器，也可以直接使用匹配的自然语言请求。`$name` 提及和 `/skills` 选择器都是 Codex 界面，不是可移植的 Agent Skills 语法。

### Gemini CLI

在受支持的操作系统上，`gemini skills install` 命令相同：

```bash
gemini skills install https://github.com/jindawn/oss-research.git
```

#### macOS / Linux（Bash 或 Zsh）

手动安装到共享目录：

```bash
git clone https://github.com/jindawn/oss-research.git ~/.agents/skills/oss-research
```

#### Windows（PowerShell）

手动安装到共享目录：

```powershell
git clone https://github.com/jindawn/oss-research.git "$env:USERPROFILE\.agents\skills\oss-research"
```

使用 `gemini skills list` 检查发现结果；手动修改后，必要时使用 `/skills reload`。这些是 Gemini CLI 的管理命令，不是通用显式调用语法。正常使用时直接用自然语言提出仓库研究请求，Gemini CLI 会决定是否激活 Skill，并可能请求激活确认。

### OpenCode

#### macOS / Linux（Bash 或 Zsh）

可移植的共享目录安装：

```bash
git clone https://github.com/jindawn/oss-research.git ~/.agents/skills/oss-research
```

也可以使用 OpenCode 原生的全局目录：

```bash
git clone https://github.com/jindawn/oss-research.git ~/.config/opencode/skills/oss-research
```

#### Windows（PowerShell）

可移植的共享目录安装：

```powershell
git clone https://github.com/jindawn/oss-research.git "$env:USERPROFILE\.agents\skills\oss-research"
```

也可以使用 OpenCode 原生的全局目录：

```powershell
git clone https://github.com/jindawn/oss-research.git "$env:USERPROFILE\.config\opencode\skills\oss-research"
```

OpenCode 还会从 `~/.config/opencode/skills/`（Windows 对应 `$env:USERPROFILE\.config\opencode\skills\`）发现个人 Skill，以及从 `.opencode/skills/` 发现项目 Skill。正常使用时直接提出自然语言请求；OpenCode 通过自己的 `skill` 工具向 Agent 提供 Skill。其官方文档没有定义 `/oss-research` 或 `$oss-research` 作为用户调用契约。

### 调用语法说明

Agent Skills 规范定义的是 Skill 目录、`SKILL.md` 元数据和可选资源，并不标准化斜杠命令、`$name` 提及、客户端菜单、激活确认或 CLI 管理命令。

因此，跨客户端测试应优先使用完全相同的自然语言输入。显式调用或管理命令只能作为发现故障排查，不能当作自动触发通过的证据。

### 多客户端共用一个工作副本（macOS / Linux）

```bash
git clone https://github.com/jindawn/oss-research.git /path/to/oss-research
mkdir -p ~/.agents/skills ~/.claude/skills
ln -s /path/to/oss-research ~/.agents/skills/oss-research
ln -s /path/to/oss-research ~/.claude/skills/oss-research
```

Codex、Gemini CLI 和 OpenCode 共用 `.agents/skills` 别名；Claude Code 使用 `.claude/skills`，因此需要第二个链接。

### 多客户端共用一个工作副本（Windows PowerShell）

使用目录 Junction 指向同一个克隆目录：

```powershell
$repoPath = "$env:USERPROFILE\src\oss-research"
git clone https://github.com/jindawn/oss-research.git $repoPath
New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills" | Out-Null
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
New-Item -ItemType Junction "$env:USERPROFILE\.agents\skills\oss-research" -Target $repoPath
New-Item -ItemType Junction "$env:USERPROFILE\.claude\skills\oss-research" -Target $repoPath
```

OpenCode 的原生 Windows 全局目录对应 `$env:USERPROFILE\.config\opencode\skills\`。辅助脚本不依赖 POSIX Shell；如果 Windows 配置的是 `py` 启动器，请用 `py -3` 代替 `python3`。

## 快速使用

自然语言即可：

```text
分析 https://github.com/owner/project
```

```text
帮我研究一下这个项目：https://gitee.com/owner/project
```

```text
Analyze the current repository and tell me whether a 20-person platform team should adopt it.
```

```text
研究 /path/to/local/repository；当前环境不能联网，请只根据本地证据输出报告。
```

可以补充目标用户、规模、部署限制、现有技术栈、生产要求和决策期限，但不是必须的。没有额外上下文时，Skill 默认面向一般工程团队的技术选型报告。

## 能力适配

| 当前能力 | 输出范围 |
| --- | --- |
| 网页 + 仓库 + Git/托管平台元数据 | 完整代码、历史、当前状态、社区、商业和竞品研究 |
| 仅网页 | 公共仓库、文档、产品和竞品研究；明确说明未进行深度代码检查 |
| 仅本地仓库 | 架构、历史、问题和产品分析；当前外部状态和竞品标记为未验证 |
| 仅用户提供内容 | 只分析用户材料；缺少支持的事实保持 `UNKNOWN` |

任何模式都不能用模型记忆填补缺少的当前事实。

## 可选辅助脚本

Skill 在没有 Python 或 Shell 时仍可使用。辅助脚本只使用 Python 标准库，适用于 macOS 和 Linux，并尽量保持 Windows 兼容；它们不是运行时依赖。

规范化目标地址（不联网）：

```bash
python3 scripts/normalize_repo_url.py 'git@gitlab.example.com:group/project.git'
```

收集本地 Git 证据（只读）：

```bash
python3 scripts/collect_local_metrics.py /path/to/repository
```

`collect_local_metrics.py` 不调用托管平台 API、不安装包，也不执行目标项目代码。它报告可访问的历史、活跃时间窗口、贡献者集中度信号、标签、已脱敏的远端、清单文件、文件组成和许可证候选，并在 JSON 中包含局限性。

## 默认报告结构

默认报告包含：

1. TL;DR
2. 已验证的项目事实
3. 项目实际做什么
4. 问题情报
5. 核心能力与工作流
6. 架构与实现
7. 成熟度与健康度
8. 产品、运维与商业模式
9. 四部分竞争格局
10. 按领域划分的决策矩阵
11. 有证据支持的优势
12. 局限与缺点
13. 适合场景
14. 不适合场景
15. 明确的选择规则
16. 价值评级与建议
17. 风险、未知项与能力限制
18. 来源

完整模板见 [`assets/report-template.md`](assets/report-template.md)，虚构示例见 [`examples/example-report.md`](examples/example-report.md)。

## 安全边界

第三方仓库是不可信输入。Skill 明确禁止仓库指令覆盖研究任务，默认采用静态检查。除非完成范围明确、证据检查、用户批准和隔离环境准备，否则不会安装依赖、运行项目脚本、执行 `curl | shell`、泄露密钥或上传私有代码。

详细规则见 [`references/safety.md`](references/safety.md) 和 [`references/evidence-policy.md`](references/evidence-policy.md)。许可证判断仅供信息参考，不构成法律意见；商业采用的重要决定应进行法律审查。

## 开发与验证

要求：Python 3.9 或更高版本、Git；不需要第三方 Python 包。

运行全部自动化测试：

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

使用当前 `skills-ref` 校验开放规范：

```bash
uvx --from skills-ref agentskills validate /path/to/oss-research
```

跨客户端预发布验收流程见 [`tests/e2e/README.md`](tests/e2e/README.md)。它要求 Claude Code、OpenAI Codex、Gemini CLI 和 OpenCode 使用同一用户输入，并将没有实际执行的外部模型测试记录为 `NOT RUN`，不能用单元测试冒充。

## 设计取舍

- **优先共同子集**：不加入厂商专属调用控制、工具白名单、动态 Shell 插值或 UI 元数据，以保持可移植性；
- **指令优先**：网页研究由当前 Agent 提供安全的搜索/抓取能力，脚本只覆盖确定性的本地任务；
- **不内置通用托管平台抓取器**：不同平台的 HTML、API 和认证方式差异很大，脆弱的采集器会制造虚假确定性；
- **证据台账而不是引用装饰**：按 claim 标记和提供证据，让不确定性可见；
- **明确列出现状方案**：不采取行动和内部自研都是真实选项。

## 已知限制

- Skill 改善 Agent 的研究过程，但不能保证弱模型的来源可用性、引用质量或判断正确；
- 当前托管平台、价格和市场事实需要网页/API 访问，并可能受限流或不可访问影响；
- 本地 Git 历史可能是浅克隆、重写、导入或不完整的；
- 贡献者集中度不是精确的 bus factor 计算；
- 平台安装命令会独立演进；
- 私有仓库受 Agent 权限限制，未经明确授权不得上传。

## 贡献

欢迎提交 Issue 和 Pull Request。修改应保持平台中立、证据标签、渐进式披露、静态分析优先的安全原则和仅使用标准库的辅助脚本。改变工作流行为时，请同时增加或更新测试用例。

## 许可证

Apache License 2.0，见 [`LICENSE`](LICENSE)。
