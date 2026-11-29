---
name: verify
description: Verify：执行验收、回归、实机、空口或性能测试，记录 Evidence 并判断 G4。
---

# verify

## 1. Map acceptance

为每个验收条件及风险选择必要层级：

| Level | 验证 | 示例 |
| --- | --- | --- |
| L1 | 静态 | lint、代码分析 |
| L2 | 编译 | SDK 构建、产物 |
| L3 | 软件 | 单元测试、mock、模拟 |
| L4 | 实机 | UART、HIL、板级行为 |
| L5 | 无线协议 | BLE 空口、网关/网络日志 |
| L6 | 性能 | 功耗、RF、时序测量 |

完成：每项验收对应必要 check、预期及层级；不适用项有影响分析依据。

## 2. Execute and capture

核对命令、工具、目标及真实授权，遵守 embedded-mode 限制。逐项记录验收、层级、命令/步骤、来源（工具/人工）、时间、Git/固件、board、配置、仪器条件、预期、实际、证据引用及状态（按适用性）。结构化 Evidence：读 [Data Contracts](../../docs/architecture/data-contracts.md)、[Execution Layer](../../docs/architecture/execution-layer.md)，按 schema 使用 evidence.py 录入。

| Status | 判定 |
| --- | --- |
| PASS | 实际执行、证据有效且满足验收 |
| FAIL | 实际执行但未达验收 |
| NOT_RUN | 未执行 |
| BLOCKED | 缺条件 |
| NOT_APPLICABLE | 经影响分析不适用，有理由 |

完成：每项 check 有真实状态、证据或缺失原因；人工报告标来源，保护敏感日志。模拟、构建、退出码不能替代必要 L4–L6 实测。

## 3. Decide G4

核对 Evidence 与当前 Git、配置、板卡、产物；失效则重验。必要项全部有效 PASS 才建议 G4 PASS，不能用 NOT_APPLICABLE 规避。结构化任务使用 gate.py 核对声明项；工具一致性不证明未遗漏检查。

完成：逐项结果、Evidence、失败/阻塞原因及人工步骤齐备；失败交 embedded-mode 修复或重规划。
