# Metadata Adapter 设计决策

[English](metadata-adapter-decision.md)

状态：**DEFER — v0.1.0 暂不实现**

决策日期：2026-08-11

范围：`TODO-210`；GitHub、GitLab 和 Gitee 仓库元数据

## 决策

v0.1.0 不增加托管平台 Metadata Adapter。继续只把 `normalize_repo_url.py` 和 `collect_local_metrics.py` 作为确定性辅助脚本。Agent 可以通过客户端已有能力使用托管平台的公开 API；但 API、Token 或网络不可用时，核心 Skill 必须仍能依靠仓库页面、本地 Git 或用户提供的内容工作。

Adapter 方案有潜在价值，但现有证据不能证明 `TODO-210` 的任何实施验收条件：

- 结构化响应可能提高字段精度，但没有跨平台事实审计证明总体准确度得到提升；
- 更小的 HTTP 响应只是 Token 使用量的替代指标，不是真实客户端 Token 基准；
- 现有 trace 证明存在重复研究，但没有隔离出 Adapter 能消除多少开销；
- 匿名 API 限流，以及不同平台和版本的差异，会引入新的失败模式。

现在实施会增加网络、认证、Schema 归一化、限流和密钥处理逻辑，却没有可证实的发布收益。

## 已审查证据

### 仓库与 E2E 证据

- 当前辅助脚本与托管平台解耦且可离线运行。`normalize_repo_url.py` 能识别已知平台，但不会把含糊的简写默认归到 GitHub；`collect_local_metrics.py` 仅读取本地 Git，不执行目标代码，也不访问网络。
- Codex Umami trace 在多轮研究中累计使用 4,044,140 input tokens。Claude/DeepSeek trace 使用 30 次搜索和 90 次页面读取，其中包含重复 URL。这能证明效率问题存在，但不能证明托管平台元数据是主要原因。
- 已评分的 OpenCode Umami 基线只使用一个提取后为 20,555 字符的 GitHub 页面，仍以 26/56 未通过证据深度门槛。仅用更小的元数据替换该页面，不能补充产品、问题、安全或竞品证据。参见[评分结果](../tests/e2e/results/GH-MATURE__opencode__20260809.md)。

### 官方 API 能力

| 平台 | 公开项目匿名访问 | 有用的确定性字段 | 主要限制 |
| --- | --- | --- | --- |
| GitHub | 公开仓库端点无需认证即可使用。 | 身份、所有者、归档状态、时间戳、默认分支、许可证描述、star/fork、issue 数量和相关端点 URL。 | 匿名 REST 访问按来源 IP 限制为每小时 60 次；普通认证额度为每小时 5,000 次。本次评估期间匿名额度已经耗尽。 |
| GitLab | `GET /projects/:id` 支持匿名访问公开项目。 | Namespace、可见性、归档状态、默认分支、时间戳、star/fork、topic 和可选许可证数据。 | 返回字段取决于权限；项目统计信息需要具备相应角色的认证用户。自托管版本和管理员配置的限额不一致。 |
| Gitee | 匿名直接请求 `GET /api/v5/repos/dromara/Jpom` 返回 `200 OK`。 | 身份、所有者/Namespace、许可证字符串、语言、默认分支、时间戳、star/fork/watcher、issue 和相关端点 URL。 | 探测响应显示每小时 60 次请求限制。API v5 字段语义与 GitHub/GitLab 不同，官方交互式文档也不适合无人值守的 Schema 发现。 |

官方参考：

- [GitHub 仓库端点](https://docs.github.com/en/rest/repos/repos#get-a-repository)
- [GitHub REST 限流](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)
- [GitLab Projects API](https://docs.gitlab.com/api/projects/#retrieve-a-project)
- [GitLab REST 认证](https://docs.gitlab.com/api/rest/authentication/)
- [Gitee API v5 文档](https://gitee.com/api/v5/swagger)

### 响应大小探测

以下未认证只读探测执行于 2026-08-11。数值为响应字节数，不是 Token：

| 平台 | 仓库 API | 仓库 HTML | 观察结果 |
| --- | ---: | ---: | --- |
| GitHub | 未测得：请求返回匿名限流错误 | 355,634 | 额度耗尽证明必须提供回退路径。 |
| GitLab | 1,220 | 59,241 | API 响应明显更小。 |
| Gitee | 6,779 | 26,646 | API 响应更小，并提供结构化许可证和活跃度字段。 |

这些字节差异足以支持未来开展受控实验，但不能证明模型 Context 得到节省，因为真实客户端可能以不同方式提取、缓存、截断或总结页面。

## 方案比较

| 方案 | 决策 | 原因 |
| --- | --- | --- |
| 立即增加三个 Adapter | 拒绝 | 没有真实客户端前后对照证据；维护和语义归一化风险最高。 |
| 只增加 GitHub Adapter | 拒绝 | 违背跨平台目标，而且优化的是客户端工具支持最成熟的平台。 |
| 增加统一的跨平台 Schema | 拒绝 | 名称相似的字段在不同平台之间不保证语义等价。 |
| 保留由客户端按需使用 API | **v0.1.0 采用** | 保持可移植和零依赖，同时允许条件具备时使用当前一手证据。 |
| 受控基准完成后重新评估 | 保留 | 只有可测量收益且证据质量不回退时才值得实施。 |

## 未来重新考虑时的必要契约

未来 Adapter 必须保持可选，并满足以下全部要求：

1. 在带版本的公共 Envelope 后使用各平台独立 Collector；保留平台原始字段，不暗示指标具有虚假的等价性。
2. 默认只使用公开数据。可选 Token 只能从文档说明的环境变量读取，不能出现在命令参数、URL、日志或输出中。
3. 设置明确的超时、响应大小上限、分页上限、限流报告和有界重试。
4. 不执行目标代码，不增加运行时依赖；优先使用标准库实现。
5. 返回结构化错误和能力限制，不能编造缺失值。
6. 必须干净回退到仓库页面、本地 Git 或 `UNKNOWN`；API 失败不能阻塞核心 Skill。
7. 身份、许可证、归档状态、活跃度和流行度必须保留为独立来源字段，不能自动计算项目健康度。

## 实施证据门槛

只有完成受控 A/B 基准后才能重启实施。对照必须使用相同客户端、模型、Prompt、Skill Commit、项目和评分流程，分别在有、无 Adapter 条件下运行；至少覆盖 GitHub 和 Gitee，并同时满足：

- 原生 input 加 cache Token 中位数至少降低 20%；客户端没有原生 Token 数据时，托管平台元数据页面调用数至少降低 30%；
- Repository Intelligence、Evidence Discipline、信息时效性、安全性和总分均不下降；
- 经审计的幻觉率不增加；
- 无 Token 运行成功，API 限流时明确回退；
- 不泄露凭据，不增加新的强制依赖。

在这些门槛通过前，Adapter 仍是暂缓实验，不属于发布范围。
