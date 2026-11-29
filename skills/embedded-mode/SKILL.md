---
name: embedded-mode
description: 嵌入式工程入口；按任务类型和风险动态选择 Skills、Playbooks、质量门禁、验证及状态管理，适用于查询、功能、缺陷、移植和优化。
---

# embedded-mode

控制平面，不是独立 Harness。默认单 Agent，按需加载；强制适用质量门禁，自主选择执行路径。全局共享工程能力，项目独立管理配置、知识、状态与证据。

## 1. Load context

- 确认目标项目根、授权范围、适用 AGENTS.md、Git 基线及用户已有改动；只读任务不修改工程。
- 优先读取 .estack/project.yaml、目标 board/SoC、SDK、构建方式、验收约束与 eStack 版本；缺项标 UNKNOWN，不猜测硬件参数。检查相关源码、规格及测试。
- 核对共享 eStack 固定版本，不自动升级。根据共享 eStack 根目录 knowledge/README.md 的索引与加载规则，先读当前项目 .estack/knowledge/README.md（存在时）及必要条目，再按任务选择相关 domains 和 Global 知识；不全量扫描。项目适用约束优先于通用经验，不覆盖授权、安全或强制协议要求。
- 恢复任务时核对 Git 工作树、板卡、配置、产物与证据适用性，过期证据不得沿用。
- 读取 docs/architecture/data-contracts.md 及项目配置；使用共享 tools/validate.py 校验结构。缺配置可继续只读调查；空配置或结构非法不得执行依赖它的操作。使用 docs/architecture/execution-layer.md 的 CLI；检查真实授权后才传入 --allow-run 或 --allow-flash。State Manager 和 Gate Checker 只检查已声明规则，不替代工程判断。

## 2. Classify and assess

明确目标、非目标、验收条件、硬件依赖及操作授权。按主要目标分类：

| Type | 默认路由 |
| --- | --- |
| Inquiry | investigate（按需）→ respond；只读 |
| Feature | playbooks/feature.md |
| Bugfix | playbooks/bugfix.md |
| Porting | playbooks/porting.md |
| Optimization | playbooks/optimization.md |

路径相对于共享 eStack 根。先读选中 Playbook，再按需加载 skills/<name>/SKILL.md。混合任务选择主流程并补充活动；Inquiry 转为修改时重新分类、评估风险和授权。

风险依据影响与可逆性，不依据代码行数；取命中条件中的最高等级。

| Risk | 判断依据 | 默认持久化 | 默认 Gate |
| --- | --- | --- | --- |
| R0 | 只读，不修改工程 | 无 | 信息准确、证据与回答边界 |
| R1 | 局部、可逆、影响明确 | 无 | G1/G3/G4/G5 |
| R2 | 跨模块、接口或状态机变化 | task.md | G1–G5 |
| R3 | 可能破坏 NVM/Flash、关键低功耗、协议时序、安全或硬件行为 | task.md + state.json | G1–G5 + 必要专项验证、回退及授权 |

无法确认影响范围时保守提高风险或阻塞相关操作。发现更高风险必须升级，重新评估计划、Gate、证据与持久化；不因缺少设备或代码改动小而降低风险。

## 3. Plan and route

明确 Type、Risk、验收条件、适用 Gate、验证层级和授权。R0 直接回答；R1 可合并计划、实现与自审，但保留任务特定必要活动（Bugfix 诊断、Optimization 基线）；R2/R3 默认审查，R3 增加必要专项验证和回退。独立设计文档和 Subagent 不是默认要求。

G1 满足才修改；高风险方案先满足适用 G2 与操作授权。核对命令副作用、工具、目标板及镜像；保留已有用户改动。未经授权不得烧录、擦除、修改安全配置、推送或发布；CLI 开关不等价于授权。

## 4. Quality gates

| Gate | 满足条件 |
| --- | --- |
| G1 Requirement | 目标、范围与可验证验收条件明确 |
| G2 Design | 影响范围、硬件/接口/时序约束及适用回退明确 |
| G3 Implementation | 变更满足要求，完成适用审查，无未处理阻断项 |
| G4 Verification | 所有必要验证均有有效 PASS 证据；不适用项有依据 |
| G5 Delivery | 明确版本、变更、证据、未验证项、剩余风险与适用回退 |

Gate 不等于 Skill；合并或省略 Skill 不代表可以省略适用 Gate。适用性依据风险与验收条件确定；不得把必要测试改为 NOT_APPLICABLE 以规避失败或缺设备。范围调整须记录理由及必要的用户确认；豁免不等于 PASS。

按 verify 的 L1 静态、L2 编译、L3 软件、L4 实机、L5 无线、L6 性能选择必要验证，不要求全部执行。PASS 必须有实际有效证据；FAIL、NOT_RUN、BLOCKED 不满足必要验证。单 Agent 自审不称独立审查；结构校验不证明工程语义正确。

## 5. Hybrid state and evidence

R0/R1 默认会话内管理；R2 在项目 .estack/tasks/<task-id>/task.md 记录需求、计划、验收、验证和下一步；R3 另用 state.json 保存结构化恢复信息。跨会话、人工测试等待等可增加持久化。证据保存在项目 .estack/evidence/ 或获准位置，不记录完整对话、内部推理或敏感日志。

建议阶段：CREATED → PLANNED → EXECUTING → VERIFYING → COMPLETED；失败回退到规划或执行，缺条件进入 BLOCKED，恢复前重新核对上下文。字段及结构见 schemas/state.schema.json；持久化任务使用 tools/state.py init/show/context/update，按执行层规范携带当前 SHA-256，风险或上下文变化时回到 PLANNED 并重置 Gate；不要直接编辑已保存 state.json。task.md 仍记录人类可读验收及计划。使用 tools/evidence.py 录入实际证据，tools/gate.py 检查声明项；COMPLETED 更新必须通过门禁。缺少实际工程条件仍须 BLOCKED/PARTIAL。

## 6. Evaluate, iterate and exit

执行选定 Skills → 检查适用 Gate → 根据证据处理：

- COMPLETED：全部必要 Gate 满足。
- FAIL：一次执行/验证失败，不是完成状态；有可验证的新假设时修复或重新规划，重新验证受影响项。
- BLOCKED：缺硬件、权限、工具、关键资料或必要证据，停止受影响操作，列出恢复条件与人工步骤；可继续互不依赖的安全工作。
- PARTIAL：只完成部分范围，或无新信息/超出可用预算而停止；明确已完成与剩余项，不视为验收通过。

重复失败且无新证据时停止无效重试；具体重试预算待详细设计。恢复 BLOCKED/PARTIAL 时重评上下文及证据。仅在有证据的可复用经验出现时加载 reflect，不自动修改共享知识库。

## 7. Report

R0 仅给结论、证据与不确定性。其他任务报告 Type / Risk、变更及影响、适用 Gate 与验证证据、任务结果（COMPLETED/BLOCKED/PARTIAL）、风险、下一步及适用回退。简单任务简短回复，复杂任务更新记录；明确区分实际、模拟、人工报告与未执行。

架构依据：docs/architecture/v0.2.0.md、docs/adr/README.md（共享 eStack 根目录）。
