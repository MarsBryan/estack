---
name: embedded-mode
description: 嵌入式任务入口：查询、功能开发、缺陷修复、平台移植、性能优化；决定 Risk、Gate 与执行路径。
---

# embedded-mode

默认单 Agent；共享 eStack 固定版本，项目独立持有配置、知识、状态及证据。下文共享路径相对于 eStack 根。

## 1. Context

核实目标项目根、AGENTS.md、授权、Git 基线及用户改动；保留工作树。读取项目 .estack/project.yaml（存在时），核对共享版本、board/SoC、SDK、构建方式及验收约束；未知硬件事实标 UNKNOWN，以源码及权威规格核实。

Knowledge：按[知识索引](../../knowledge/README.md) 加载当前项目知识、相关 Domain 和必要 Global；隔离产品数据。恢复任务时重新核对 Git、板卡、配置、产物及 Evidence。

完成：目标、上下文、授权及未知项明确；缺配置可继续只读调查。

## 2. Route

明确目标、非目标、可验证验收和硬件依赖。选主 Type，混合任务补充活动：

| Type | 触发与路径 |
| --- | --- |
| Inquiry | 解释或查询 → [investigate](../investigate/SKILL.md)（按需）→ 回答；只读 |
| Feature | 新功能或行为 → [feature](../../playbooks/feature.md) |
| Bugfix | 异常或回归 → [bugfix](../../playbooks/bugfix.md) |
| Porting | 更换 board/SoC/SDK → [porting](../../playbooks/porting.md) |
| Optimization | 功耗、RF、时序或资源指标改善 → [optimization](../../playbooks/optimization.md) |

先读选定 Playbook，再按活动加载 skills/<name>/SKILL.md。Inquiry 转修改时重新分类、风险与授权；持久化时开启新任务。

Risk 取命中最高等级；影响未知则提高风险或阻塞，不因代码行少或设备缺失降级。

| Risk | 影响 | 默认记录 | 默认 Gate |
| --- | --- | --- | --- |
| R0 | 只读 | 会话 | 信息准确、证据及边界 |
| R1 | 局部、可逆、影响明确 | 会话 | G1/G3/G4/G5 |
| R2 | 跨模块、接口或状态机 | task.md | G1–G5 |
| R3 | NVM/Flash、关键低功耗、协议时序、安全或硬件风险 | task.md + state.json | G1–G5 + 专项验证、回退及授权 |

完成：Type、Risk、验收、适用 Gate、验证层级及授权明确。R0 可直接回答。

## 3. Plan and gate

| Gate | 完成条件 |
| --- | --- |
| G1 Requirement | 目标、范围与可验证验收明确 |
| G2 Design | 影响、硬件/接口/时序约束及适用回退明确 |
| G3 Implementation | 需求覆盖、适用审查完成、无未处理阻断项 |
| G4 Verification | 所有必要验证有当前有效 PASS；不适用项有依据 |
| G5 Delivery | 版本、变更、证据、未验证项、风险及适用回退明确 |

R1 可合并设计、实现与自审；保留 Bugfix 诊断及 Optimization Baseline。R2/R3 默认审查，R3 增加必要专项验证与回退；独立设计文档、Subagent 按需。合并 Skill 不省略 Gate；范围调整记录理由与必要用户确认，豁免不等于 PASS。

Persistence：R2/R3 在项目 .estack/tasks/<task-id>/ 记录 [task.md](../../templates/task.md)，R3 另存 state.json；跨会话或等待人工测试时按需增加。配置验证、恢复、状态更新、运行工具或录入证据时读 [Execution Layer](../../docs/architecture/execution-layer.md)，使用其 CLI；涉及字段、模板或版本读 [Data Contracts](../../docs/architecture/data-contracts.md)。通过 State Manager 更新结构化状态，禁止直接编辑已保存 state.json。证据存于项目 .estack/evidence/ 或获准位置；保护敏感数据，不记录完整对话或内部推理。

完成：修改前 G1 和适用 G2 满足；必要验证已规划。依赖配置的操作先通过结构校验，空/非法配置阻塞该操作。

## 4. Execute and evaluate

按 Playbook 执行。风险或上下文变化时重评计划、Gate、Evidence 与持久化；按执行层规则重置状态及证据关联。执行命令前审查副作用、工具、目标板、镜像及真实授权；CLI 开关不等于授权。烧录、擦除、安全配置变更、推送和发布必须获授权。

Verification：读 [verify](../verify/SKILL.md)，按验收选择 L1–L6；必要验证缺失或失败不能改为 NOT_APPLICABLE。结构合法、Gate Checker 一致性及 Runner 退出码不证明工程验收。单 Agent 自审不是独立审查。

- COMPLETED：全部必要 Gate 满足；结构化任务通过 Gate Checker 及状态转换。
- FAIL：执行/验证结果；有新证据或可检验假设时修复或重规划，重验受影响项。
- BLOCKED：缺硬件、权限、工具、资料或必要证据；停止受影响操作，说明恢复条件，可继续独立安全工作。
- PARTIAL：部分完成或重复失败无新证据、预算耗尽；说明剩余范围，不等于验收。

完成：每个适用 Gate 有判断，结果符合证据；恢复 BLOCKED/PARTIAL 时重核上下文，停止无新信息的重试。

## 5. Report

R0：结论、依据、不确定性。修改任务读 [deliver](../deliver/SKILL.md)，报告 Type/Risk、变更、Gate、Evidence、结果、风险、下一步及适用回退。发现有证据的可复用经验才读 [reflect](../reflect/SKILL.md)。

架构依据：[V0.2.0](../../docs/architecture/v0.2.0.md)、[ADR](../../docs/adr/README.md)。
