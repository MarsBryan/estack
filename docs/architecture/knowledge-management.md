# Knowledge Management 实施说明

依据 [ADR-005](../adr/005-hierarchical-knowledge.md)、[ADR-006](../adr/006-remove-profiles.md) 与 [知识库索引](../../knowledge/README.md)。

共享仓库维护 Global / Domain；Project 层由各产品仓库独立维护，本仓库不创建具体产品目录。建议项目结构（非强制初始化）：

    .estack/
      knowledge/
        README.md
        constraints.md
        decisions.md
        known-issues.md

README 可列出条目、适用版本和来源；按实际需要创建其他文档，不要求空文件。长期且非敏感的项目知识可纳入项目 Git，任务证据、临时日志按项目策略保留。

## 迁移映射

| 旧文件 | 新文件 |
| --- | --- |
| profiles/beacon.md | knowledge/domains/beacon/README.md |
| profiles/communication-module.md | knowledge/domains/communication-module/README.md |

迁移保持两份旧文档的参数、检查点和验收段落；历史 ADR/设计规范中的旧路径保留以解释迁移，不属于活动依赖。新项目使用多领域 domains 概念。已有产品项目需人工将旧配置或文档中的单一产品分类映射到适用领域（如 beacon + ble + low-power），不得自动修改其他仓库。实际 project.yaml 字段及 Schema 见 [Data Contracts 1.0.0](data-contracts.md)。旧接入模板的路径方式仍可用；全局安装与版本解析尚未实现。

知识加载是 Markdown 指令约定；不存在自动索引器、自动提升或确定性上下文加载器。相关 Harness 行为见 [验收用例](../../tests/knowledge-cases.md)。
