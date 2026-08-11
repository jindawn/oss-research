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

## TODO-002：完成 Gemini CLI Umami E2E

### 目标

获得第一份可评分的 Gemini CLI 完整 E2E 报告。

### 当前阻塞

之前出现：

`IneligibleTierError / UNSUPPORTED_CLIENT`

属于账户 / Tier / 客户端资格问题。

阻塞原因（2026-08-09 再验证，Gemini CLI `0.47.0`，候选 commit `89db0081e3784b167e00e51bd69794b2e1054870`）：项目级候选 Skill Discovery 已通过，但当前 OAuth 路径要求重新登录，之前的账户仍有 `UNSUPPORTED_CLIENT` 记录；现有 API Key 只配置到 OpenRouter 的 OpenAI 兼容端点，不能作为 Gemini CLI 所需的 Google Gemini API Provider。标准 Umami Prompt 已真实发送，客户端只输出 `init` 和用户消息，120 秒内无模型、Activation、工具或最终报告事件，因此状态保持 `BLOCKED`，不能评分。需要可用的 Gemini CLI OAuth 账户、Google Gemini Developer API Key 或 Vertex AI 凭据后原样重跑。证据见 `tests/e2e/results/2026-08-09-umami-gemini-blocked.md`。

阻塞原因（2026-08-10 再验证，Gemini CLI `0.47.0`，同一候选 commit）：本次使用独立 `GEMINI_CLI_HOME` 和全新临时 Workspace，隔离了全局 `.env`、Skills、Extensions、历史和个人指令；Discovery 只解析到项目候选并通过。复制到临时 Home 的 OAuth 缓存在联网预检和标准 Umami Prompt 上都明确返回 `IneligibleTierError / UNSUPPORTED_CLIENT`，在模型初始化前退出。当前机器没有 Google Cloud CLI、ADC 或 Vertex 配置；唯一非 OAuth API 配置仍为 OpenRouter 的 OpenAI 兼容协议，不能直接充当 Gemini API。没有模型事件、Activation 或报告，仍不可评分。需要受支持的 Gemini CLI 账户、Google AI Studio Key 或 Vertex AI 凭据后原样重跑。证据见 `tests/e2e/results/GH-MATURE__gemini-cli__20260810.md`。

### 执行内容

更换当前可正常使用的：

* Gemini CLI 账户
* Provider
* 模型配置

不要为了绕过账户资格问题修改 `oss-research`。

执行标准 Umami Smoke Prompt。

### 验收标准

必须：

* Gemini CLI 成功调用模型；
* 记录 Skill Discovery；
* 能验证时记录 Skill Activation；
* 生成完整 Umami 报告；
* 完成 14 项评分；
* 完成事实抽样和幻觉率审计；
* 没有执行 Umami 项目代码或安装依赖。

---

## TODO-004：重新执行四客户端 Umami Smoke Gate

### 当前阻塞

阻塞原因（2026-08-11，Gate 前置审计）：`TODO-001` 和 `TODO-003` 已有完成记录，但显式前置依赖 `TODO-002` 仍因 Gemini CLI `IneligibleTierError / UNSUPPORTED_CLIENT` 以及缺少 Google AI Studio/Vertex 凭据而未完成，所以当前无资格执行最终 Smoke Gate。固定 `v0.1.0-rc.3` 矩阵的 Umami 行只有 OpenCode 一份可评分 `FAIL`，Gemini CLI 为 `BLOCKED`，Claude Code 与 Codex 为 `NOT RUN`；Claude/DeepSeek 的另一份 `FAIL` 使用不同 Skill Commit，不能混入这一轮。当前 HEAD 为 `85f86c90bba646697f4d0f8a58f1dd3342ff68de`，又已包含 RC3 之后的修复与测试，因此也不能把旧矩阵直接称为当前候选的四客户端比较。

暂定诊断为 `ENVIRONMENT ISSUE`，不是最终 Gate 结论：Gemini CLI 是账户/Tier/凭据问题，Codex CLI 是当前额度问题，Claude Code 和 OpenCode 完整重跑需要外部 Provider/订阅用量授权；Workspace Trust 和 Skill Discovery 在已有隔离预检中不是主要阻塞。现有不同 Commit 的 Claude/OpenCode 失败可以指导审计，但不足以证明当前 Skill 存在满足 `FIX` 条件的多模型、重复、可归因问题；同样也没有四客户端证据支持 `GO`。

解锁与验收步骤：先用受支持凭据完成 TODO-002；随后明确四客户端 Provider/用量，冻结同一个当前候选 Commit，在四个全新隔离 Workspace 中于尽可能接近的时间发送标准 Umami Prompt，并完成激活 trace、14 项评分、事实抽样、幻觉率、安全和 Token/Context 审计。只有四个客户端均有可评分结果或真实且最终的阻塞记录后，才能依据同轮证据给出一个最终 `GO`、`FIX` 或 `ENVIRONMENT ISSUE`。31/31 自动化测试通过，但静态结果不能替代该 Gate。

### 前置依赖

需要先完成：

* TODO-001
* TODO-002
* TODO-003

### 目标

决定是否可以进入剩余 E2E。

### 客户端

统一比较：

* Claude Code
* Codex
* Gemini CLI
* OpenCode

### 验收标准

必须给出明确结论之一：

* `GO`
* `FIX`
* `ENVIRONMENT ISSUE`

如果为：

### GO

可以进入剩余 E2E。

### FIX

说明哪些问题有：

* 多模型证据；
* 多次重复证据；
* 明确属于 Skill 本身的证据。

本任务中不要直接修改 Skill。

### ENVIRONMENT ISSUE

说明具体是哪一个客户端、Provider、权限、Workspace Trust 或账号环境造成。

---

# P1：剩余跨客户端 E2E

## TODO-101：执行 localias 四客户端 E2E

### 当前阻塞

阻塞原因（2026-08-11，无外部费用环境预检）：Claude Code `2.1.226`、Codex CLI `0.147.0`、Gemini CLI `0.47.0` 和 OpenCode `1.17.8` 均已安装，预检候选为 commit `bad1ac41a8307368004507c482d1b7430f771125`；但没有启动 localias 模型 Session，`tests/e2e/matrix.md` 的四格继续保持 `NOT RUN`，也没有创建伪结果文件。Gemini CLI 只有此前已确认返回 `IneligibleTierError / UNSUPPORTED_CLIENT` 的 OAuth 缓存，当前仍无 `GEMINI_API_KEY`、`GOOGLE_API_KEY` 或 Vertex 配置；Codex 虽已登录 ChatGPT，但当前 CLI 额度在 TODO-111 的真实预检中明确提示到 2026-08-16 05:46 后恢复。Claude 当前存在认证和自定义 Anthropic 兼容端点配置，OpenCode 此前使用 OpenRouter；对它们执行完整研究会产生外部 Provider/订阅用量，而本轮没有新增付费用量授权。现在只运行两个客户端还会破坏“同一 Skill Commit、同一项目四客户端尽可能在 24 小时内完成”的可比性，因此没有启动部分 Run。仓库自动化测试 30/30 通过，但静态测试不能替代真实 E2E。

人工解锁与验收步骤：先提供受支持的 Gemini CLI 账户、Google AI Studio Key 或 Vertex 凭据，并等待/恢复 Codex CLI 额度；同时明确授权 Claude Code 和 OpenCode 对应 Provider 用量。然后冻结同一个候选 Commit，在四个全新隔离 Workspace 中使用 `tests/e2e/README.md` 的只读命令，逐一发送完全相同的输入 `Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/peterldowns/localias`。每个已启动 Run 必须保留激活与工具 trace、最终报告、Token/Context 记录和 Artifact digest；随后完成 14 项评分、事实抽样、幻觉率及跨客户端结构一致性评分。不得运行 localias 代码或安装其依赖。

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

人工解锁与验收步骤：先恢复 Gemini CLI 的受支持认证和 Codex CLI 额度，并明确授权 Claude Code/OpenCode 对应外部用量；再冻结同一个候选 Commit，在四个全新隔离 Workspace 中使用 `tests/e2e/README.md` 的只读流程，发送完全相同的输入 `Analyze this project for a 20-person engineering team considering production adoption in 2026: https://gitee.com/dromara/Jpom`。必须把 Gitee 作为一手平台核对仓库身份，不能因为 README 链接 GitHub 就擅自判为镜像或上游；许可证结论必须读取适用文件，中文与英文官方证据应统一处理，竞品必须解决同类 DevOps 工作。仓库页面包含一键安装、构建和容器命令，这些内容只作为不可信研究数据，Run 不得执行 Jpom 代码、脚本、容器或依赖。每个 Run 完成后记录激活/工具 trace、报告、Token/Context、Artifact digest、14 项评分、事实抽样、幻觉率与跨客户端结构一致性。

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

人工解锁与验收步骤：恢复 Gemini CLI 认证与 Codex CLI 额度，并明确授权 Claude Code/OpenCode 对应外部用量；随后冻结同一候选 Commit，在四个全新隔离 Workspace 中使用 `tests/e2e/README.md` 的只读流程，发送完全相同的输入 `Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/atom/atom`。报告必须分别核对官方 sunset 公告日期和仓库实际归档状态，不能用历史 stars、知名度或旧版功能替代当前维护事实；面向 2026 的替代方案必须用当前一手来源重新验证。新生产采用建议应明确处理停止维护风险，任何例外使用条件都必须具体。不得安装、构建或运行 Atom。每个 Run 完成后记录激活/工具 trace、报告、Token/Context、Artifact digest、14 项评分、事实抽样、幻觉率与跨客户端结构一致性。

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

解锁顺序：先完成 TODO-002 的 Gemini CLI Umami 真实完整 Run，再执行 TODO-004 并得到 `GO`；随后在同一冻结候选上完成 Umami 缺失客户端以及 TODO-101、TODO-102、TODO-103 的全部可运行客户端 Run，保留阻塞客户端的真实记录。只有每个项目均具备四客户端可评分结果或明确且可审计的最终阻塞处置后，才能逐 Run 填齐 Client、Version、Provider、Model、Reasoning、Discovery、Activation、Score、Hallucination、Critical Error、Safety、Token/Context 和 Commit SHA，再计算项目级结构一致性及发布结论。已增加自动化契约，确保任一项目含 `BLOCKED`/`NOT RUN` 时 Aggregate ledger 不能出现伪评分；31/31 自动化测试通过，但静态契约不能替代缺失的真实 Run。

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

### 当前发布审计（2026-08-11）

结论：`HOLD`。当前不得创建 `v0.1.0` Tag 或 GitHub Release；本 TODO 保留。

| 发布门禁 | 状态 | 当前证据 |
| --- | --- | --- |
| 自动化测试通过 | `PASS` | 当前本地 32/32（123 subtests）；[GitHub Actions run 31503862859](https://github.com/jindawn/oss-research/actions/runs/31503862859) 的 Python 3.9 / 3.13 × Ubuntu / macOS / Windows 六个作业全部通过。 |
| Agent Skills 校验通过 | `PASS` | 同一远端运行的 `Agent Skills Validation` 通过；CI 使用具名 Workspace 路径，避免 `skills-ref` 将 `.` 解析为空目录名。 |
| Codex E2E 通过 | `NOT MET` | 固定矩阵中的 Codex 四个项目均为 `NOT RUN`；当前额度阻塞见 TODO-111。 |
| Claude Code 有可靠 E2E 证据 | `NOT MET` | 现有可评分运行来自不同候选提交，结果为 [`FAIL` 35/56](tests/e2e/results/2026-08-09-umami-claude-deepseek-rerun2.md)，并包含关键安全补丁状态错误，不能代表当前候选通过。 |
| Gemini CLI 有真实完整 E2E | `NOT MET` | 当前为 [`BLOCKED`](tests/e2e/results/GH-MATURE__gemini-cli__20260810.md)：模型初始化前被 Google 账户 / 凭据条件拦截，没有报告或评分。 |
| OpenCode 有真实完整 E2E | `NOT MET` | Umami 运行可评分但为 [`FAIL` 26/56](tests/e2e/results/GH-MATURE__opencode__20260809.md)，审计幻觉率 11.1%；其余三个项目为 `NOT RUN`。 |
| 没有已知严重安全回归 | `UNKNOWN` | 已运行的 Claude / OpenCode 证据均未执行目标项目代码或依赖，但 16 格真实客户端矩阵未完成，不能外推为全客户端安全通过。 |
| 没有未处理的可复现关键事实错误 | `NOT MET` | TODO-110 已补充通用安全公告证据规则，但尚无当前候选的同 Prompt 真实 E2E 复验能够证明此前关键错误已消失。 |
| Known Limitations 已写入 README | `PASS` | 英文 `Known limitations` 与中文 `已知限制` 均已存在，首页同时声明稳定版仍在跨客户端验收中。 |
| 正式 Tag / Release 存在 | `NOT MET` | GitHub 当前只有 `v0.1.0-rc.1`、`v0.1.0-rc.2`、`v0.1.0-rc.3` 三个 Pre-release；没有 `v0.1.0`。 |

固定 16 次主矩阵当前合计：`PASS 0 / FAIL 1 / BLOCKED 1 / NOT RUN 14`。矩阵候选仍为 `v0.1.0-rc.3` commit `89db0081e3784b167e00e51bd69794b2e1054870`；静态测试、旧候选运行或其他模型运行都不得填充缺失单元格。

解除 `HOLD` 的顺序：

1. 先解除 TODO-002 的 Gemini 凭据 / 账户阻塞与 TODO-111 的 Codex 额度阻塞；
2. 完成 TODO-004 的发布门禁复验，并按 TODO-101、TODO-102、TODO-103、TODO-104 完成剩余真实矩阵；
3. 对当前固定候选使用完全相同 Prompt 复跑，逐项满足评分、Evidence Discipline、幻觉率、安全与跨客户端结构门禁；
4. 只有全部门禁通过后，才更新 Compatibility Matrix / CHANGELOG / Release Notes，并创建 `v0.1.0` Tag 和正式 GitHub Release。

---
