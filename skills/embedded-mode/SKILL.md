---
name: embedded-mode
description: 按任务路由嵌入式开发流程；所有固件功能、缺陷、移植、优化任务的入口。
---

# embedded-mode

读取项目约束（AGENTS.md、构建配置、当前分支状态、目标 board/profile）；识别任务类型、验收标准及硬件依赖。选择一个 playbook；仅加载其必要 Skills。小修改可合并步骤，但不得省略适用验证。未知信息标记 UNKNOWN；能安全继续时先调查，不编造。遇到不可逆操作、缺少关键安全信息时停止该操作。最终报告变更、证据、剩余风险及待人工验证项。
