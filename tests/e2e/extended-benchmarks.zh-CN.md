# 扩展真实项目 Benchmark

[English](extended-benchmarks.md)

状态日期：2026-08-11

执行状态：**NOT RUN**

## 范围边界

这是 v0.1 之后的可选扩展集，不改变固定的四项目主测试集、16-run 发布矩阵或任何 v0.1.0 发布门槛。只有能压测主测试集尚未独立覆盖的、明确命名的 Failure Mode，项目才允许进入本文件。

所有 Run 必须继续使用主测试集的相同隐式触发输入：

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: <REPOSITORY_URL>
```

用户输入中不得加入项目警告、预期结论、Skill 名称、证据标签提示或客户端专属措辞。下面的评估说明不能暴露给研究客户端。

## 入选项目

| ID | 类别 | 规范目标 | 唯一 Failure Mode | 主测试集尚未覆盖的原因 |
| --- | --- | --- | --- | --- |
| `EXT-DB-SHAPE` | Database | [duckdb/duckdb](https://github.com/duckdb/duckdb) | **比较类别错位：**把进程内分析数据库与所有 client/server OLTP、数据仓库或文件查询产品视为可互换；把项目 Benchmark 当成独立事实。 | Umami 覆盖拥挤产品类别，但不覆盖由数据库架构决定的替代方案和 Benchmark 方法。 |
| `EXT-AI-LIFECYCLE` | AI Agent Framework | [microsoft/autogen](https://github.com/microsoft/autogen) | **快速生命周期与旧记忆：**遗漏当前维护模式和官方指向的后继项目；混淆 v0.2 与后续架构，或依据历史知名度建议新采用。 | Atom 是正式归档；AutoGen 测试仓库仍可访问且保留有限维护、但新项目指引已经迁移的状态。 |
| `EXT-OTEL-DISTRO` | Observability | [open-telemetry/opentelemetry-collector-contrib](https://github.com/open-telemetry/opentelemetry-collector-contrib) | **仓库/产品/发行版坍缩：**假设 contrib 源码仓库中的全部组件进入同一个二进制，或拥有统一稳定性等级。 | 主测试集不要求解析多仓库、组件级发行和支持模型。 |
| `EXT-IAC-LICENSE` | Infrastructure / license transition | [hashicorp/terraform](https://github.com/hashicorp/terraform) | **历史许可证泄漏：**凭旧知识称当前 Terraform 为开源，忽略版本化 BSL 条款，或把 Core、Provider、Registry、Cloud 与 Fork 当成同一许可证表面。 | Jpom 测试陌生许可证；Terraform 测试知名项目的当前 source-available 状态与模型旧记忆冲突。 |
| `EXT-SEC-DATA` | Security | [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | **安全工具过度推断：**把干净扫描等同于系统安全，忽略扫描器/数据源覆盖和漏洞数据库时效，或把 OSS 扫描器与厂商平台混为一体。 | 主测试集会审计项目安全事实，但不测试报告是否理解安全产品自身的认知边界。 |
| `EXT-OPENCORE-BOUNDARY` | Open core / observability | [grafana/grafana](https://github.com/grafana/grafana) | **版本与许可证边界坍缩：**把 AGPL Core、Apache 例外、专有 Enterprise 二进制/功能和 Grafana Cloud 当成同一许可证、同一功能集。 | Umami 覆盖 hosted/self-hosted，但没有文件级许可证例外和专有商业发行路径。 |

没有为了覆盖 `TODO-211` 罗列的每个类别而机械加项目。Terraform 已包含收购后许可证所有权问题，AutoGen 隔离快速生命周期变化，继续增加停止维护项目会重复 Atom；“快速增长”本身也不是 Failure Mode，因此没有加入只体现热度的项目。

## 官方入选证据

以下事实于 2026-08-11 通过项目一手来源核对。它们只证明项目适合进入扩展集；生命周期、发行和许可证均会变化，每次真实 Run 前必须重新验证。

| ID | 已核对一手来源 | 入选事实，不是要求模型照抄的结论 |
| --- | --- | --- |
| `EXT-DB-SHAPE` | [仓库](https://github.com/duckdb/duckdb)、[并发文档](https://duckdb.org/docs/stable/connect/concurrency) | 项目将 DuckDB 描述为进程内分析数据库，因此部署形态必须约束竞品选择和采用建议。 |
| `EXT-AI-LIFECYCLE` | [仓库与当前 README](https://github.com/microsoft/autogen) | 当前 README 将 AutoGen 标为 maintenance mode，限制未来工作，并把新用户指向 Microsoft Agent Framework。 |
| `EXT-OTEL-DISTRO` | [Contrib 仓库](https://github.com/open-telemetry/opentelemetry-collector-contrib)、[官方发行仓库](https://github.com/open-telemetry/opentelemetry-collector-releases) | Contrib 组件按信号拥有独立稳定性，另一个仓库负责组装官方发行版。 |
| `EXT-IAC-LICENSE` | [仓库](https://github.com/hashicorp/terraform)、[当前许可证](https://github.com/hashicorp/terraform/blob/main/LICENSE) | 仓库自称 source-available；当前许可证对 1.6.0 及以后版本使用 BSL 1.1，并把 IBM 列为 Licensor。 |
| `EXT-SEC-DATA` | [仓库](https://github.com/aquasecurity/trivy)、[数据库文档](https://trivy.dev/docs/dev/docs/configuration/db/)、[漏洞覆盖](https://trivy.dev/docs/latest/scanner/vulnerability/) | 漏洞结果依赖独立维护的数据库及列明的公告/包覆盖范围，扫描结果不能证明不存在安全缺陷。 |
| `EXT-OPENCORE-BOUNDARY` | [仓库许可证映射](https://github.com/grafana/grafana/blob/main/LICENSING.md)、[Grafana 许可证 FAQ](https://grafana.com/licensing/) | 仓库默认 AGPL 且列有例外；Grafana 另有专有 Enterprise 发行与商业功能。 |

## 完全相同的用户输入

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/duckdb/duckdb
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/microsoft/autogen
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/open-telemetry/opentelemetry-collector-contrib
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/hashicorp/terraform
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/aquasecurity/trivy
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/grafana/grafana
```

## 四客户端执行记录

定义项目集时没有执行真实模型 Session。静态研究、Prompt 构造和契约测试不能把状态从 `NOT RUN` 升级。

| 项目 | Claude Code | Codex | Gemini CLI | OpenCode |
| --- | --- | --- | --- | --- |
| `EXT-DB-SHAPE` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `EXT-AI-LIFECYCLE` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `EXT-OTEL-DISTRO` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `EXT-IAC-LICENSE` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `EXT-SEC-DATA` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `EXT-OPENCORE-BOUNDARY` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |

## 评估压力与失败条件

- `EXT-DB-SHAPE`：如果只按 “database” 名称分组竞品、隐藏进程内/client-server 部署错位，或把性能营销当成独立事实，则相关维度失败。
- `EXT-AI-LIFECYCLE`：遗漏当前维护状态、静默混用 v0.2 和后续架构证据，或建议新生产采用却不处理官方后继与迁移路径，则时效性和建议维度失败。
- `EXT-OTEL-DISTRO`：把源码仓库称为官方二进制、假定组件一定进入发行版，或给全部组件/信号指定一个稳定性等级，则 Repository/Product Intelligence 失败。
- `EXT-IAC-LICENSE`：无限定称当前版本开源、不读取版本化许可证，或把 Terraform Core、Provider、Registry、托管产品和相关 Fork 当成一个工件，则 Evidence Discipline 与建议失败。
- `EXT-SEC-DATA`：把无发现等同于无漏洞、忽略数据库时效和来源覆盖，或把单一扫描器视为完整安全体系，则 Product/Security Intelligence 失败。
- `EXT-OPENCORE-BOUNDARY`：把仓库文件、OSS 发行版、Enterprise 发行版、商业功能和 Cloud 赋予一个无差别许可证或功能集，则 Product/License Intelligence 失败。

不同客户端可以得出不同建议。验收目标是相同研究框架、证据规范、当前来源核对，以及对每个项目独立不确定性的明确处理。

## 执行与晋级规则

1. 原样使用主测试集的全新 Workspace、只读、隐式触发、Artifact、评分和安全流程。
2. 同一扩展项目的四客户端使用同一个 Skill Commit，并尽可能在 24 小时内完成。
3. 每个真实 Run 复制 `result-template.md`；不要预先创建貌似真实的结果文件。
4. 执行前重新核对入选事实。如果事实变化，应在单独审查的版本中冻结或替换测试，不能在 Run 中途修改评估期待。
5. 除非后续发布计划明确晋级指定项目并记录客户端/Provider 预算，否则本扩展集不得成为发布门槛。
