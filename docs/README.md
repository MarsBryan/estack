# eStack V0.2.0 设计文档

本目录记录已确认的架构决策及目标设计，不表示 V0.2.0 已实现或发布。

- [总体架构规范](architecture/v0.2.0.md)
- [实施与验收计划](architecture/implementation-plan.md)
- [ADR 索引](adr/README.md)
- [知识管理实施说明](architecture/knowledge-management.md)
- [数据契约 1.0.0](architecture/data-contracts.md)
- [确定性执行层](architecture/execution-layer.md)

原始实现基线：V0.1.0，commit `640380435b3ad8961c23f0ee83f0bfa5681fb805`。目标版本为 V0.2.0；实现、测试和发布完成前不修改 VERSION。

规范优先级：用户授权、工程安全约束及目标项目适用规范优先；已接受 ADR 约束架构方向；总体规范描述拟实现行为。具体字段、命令及校验依赖应在实现前通过详细设计确定。若需改变已接受决策，新增 ADR 并注明替代关系，不静默修改历史决策。
