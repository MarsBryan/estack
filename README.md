# eStack — Embedded Engineering Agent Stack

**面向小型嵌入式项目的轻量级 AI Agent 工程框架。**

在现有 Agent Harness 上复用工程决策、专项能力和确定性工具，建立需求 → 设计 → 实现 → 构建 → 测试 → 审查 → 交付的工程闭环。按任务风险选择必要步骤，以可追溯证据验证结果。

## 1. Architecture | 架构

eStack 采用 Hybrid 架构：外部 Agent Harness 提供模型、上下文与交互环境；eStack 提供工程决策规则、专项能力、知识与确定性工具；目标项目提供真实工程配置、源码、硬件及验证环境。

```mermaid
flowchart TD
    H["Agent Harness"] --> D["embedded-mode / Decision Layer"]
    subgraph Shared["Shared eStack · 版本固定"]
        D --> P["Playbooks"]
        D --> S["Skills"]
        P --> S
        D --> K["Knowledge · Global / Domain"]
        D --> E["Python Execution Layer"]
        E --> SM["State Manager"]
        E --> GC["Gate Checker"]
        E --> TR["Tool Runner"]
        E --> EC["Evidence Collector"]
        SC["Schemas"] --> E
        TP["Templates"]
    end
    subgraph Project["Target Embedded Project · 项目隔离"]
        A["AGENTS.md"]
        PC["Project Config · project.yaml"]
        PK["Project Knowledge"]
        ST["Task / State / Evidence"]
        FW["Firmware / SDK / Board / Instruments"]
    end
    A --> D
    PC --> D
    PC --> E
    PK --> D
    TP -. "初始化" .-> A
    TP -. "初始化" .-> PC
    TP -. "初始化任务记录" .-> ST
    SM <--> ST
    EC --> ST
    ST --> GC
    TR --> FW
```

| 组件 | 职责 | 入口 |
| --- | --- | --- |
| Decision Layer | 加载上下文、分类任务、评估风险、选择执行路径和质量门禁 | [embedded-mode](skills/embedded-mode/SKILL.md) |
| Skills | 可组合的专项工程能力 | [skills/](skills/) |
| Playbooks | 不同任务类型的默认执行流程 | [playbooks/](playbooks/) |
| Knowledge | 分层管理通用、领域与项目知识，按需加载 | [知识索引](knowledge/README.md) |
| Templates | 提供项目配置及任务记录的初始结构 | [templates/](templates/) |
| Schemas | 独立定义配置、状态与证据的数据契约 | [schemas/](schemas/) |
| Execution Layer | 执行工具命令、管理任务状态、录入证据、检查门禁 | [tools/](tools/) |

### 架构原则

- **Hybrid Control**：强制适用的质量门禁，动态选择 Skills 和执行路径，不要求每个任务走完整流程。
- **Hybrid State**：简单任务使用会话内状态，复杂或高风险任务按需持久化。
- **Hybrid Execution**：Agent 负责工程判断；Python CLI 负责确定性操作与声明记录的一致性检查。
- **Hybrid Integration**：共享 eStack 能力，各目标项目独立维护配置、知识、状态及证据。
- **Hierarchical Knowledge**：Global / Domain / Project 三级知识按需加载；经核实、脱敏和审查后才向共享知识库沉淀经验。
- **Independent Contracts**：Templates 与 JSON Schema 独立维护，数据结构校验与工程语义判断分离。

架构依据：[总体架构规范](docs/architecture/v0.2.0.md) · [八项 ADR](docs/adr/README.md)。

## 2. Scope | 适用范围

eStack 服务于个人开发者及小型团队的小型嵌入式工程，包括新项目开发和已有固件维护，例如：

- MCU 应用、传感器节点、控制器和物联网终端；
- 有线或无线通信设备、驱动与外设集成；
- 电池供电设备、低功耗固件及资源受限系统；
- 板级适配、SDK 升级和跨平台移植。

框架设计不绑定特定产品、芯片厂商、RTOS、通信协议或构建系统；适用于裸机或 RTOS 工程，实际支持取决于目标项目的 SDK、工具链、配置与验证条件。

当前 [领域知识库](knowledge/README.md) 包含 Beacon、BLE、LoRaWAN、通信模组、低功耗及 RF。这些是已收录的技术领域，不是产品类型限制。当前 [project schema](schemas/project.schema.json) 仅接受上述六种 domain 标识；其他类型项目可使用空 `domains: []`、Global 知识及 Project 知识。新增共享领域需同步更新数据契约及相关检查。

eStack 不是 RTOS、固件 SDK、独立 Agent Harness、CI 系统或硬件测试平台。默认采用单 Agent、按需加载上下文，不引入常驻服务、数据库、RAG 或复杂多 Agent 调度。框架可指导工程工作，但不能替代真实硬件测试或必要的人工审批。

## 3. Agent Loop | 工程闭环

```mermaid
flowchart TD
    A["Load Context"] --> B["Classify / Assess / Plan"]
    B --> C["Execute selected Skills"]
    C --> D["Review / Verify / Evaluate Gates"]
    D -->|必要门禁满足| E["COMPLETED"]
    D -->|可修复且有新证据| B
    C -->|缺少必要条件| F["BLOCKED"]
    D -->|缺少必要证据| F
    F -->|条件恢复并重新核对上下文| B
    D -->|仅完成部分范围或达到预算| G["PARTIAL"]
```

### 任务路由

| 任务 | 默认路径 |
| --- | --- |
| Inquiry | investigate（按需）→ respond（只读） |
| [Feature](playbooks/feature.md) | architect → implement → review → verify → deliver |
| [Bugfix](playbooks/bugfix.md) | investigate → implement → review → verify → deliver |
| [Porting](playbooks/porting.md) | investigate → architect → implement → review → verify → deliver |
| [Optimization](playbooks/optimization.md) | baseline → investigate → architect → implement → review → verify → deliver |

baseline 是优化前的测量活动；reflect 仅在有可复用经验时加载。流程可以合并、调整和回退，但不得跳过适用门禁。

### 风险与状态

| 风险 | 影响 | 默认持久化 | 默认门禁 |
| --- | --- | --- | --- |
| R0 | 只读调查 | 无 | 信息准确及证据边界 |
| R1 | 局部、可逆修改 | 无 | G1/G3/G4/G5 |
| R2 | 跨模块、接口或状态机变更 | task.md | G1–G5 |
| R3 | 持久化、关键时序、低功耗、安全或硬件行为风险 | task.md + state.json | G1–G5 + 专项验证、回退及授权 |

风险由影响与可逆性决定，不由代码行数决定。必要时增加跨会话状态；发现更高风险时升级门禁与验证要求。

### 质量门禁与验证

| Gate | 检查目标 |
| --- | --- |
| G1 Requirement | 目标、范围与可验证验收条件 |
| G2 Design | 影响范围、接口及硬件约束、适用回退 |
| G3 Implementation | 实现符合需求、适用审查完成 |
| G4 Verification | 必要验证均有有效 PASS 证据 |
| G5 Delivery | 版本、变更、证据、剩余风险及适用回退 |

验证分六层：L1 静态检查、L2 编译、L3 软件逻辑、L4 实机功能、L5 无线协议、L6 性能测量。依据任务验收条件选择必要层级，并非全部强制执行。

**编译通过不等于实机通过；模拟结果不等于硬件证据；结构校验不等于工程验收。** 缺少必要证据时不得标记 COMPLETED。未经真实授权不得烧录、擦除 Flash、更改安全配置、推送或发布。

## 4. Project Integration | 项目集成

共享工程能力与目标项目数据分离。多个项目可以引用同一份固定版本的 eStack，而不共享任务状态或私有知识。

```text
estack/                              # 共享能力
├── skills/                          # 8 个核心 Skills
├── playbooks/                       # 4 个默认工作流
├── knowledge/
│   ├── global/                      # 通用工程知识
│   └── domains/                     # 技术领域知识
├── templates/                       # 初始化模板
├── schemas/                         # 独立 JSON Schema
├── tools/                           # Python CLI
├── tests/                           # 框架测试与行为用例
└── docs/                            # 架构规范与 ADR

target-project/                      # 目标项目（示意）
├── AGENTS.md                        # 项目规则与 eStack 入口
├── .estack/
│   ├── project.yaml                 # 固定版本、平台、工具与约束
│   ├── knowledge/                   # 项目私有知识（按需）
│   ├── tasks/<task-id>/
│   │   ├── task.md                   # 人类可读任务记录
│   │   └── state.json                # 结构化恢复状态（按需）
│   └── evidence/                    # 项目验证证据（按需）
└── src/                             # 既有固件工程，布局不受 eStack 约束
```

### Knowledge / 知识加载

| 层级 | 内容 | 所在位置 |
| --- | --- | --- |
| Global | 编码、并发、测试等跨项目知识 | 共享 `knowledge/global/` |
| Domain | 特定技术领域的工程检查点与验证建议 | 共享 `knowledge/domains/` |
| Project | 板级约束、设计决策、已知问题与经验 | 目标项目 `.estack/knowledge/` |

优先核对项目规则与适用知识，再按任务加载必要领域及通用知识；不全量扫描。项目约束不得覆盖安全、授权或强制规范。临时任务状态与证据默认建议忽略，重要结果显式归档；凭据及敏感日志不得提交。

### Quick Start

当前支持通用文件读取方式，不依赖 Harness 原生 Skill 自动发现。

1. 获取 eStack：`git clone https://github.com/MarsBryan/estack.git`，检出选定的固定版本或 commit。
2. 将 [templates/AGENTS.md](templates/AGENTS.md) 复制或合并至目标项目根目录，填入共享 eStack 的实际路径和项目规则；不覆盖已有规则。
3. 将 [templates/project.yaml](templates/project.yaml) 复制到目标项目的 `.estack/project.yaml`。填写 eStack ref、项目名、目标板、SoC、SDK、工具链、所需命令及验收约束；按实际任务选择已有技术领域，或保留空 domains 列表。工具命令使用 argv 数组，不使用 shell 字符串。
4. 在隔离的 Python 环境中，从共享 eStack 根目录安装依赖：`python -m pip install -r requirements.txt`。
5. 校验配置：`python tools/validate.py project PROJECT/.estack/project.yaml`（PROJECT 替换为实际项目路径）。
6. 在能够读取工程文件的 Agent 中发起任务：

   > 读取项目 AGENTS.md 和共享 eStack 的 skills/embedded-mode/SKILL.md，按任务类型与风险选择流程，完成指定工程任务并报告验证证据。

只读调查不强制创建任务状态；执行层需要目标项目为已有 HEAD 的 Git 仓库，并具备相应配置及实际授权。模板结构合法不代表已具备执行条件。当前需人工确认共享版本，尚未提供完整的自动安装、版本解析或 Harness 原生集成机制。

## 5. Execution Layer | 确定性执行层

| 工具 | 功能 |
| --- | --- |
| `tools/state.py` | 初始化、读取、更新、恢复状态，校验状态转换 |
| `tools/gate.py` | 检查已声明门禁、验收项及证据一致性 |
| `tools/run.py` | 按项目配置运行 build / flash / test，记录日志与退出码 |
| `tools/evidence.py` | 录入实际验证观察及证据引用 |
| `tools/validate.py` | 校验 project / state / evidence 数据结构 |

从共享 eStack 根目录执行，PROJECT 为目标 Git 项目路径：

```sh
python tools/state.py --root PROJECT init TASK-001 feature R3
python tools/state.py --root PROJECT show TASK-001
python tools/run.py --root PROJECT build --run-id BUILD-001 --allow-run
python tools/gate.py --root PROJECT TASK-001
```

以上是独立 CLI 调用示例，不是自动完成任务的流水线。完整状态转换与证据录入见 [执行层规范](docs/architecture/execution-layer.md)。所有工具动作须有真实授权；flash 另需 `--allow-flash`。Runner 不是 OS 沙箱，退出码也不自动生成 PASS。新项目使用 YAML 配置，旧 JSON 模式仅为兼容保留。

数据契约版本独立于 eStack 发行版本，当前为 1.0.0，详见 [Data Contracts](docs/architecture/data-contracts.md)。

## 6. Status | 开发状态

当前仓库 [VERSION](VERSION) 为 **0.1.0**；V0.2.0 正在开发，尚未发布。

| 模块 | 当前状态 |
| --- | --- |
| 架构与八项 ADR | 已建立设计基线 |
| 决策层与 Playbooks | 已重构，真实 Harness 行为待验收 |
| 分层知识库 | 已建立 Global / Domain / Project 分层机制 |
| Templates / Schemas | 已实现数据契约与结构校验 |
| Python Execution Layer | 已实现，包含单元测试 |
| 全局安装、自动版本解析与 Harness 集成 | 待完成 |
| 跨平台及真实嵌入式项目验证 | 待验收 |

框架测试与产品测试独立；当前不提供特定厂商 SDK 的现成可运行烧录配置，也不宣称完成真实板卡验证。

## 7. Development | 自检与文档

在共享 eStack 根目录、隔离 Python 环境中执行：

```sh
python -m pip install -r requirements.txt
python tools/check.py
python -m unittest discover -s tests -v
```

- [架构设计与 ADR 索引](docs/README.md)
- [实施与验收计划](docs/architecture/implementation-plan.md)
- [知识管理规范](docs/architecture/knowledge-management.md)
- [决策层行为验收用例](tests/decision-layer-cases.md)

eStack 是独立编写的轻量化工程工作流实现，受 pstack 思路启发；未复制或 fork 上游代码，也未声明与其 API 兼容。
