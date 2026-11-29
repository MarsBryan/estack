# eStack Knowledge

按任务加载工程参考；不是 Skill、工作流或项目配置。依据 ADR-005/006。

## Load

1. Project：先读当前项目 .estack/knowledge/README.md（存在时）及相关条目；缺目录时用已有资料，无需创建空文件。产品数据仅在所属项目读取或写入。
2. Domain：按任务选择声明领域；未声明或未配置时，只有任务需要且适用性明确才补充。声明多领域不等于全量加载。
3. Global：按问题选必要章节。记录影响决策的路径、版本和适用性，引用而非复制。
4. Conflict：项目约束优先于一般建议；用户授权、安全、适用规范及权威硬件资料优先。核实来源、版本与适用范围；关键冲突未解决标 UNKNOWN/BLOCKED。

完成：每份知识对应当前问题，关键冲突有处理结果。

## Domain pointers

| Trigger | Reference |
| --- | --- |
| Beacon 广播模式、配置交互、按键/LED、续航 | [Beacon](domains/beacon/README.md) |
| BLE 地址、广播、连接、断连、GATT | [BLE](domains/ble/README.md) |
| LoRaWAN 入网、区域、ADR、RX 窗口、会话 | [LoRaWAN](domains/lorawan/README.md) |
| AT、串口、流控、通信状态与首字节唤醒 | [Communication module](domains/communication-module/README.md) |
| 休眠、唤醒、电流、能耗及测量条件 | [Low power](domains/low-power/README.md) |
| 射频配置、频谱、仪器设置、合规证据 | [RF](domains/rf/README.md) |

## Global pointers

- [Coding](global/coding.md)：C/C++ 边界、资源、NVM、板级抽象。
- [Concurrency](global/concurrency.md)：ISR、任务、回调、定时器、竞态。
- [Testing](global/testing.md)：复现、回归及硬件证据。

## Promote

Project 由产品仓库所有；Domain/Global 由共享 eStack 所有。真实可复用经验通过 [reflect](../skills/reflect/SKILL.md) 先提议在所属项目记录。共享前核实证据、脱敏、限定适用性、审查及获准；禁止自动跨项目传播、发布或升级。

新条目包含标题、适用范围（芯片/SDK/协议版本或限制）、观察与建议、证据来源/版本、验证方法、例外。通用清单标工程建议，未知产品事实标假设，保护密钥和敏感日志。已有规则用指针引用。知识更新随版本管理。

实现边界：[Knowledge Management](../docs/architecture/knowledge-management.md)；目前仅 Markdown 约定，无自动检索或提升。
