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

## TODO-003：完成 OpenCode Umami E2E

### 目标

获得第一份可评分的 OpenCode 完整 E2E 报告。

### 当前阻塞

之前免费 Provider 连续出现：

`Rate limit exceeded`

### 执行内容

更换具有可用额度的 Provider / Model。

不要为了 Provider 限流修改 `oss-research`。

执行标准 Umami Smoke Prompt。

### 验收标准

必须：

* OpenCode 成功生成完整报告；
* Skill Discovery 有明确证据；
* Activation 能确认时记录；
* 完成 14 项评分；
* 完成事实审计；
* 记录环境污染风险；
* 没有执行目标项目代码。

---

## TODO-004：重新执行四客户端 Umami Smoke Gate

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

## TODO-110：验证并解决安全公告研究缺陷

### 触发条件

只有满足以下任一情况才能执行本任务：

* Claude 精确复跑再次出现；
* 其他模型出现同类错误；
* 有明确证据证明当前 Skill 方法论存在缺口。

不要因为一次随机输出直接修改 Skill。

### 待验证假设

当前 Skill 对以下情况可能约束不足：

`最新 Release 发布之后又出现新的 Security Advisory`

### 如果确认存在问题

候选改进：

1. 必须检查晚于 Latest Release 的安全公告；
2. 必须读取 affected versions；
3. 必须读取 patched versions；
4. 不允许因为存在更高版本号就推断漏洞已修复；
5. 对影响当前版本的未修复 High / Critical Advisory 必须进入生产采用结论。

### 验收标准

* 有明确复现证据；
* 修改保持最小化；
* 增加 Regression Test；
* 25 个以上原有测试继续通过；
* 对应真实 E2E 改善；
* 不允许增加 Umami 专用规则。

---

## TODO-111：降低 Token / Context 消耗

### 目标

降低重复研究成本，同时保持报告质量。

### 当前证据

Codex Umami E2E：

约 `404 万 input tokens`

Claude / DeepSeek：

也存在较多搜索和多轮调用。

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

## TODO-112：验证四客户端 Skill 触发边界

### 目标

避免：

用户只贴一个 GitHub 地址问简单问题时，`oss-research` 也自动运行完整研究。

### SHOULD TRIGGER

例如：

`我正在考虑生产环境采用这个项目，它解决什么问题，有哪些主要替代方案，什么情况下应该选择它？`

### SHOULD NOT TRIGGER

例如：

* 这个项目主要使用什么语言？
* 这个项目怎么安装？
* 帮我解释这个函数。
* 修复这个 Issue。
* 跑一下测试。

### 客户端

全部验证：

* Claude Code
* Codex
* Gemini CLI
* OpenCode

### 验收标准

分别记录：

* 正确触发；
* 未触发；
* Over-triggering；
* Under-triggering。

只有存在可靠证据时才能修改 Skill description。

---

# P2：发布工程

## TODO-201：增加 CI

### 目标

让 GitHub 自动验证项目。

### 建议环境

Python：

* 3.9
* 当前最新稳定版本

操作系统尽可能覆盖：

* Linux
* macOS
* Windows

### CI 至少运行

* Unit Test
* Skill Contract Test
* Helper Script Test
* Agent Skills Validation

### 验收标准

* CI 文件进入 Git；
* GitHub Actions 真正执行成功；
* 不增加无必要运行时依赖。

---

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

---

# P2：可选增强

## TODO-210：评估托管平台 Metadata Adapter

### 目标

评估是否值得增加：

* GitHub
* GitLab
* Gitee

可选 Metadata Adapter。

### 约束

Adapter 永远不能成为核心 Skill 的强制依赖。

无 API、无 Token 时：

`oss-research`

必须仍然可以工作。

### 验收标准

先输出设计决策。

只有证明：

* 能提高可靠性；
* 或显著降低 Token；
* 或提高数据准确度；

才允许实现。

---

## TODO-211：增加更多真实 Benchmark 项目

未来可考虑：

* Database
* AI Agent Framework
* Observability
* Infrastructure
* Security
* Open Core
* License 争议项目
* 被收购项目
* 停止维护项目
* 快速增长的小众项目

原则：

每增加一个项目，都必须对应一种新的 Failure Mode。

不要为了增加 Benchmark 数量机械增加项目。
