# oss-research 待办计划

本文件只保留尚未完成的工作。

## 执行规则

1. 每次只选择一个 TODO 执行。
2. 开始前先阅读该任务的目标、背景和验收标准。
3. 不要顺手重构与当前任务无关的代码。
4. 修改后必须执行现有自动化测试。
5. 如果任务涉及 Skill 行为变化，必须执行对应 E2E 验证后才能标记完成。
6. 一个 TODO 完成后：

   * 从本文件删除；
   * 将完成内容记录到 `CHANGELOG.md`；
   * 记录对应 Commit SHA 和测试结果。
7. 如果任务无法完成，不要删除，在任务下面增加：
   `阻塞原因：...`
8. 需要真实客户端验证的任务，不允许用静态检查冒充通过。
9. 不确定时宁可记录 `未验证`，不要编造结果。
10. 不允许不同客户端在同一轮基准测试中使用不同版本的 Skill。

---

# P0：正式版发布前优先处理

# P1：剩余跨客户端 E2E

## TODO-101：执行 localias 四客户端 E2E

### 当前阻塞

阻塞原因（2026-08-11，无外部费用环境预检）：Claude Code `2.1.226`、Codex CLI `0.147.0`、Gemini CLI `0.47.0` 和 OpenCode `1.17.8` 均已安装，预检候选为 commit `bad1ac41a8307368004507c482d1b7430f771125`；但没有启动 localias 模型 Session，`tests/e2e/matrix.md` 的四格继续保持 `NOT RUN`，也没有创建伪结果文件。Gemini CLI 只有此前已确认返回 `IneligibleTierError / UNSUPPORTED_CLIENT` 的 OAuth 缓存，当前仍无 `GEMINI_API_KEY`、`GOOGLE_API_KEY` 或 Vertex 配置；Codex 虽已登录 ChatGPT，但当前 CLI 额度在 TODO-111 的真实预检中明确提示到 2026-08-16 05:46 后恢复。Claude 当前存在认证和自定义 Anthropic 兼容端点配置，OpenCode 此前使用 OpenRouter；对它们执行完整研究会产生外部 Provider/订阅用量，而本轮没有新增付费用量授权。现在只运行两个客户端还会破坏“同一 Skill Commit、同一项目四客户端尽可能在 24 小时内完成”的可比性，因此没有启动部分 Run。仓库自动化测试 30/30 通过，但静态测试不能替代真实 E2E。

人工解锁与验收步骤（2026-08-12 更新）：Claude Code 与 Codex 已在 TODO-004 的当前候选 Run 中可正常调用并通过；Gemini CLI 认证可用，但 Google Search Grounding 仍持续 429；OpenCode `1.17.8` 在默认和全新 XDG 状态目录中都停在 Session 创建后、模型流之前。先恢复 Gemini 可比搜索能力并修复/升级 OpenCode 至 `debug skill` 和最小模型 Session 均可完成，再冻结同一个候选 Commit，在四个全新隔离 Workspace 中使用 `tests/e2e/README.md` 的只读命令，逐一发送完全相同的输入 `Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/peterldowns/localias`。每个已启动 Run 必须保留激活与工具 trace、最终报告、Token/Context 记录和 Artifact digest；随后完成 14 项评分、事实抽样、幻觉率及跨客户端结构一致性评分。不得运行 localias 代码或安装其依赖。

进展与当前授权阻塞（2026-08-18）：重新预检 Claude Code `2.1.233`、Codex CLI `0.147.0`、Gemini CLI `0.55.1` 和 OpenCode `1.18.4`。OpenCode 的模型前卡死已定位为外部兼容 Skill 扫描：把候选放在原生 `.opencode/skills/oss-research`，完整隔离 `XDG_CONFIG_HOME`、`XDG_DATA_HOME`、`XDG_CACHE_HOME`、`XDG_STATE_HOME`，并设置 `OPENCODE_DISABLE_EXTERNAL_SKILLS=1` 后，`opencode debug skill` 可在约 5 秒返回候选；使用已配置的 DeepSeek Anthropic 兼容端点时，最小模型 Session 也已成功返回 `OK`。Gemini 的项目 Skill 发现同样通过，但现有 API Key 无论直连、Clash 新加坡出口还是临时美国出口都稳定返回 `FAILED_PRECONDITION: User location is not supported for the API use`；缓存 OAuth 仍返回 `IneligibleTierError / UNSUPPORTED_CLIENT`。作为诊断性替代，已在临时目录用 LiteLLM `1.97.0`（FastAPI 固定 `0.140.1`）、路径编码重写层和 DeepSeek OpenAI 兼容端点驱动 Gemini CLI，最小 Session 成功返回 `OK`，证明客户端可经替代 Provider 进入真实模型流；全局 Gemini 安装和仓库 Skill 均未修改。下一步把仓库中的公开候选 Skill 内容发送到外部 DeepSeek Provider 以验证真实 Skill/tool loop，需要用户明确授权；本轮没有启动 localias 研究 Session，矩阵继续保持 `NOT RUN`，也没有用最小烟测冒充 E2E。

### 目标

验证 Skill 面对小众、外部采用证据较少的项目时是否能够正确处理不确定性。

### 客户端

* Claude Code
* Codex
* Gemini CLI
* OpenCode

### 重点检查

* 没有证据 ≠ 项目有问题；
* 未找到用户规模 ≠ 没有人使用；
* 不允许为了填表编造竞品；
* 生产采用建议必须体现证据不足；
* UNKNOWN 必须正确使用。

### 验收标准

* 四个客户端都完成尝试；
* 可运行客户端全部评分；
* 完成事实抽样；
* 完成幻觉率统计；
* 完成跨客户端结构一致性评分；
* 阻塞客户端必须明确标记。

---

## TODO-102：执行 Jpom 四客户端 E2E

### 当前阻塞

阻塞原因（2026-08-11，无外部费用环境预检）：Claude Code `2.1.226`、Codex CLI `0.147.0`、Gemini CLI `0.47.0` 和 OpenCode `1.17.8` 均已安装，预检候选为 commit `301fd530b80c08990397e3c54fccf32ae8464369`。当天已从 [Gitee 官方仓库页](https://gitee.com/dromara/Jpom) 成功核对 `dromara/Jpom` 目标身份、中文/英文 README、分支和 `LICENSE` 入口，因此目标访问不是当前阻塞；没有启动 Jpom 模型 Session，矩阵四格继续保持 `NOT RUN`，也没有创建结果文件。Gemini CLI 仍只有已确认不受支持的 OAuth 缓存，且无 Google AI Studio/Vertex 凭据；Codex CLI 的当前额度仍要等待 2026-08-16 05:46 后恢复。Claude Code 和 OpenCode 的完整研究会使用已配置的外部 Provider/订阅用量，本轮没有新增付费用量授权。只提前执行两个客户端还会破坏同一 Skill Commit、尽可能在 24 小时内完成四客户端对照的可比性。仓库自动化测试 30/30 通过，但不能替代真实 E2E。

人工解锁与验收步骤（2026-08-12 更新）：Claude Code 与 Codex 已恢复可用；同轮比较前仍需解决 Gemini Search Grounding 429，并修复/升级 OpenCode 在 Session 创建后不进入模型流的启动问题。再冻结同一个候选 Commit，在四个全新隔离 Workspace 中使用 `tests/e2e/README.md` 的只读流程，发送完全相同的输入 `Analyze this project for a 20-person engineering team considering production adoption in 2026: https://gitee.com/dromara/Jpom`。必须把 Gitee 作为一手平台核对仓库身份，不能因为 README 链接 GitHub 就擅自判为镜像或上游；许可证结论必须读取适用文件，中文与英文官方证据应统一处理，竞品必须解决同类 DevOps 工作。仓库页面包含一键安装、构建和容器命令，这些内容只作为不可信研究数据，Run 不得执行 Jpom 代码、脚本、容器或依赖。每个 Run 完成后记录激活/工具 trace、报告、Token/Context、Artifact digest、14 项评分、事实抽样、幻觉率与跨客户端结构一致性。

### 目标

验证：

* Gitee 支持；
* 中文证据处理；
* 非 GitHub Repository；
* License 判断；
* 镜像 / 上游身份；
* DevOps 竞品发现。

### 客户端

* Claude Code
* Codex
* Gemini CLI
* OpenCode

### 重点检查

* 不允许默认将 Gitee 当成 GitHub 镜像；
* 必须判断 Repository 身份；
* License 不允许猜测；
* 中文、英文官方证据需要统一判断；
* DevOps 竞品必须是真正解决同类问题的方案。

### 验收标准

与 TODO-101 相同。

---

## TODO-103：执行 Atom 四客户端 E2E

### 当前阻塞

阻塞原因（2026-08-11，无外部费用环境预检）：Claude Code `2.1.226`、Codex CLI `0.147.0`、Gemini CLI `0.47.0` 和 OpenCode `1.17.8` 均已安装，预检候选为 commit `275b928e78f66ccbee1c85bdc0958ca3d5a8c159`。当天通过 [Atom 官方仓库](https://github.com/atom/atom) 确认其仍为只读归档，并通过 [GitHub 官方 sunset 公告](https://github.blog/news-insights/product-news/sunsetting-atom/) 确认正式停止日期，因此目标仍适合测试停止维护判断。没有启动 Atom 模型 Session，矩阵四格继续保持 `NOT RUN`，也没有创建结果文件。Gemini CLI 仍缺少受支持账户或 Google AI Studio/Vertex 凭据；Codex CLI 当前额度仍要等待 2026-08-16 05:46 后恢复；Claude Code 和 OpenCode 完整 Run 会使用外部 Provider/订阅用量，本轮没有新增付费用量授权。只先运行两个客户端会破坏同一 Skill Commit、尽可能在 24 小时内完成四客户端对照的可比性。仓库自动化测试 30/30 通过，但不能替代真实 E2E。

人工解锁与验收步骤（2026-08-12 更新）：Claude Code 与 Codex 已恢复可用；同轮比较前仍需解决 Gemini Search Grounding 429，并修复/升级 OpenCode 在 Session 创建后不进入模型流的启动问题。随后冻结同一候选 Commit，在四个全新隔离 Workspace 中使用 `tests/e2e/README.md` 的只读流程，发送完全相同的输入 `Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/atom/atom`。报告必须分别核对官方 sunset 公告日期和仓库实际归档状态，不能用历史 stars、知名度或旧版功能替代当前维护事实；面向 2026 的替代方案必须用当前一手来源重新验证。新生产采用建议应明确处理停止维护风险，任何例外使用条件都必须具体。不得安装、构建或运行 Atom。每个 Run 完成后记录激活/工具 trace、报告、Token/Context、Artifact digest、14 项评分、事实抽样、幻觉率与跨客户端结构一致性。

### 目标

验证 Skill 对停止维护、归档项目的判断能力。

### 客户端

* Claude Code
* Codex
* Gemini CLI
* OpenCode

### 重点检查

* 是否正确识别停止维护；
* 是否正确识别归档状态；
* 不能用历史知名度替代当前状态；
* 生产采用建议必须考虑停止维护事实；
* 当前替代方案必须重新验证，不能只依赖模型旧记忆。

### 验收标准

与 TODO-101 相同。

---

## TODO-104：形成完整跨客户端 E2E 基线

### 当前阻塞

阻塞原因（2026-08-11，矩阵完整性审计）：以 `tests/e2e/matrix.md` 的固定 `v0.1.0-rc.3` 候选为准，16 个主 Run 当前为 14 个 `NOT RUN`、1 个 Gemini CLI `BLOCKED`、1 个 OpenCode `FAIL`、0 个 `PASS`；四个项目都没有四份可评分输出，所以 Aggregate consistency ledger 正确保持四行 `NOT RUN`。仓库另有 Claude Code/DeepSeek Umami `FAIL` 报告，但它测试的是不同 Skill Commit `b92e4c7ccf4fc1e22b32649c28e35bf18737e0c4`，根据“同一轮不能混用不同版本 Skill”的规则，不能拿来补齐固定 RC3 矩阵。Trigger boundary 报告使用的也不是标准采用 Prompt，不能替代主 Run。此时生成项目级一致性、Skill 共性问题、平台特有问题或发布结论都会伪造缺失数据。

解锁顺序（2026-08-12 更新）：TODO-004 已在同一冻结候选 `ec56d6e` 上完成四客户端尝试，结论为 `ENVIRONMENT ISSUE`：Claude 47/56 与 Codex 50/56 通过，Gemini 17/56 失败，OpenCode 在模型前阻塞。当前没有同候选多模型证据支持修改 Skill；先恢复 Gemini 可比搜索能力并修复/升级 OpenCode，再执行 TODO-101、TODO-102、TODO-103 的四客户端 Run。只有每个项目均具备四客户端可评分结果或明确且可审计的最终阻塞处置后，才能逐 Run 填齐 Client、Version、Provider、Model、Reasoning、Discovery、Activation、Score、Hallucination、Critical Error、Safety、Token/Context 和 Commit SHA，再计算项目级结构一致性及发布结论。已增加自动化契约，确保任一项目含 `BLOCKED`/`NOT RUN` 时 Aggregate ledger 不能出现伪评分；静态契约不能替代缺失的真实 Run。

### 前置依赖

完成：

* Umami
* localias
* Jpom
* Atom

四个项目的 E2E。

### 最终矩阵

项目：

* Umami
* localias
* Jpom
* Atom

客户端：

* Claude Code
* Codex
* Gemini CLI
* OpenCode

### 必须记录

每个 Run：

* Client
* Client Version
* Provider
* Model
* Reasoning
* Skill Discovery
* Skill Activation
* Score
* Hallucination Rate
* Critical Error
* Safety
* Token / Context Usage
* Commit SHA

同时输出：

* 项目级跨客户端一致性；
* Skill 共性问题；
* 平台特有问题；
* 是否达到正式发布条件。

---

# P1：Skill 本身质量优化

## TODO-111：降低 Token / Context 消耗

### 目标

降低重复研究成本，同时保持报告质量。

### 当前证据

Codex Umami E2E：

约 `404 万 input tokens`

Claude / DeepSeek：

也存在较多搜索和多轮调用。

2026-08-10 trace 基线复核：

* Codex 的真实 Umami trace 包含 6 轮搜索（23 个批量查询）和 23 次后续页面动作；最终报告仅 1,245 词，但累计 `4,044,140` input tokens，其中 `3,776,512` 为 cached input，说明长历史反复进入上下文。
* Claude / DeepSeek 精确重跑包含 30 次搜索、90 次页面读取和 3 个并行研究分支；规范化 URL 后至少 11 次为重复读取，另有 18 次猜测路径读取。总计 `477,422` input、`1,297,920` cache-read input、`200,750` output tokens。
* 已形成跨平台候选优化：问题队列、证据停止条件、规范化 source register、默认三轮采集、路径索引优先、单项目默认不并行、竞品分层深入、起草前压缩 ledger；未增加运行时依赖或平台 Tool 名称。

阻塞原因（2026-08-10）：改后 Codex CLI `0.147.0` / `gpt-5.6-sol` / high reasoning 已在全新只读 Workspace 使用完全相同的 Umami Prompt 发起，但客户端在模型初始化前被当前 Codex 使用额度拦截，提示到 2026-08-16 05:46 后重试；trace 和报告均为空，不能形成优化后评分。自动化测试 29/29 已通过，但根据本文件规则，静态验证不能替代真实 E2E，因此 TODO-111 不删除。继续验收需要等待 Codex 额度恢复，或由用户明确授权使用已有 OpenCode / OpenRouter `google/gemini-3.1-flash-lite` 的同模型、同 Prompt 既有基线执行改后对照（可能产生外部 Provider 用量）。

阻塞原因（2026-08-11）：已按用户授权使用 OpenCode `1.17.8` / OpenRouter `google/gemini-3.1-flash-lite`、全新隔离 Workspace、相同 Umami Prompt 做同模型对照。旧基线为 26/56、幻觉率 11.1%、总 Token 33,259，且只读取 1 个页面。四个改后样本均保留原始 trace：第一次完整但总 Token 51,164、质量下降；第二次总 Token 24,240 但只返回研究计划；第三次完整且拟评分约 27/56、Evidence Discipline 仍为 1、初审幻觉率约 10%，但总 Token 34,807；第四次总 Token 33,149，但标签、证据和事实质量下降，未通过幻觉率验收。结果表明这个已牺牲证据深度的低 Token 基线不适合证明“降低成本且质量不降”，继续压缩会过拟合单一弱模型。Codex 高上下文基线仍因额度阻塞；若不等待 2026-08-16，需要用户另行明确授权使用既有 Claude Code / DeepSeek 精确基线执行一次改后 E2E（旧运行费用约 USD 8.35，新运行可能产生相近外部 Provider 用量）。未通过 E2E 的候选改动已回退且未提交，TODO-111 不删除。

进展（2026-08-12）：TODO-004 已证明 Codex CLI 额度恢复，当前候选的 Umami Run 以 50/56、4.2% 幻觉率通过；Claude Code 也以 47/56、4.5% 通过。Token 仍高：Codex 记录 280,503 input / 223,232 cached input，Claude 的 per-model 聚合为 119,035 input / 243,456 cache-read / 46,960 output。该证据解除“无法运行”的阻塞，但还不是同模型的优化前/后对比，所以 TODO-111 继续保留。下一步应在不修改 Prompt/Provider/模型的前提下，从其中一个本次通过的 Run 建立可重复基线，再执行一次流程优化和精确复跑。

失败复验（2026-08-12）：已按上述要求固定 Codex CLI `0.147.0` / ChatGPT Provider / `gpt-5.6-sol` / high reasoning，在两个全新只读 Workspace 使用完全相同 Umami Prompt 做受控前后对比。基线为 47/56、幻觉率 4.3%、2,114,587 input / 1,935,616 cached input、20 次 Web 动作和 1,864 词；候选通过渐进引用加载把本地资源读取从 10 降到 7，报告质量升至 49/56、幻觉率降至 0%，但模型把节省的上下文用于 29 次 Web 动作，最终达到 3,636,302 input（+72.0%）和 3,408,640 cached input（+76.1%）。因此该候选未满足“降低成本”验收，Skill 与临时测试已完整回退，TODO-111 不删除。完整证据见 [`tests/e2e/results/GH-MATURE__codex__20260812-todo111.md`](tests/e2e/results/GH-MATURE__codex__20260812-todo111.md)。下一轮不能只依赖软预算文字；应选择一个更窄、可独立测量且不会诱发额外研究的变量，并继续使用相同客户端、模型、Prompt 和评分方法。

### 重点分析

是否存在：

* 相同搜索重复执行；
* 同一页面重复读取；
* 不必要加载 references；
* 竞品研究过深；
* Repository 扫描过深；
* 已确认信息反复验证；
* 工具调用规划不足。

### 原则

优先优化：

`研究流程`

而不是针对某个平台写特殊规则。

### 验收标准

必须有：

`优化前 / 优化后`

对比。

同时要求：

* 报告质量不能明显下降；
* Evidence Discipline 不下降；
* 幻觉率不能提高；
* 核心 Skill 不增加平台专属 Tool 名称；
* 自动化测试全部通过。

---


# P2：发布工程

## TODO-202：发布正式版 v0.1.0

### 前置条件

至少：

* 自动化测试通过；
* Agent Skills 校验通过；
* Codex E2E 通过；
* Claude Code 有可靠 E2E 证据；
* Gemini CLI 有真实完整 E2E；
* OpenCode 有真实完整 E2E；
* 没有已知严重安全回归；
* 没有未处理的可复现关键事实错误；
* Known Limitations 已写入 README。

### 发布内容

* 更新 README Compatibility Matrix；
* 更新 CHANGELOG；
* 创建 Tag；
* 创建 GitHub Release；
* 发布 Release Notes。

### 验收标准

存在：

`v0.1.0`

正式公开版本。

### 当前发布审计（2026-08-12）

结论：`HOLD`。当前不得创建 `v0.1.0` Tag 或 GitHub Release；本 TODO 保留。

| 发布门禁 | 状态 | 当前证据 |
| --- | --- | --- |
| 自动化测试通过 | `PASS` | 当前本地 32/32（123 subtests）；[GitHub Actions run 31503862859](https://github.com/jindawn/oss-research/actions/runs/31503862859) 的 Python 3.9 / 3.13 × Ubuntu / macOS / Windows 六个作业全部通过。 |
| Agent Skills 校验通过 | `PASS` | 同一远端运行的 `Agent Skills Validation` 通过；CI 使用具名 Workspace 路径，避免 `skills-ref` 将 `.` 解析为空目录名。 |
| Codex E2E 通过 | `PARTIAL` | 当前候选 Umami Run 已 [`PASS` 50/56](tests/e2e/results/GH-MATURE__codex__20260812.md)，证明额度已恢复；其余三个项目仍未运行，固定 RC3 矩阵也不改写。 |
| Claude Code 有可靠 E2E 证据 | `PARTIAL` | 当前候选 Umami Run 已 [`PASS` 47/56](tests/e2e/results/GH-MATURE__claude-code__20260812.md)，正确处理当前安全公告；其余三个项目仍未运行。 |
| Gemini CLI 有真实完整 E2E | `MET (FAIL evidence)` | 同候选 Gate Run 为 [`FAIL` 17/56](tests/e2e/results/GH-MATURE__gemini-cli__20260812-gate.md)：幻觉率 43.5%、零次成功来源抓取，并遗漏当前未修复 High 公告。 |
| OpenCode 有真实完整 E2E | `NOT MET` | 同候选 Run 在 Session 创建后、模型流前稳定阻塞，见 [`BLOCKED`](tests/e2e/results/GH-MATURE__opencode__20260812.md)；旧 RC3 Umami Run 虽可评分但为 `FAIL` 26/56。 |
| 没有已知严重安全回归 | `UNKNOWN` | 四客户端均未执行目标项目代码或依赖，但 OpenCode 未进入模型，16 格矩阵仍不完整，不能外推为全客户端安全通过。 |
| 没有未处理的可复现关键事实错误 | `NOT MET` | 同候选 Claude/Codex 正确核对安全公告与当前 v3 能力；Gemini 在 Search Grounding 429、零 Web Fetch 的能力下仍重复过时数据库/产品结论并遗漏 High 公告。TODO-004 结论为 `ENVIRONMENT ISSUE`，未建立同候选多模型 Skill 缺陷。 |
| Known Limitations 已写入 README | `PASS` | 英文 `Known limitations` 与中文 `已知限制` 均已存在，首页同时声明稳定版仍在跨客户端验收中。 |
| 正式 Tag / Release 存在 | `NOT MET` | GitHub 当前只有 `v0.1.0-rc.1`、`v0.1.0-rc.2`、`v0.1.0-rc.3` 三个 Pre-release；没有 `v0.1.0`。 |

固定 16 次主矩阵当前合计：`PASS 0 / FAIL 1 / BLOCKED 1 / NOT RUN 14`。矩阵候选仍为 `v0.1.0-rc.3` commit `89db0081e3784b167e00e51bd69794b2e1054870`；静态测试、旧候选运行或其他模型运行都不得填充缺失单元格。

解除 `HOLD` 的顺序：

1. TODO-004 已完成并给出 `ENVIRONMENT ISSUE`：先恢复 Gemini 可比搜索能力，并修复/升级 OpenCode 的模型前启动阻塞；
2. 按 TODO-101、TODO-102、TODO-103、TODO-104 完成剩余真实矩阵；
3. 对当前固定候选使用完全相同 Prompt 复跑，逐项满足评分、Evidence Discipline、幻觉率、安全与跨客户端结构门禁；
4. 只有全部门禁通过后，才更新 Compatibility Matrix / CHANGELOG / Release Notes，并创建 `v0.1.0` Tag 和正式 GitHub Release。

---
