# eStack Knowledge

依据 ADR-005 与 ADR-006。知识是按任务加载的工程参考，不是独立 Skill、固定工作流或产品配置。当前为 Markdown 初始知识库；没有 RAG、向量检索或自动知识发布。

| 层级 | 位置 | 所有权 |
| --- | --- | --- |
| Global | global/ | 共享 eStack：跨产品的嵌入式工程经验 |
| Domain | domains/<domain>/ | 共享 eStack：特定技术领域的检查点与验证建议 |
| Project | 目标项目的 .estack/knowledge/ | 产品项目：板级约束、决策、已知问题、经验 |

## Global 索引

- [Coding](global/coding.md)：C/C++、边界、资源、持久化。
- [Concurrency](global/concurrency.md)：ISR、任务、定时器、竞态。
- [Testing](global/testing.md)：证据、复现、回归与硬件验证。

## Domain 索引

| Domain | 文档 | 适用任务 |
| --- | --- | --- |
| beacon | [Beacon](domains/beacon/README.md) | 广播、配置、人机交互、续航 |
| ble | [BLE](domains/ble/README.md) | 广播、连接、GATT、协议调试 |
| lorawan | [LoRaWAN](domains/lorawan/README.md) | 入网、区域、接收窗口、会话 |
| communication-module | [Communication module](domains/communication-module/README.md) | AT、串口、通信状态与唤醒 |
| low-power | [Low power](domains/low-power/README.md) | 休眠、唤醒、电流与能耗 |
| rf | [RF](domains/rf/README.md) | 射频配置、测量、合规证据 |

## 加载规则

1. 先确认目标项目根、共享 eStack 固定版本、项目规则、任务目标与授权；项目数据不得从其他产品目录读取或写入。
2. 优先读取当前项目 .estack/knowledge/README.md（存在时）及任务相关条目。若缺少该目录，继续使用已有项目资料；不因此强制创建文件或阻塞无关任务。
3. 仅按任务选择声明的相关 domains；配置尚未实现时可依据明确的项目规则和任务选择领域。声明多个领域不等于全部加载；未声明领域仅在任务确有需要且适用性明确时选择。
4. 根据问题补充 Global 文档；只加载需要的章节。记录对决策有实质影响的知识路径、版本和适用性，不复制全文。
5. 项目约束优先于一般建议，但用户授权、安全、适用规范与权威硬件资料不能被知识覆盖。冲突时核对版本、来源、适用范围；未解决的关键冲突标 UNKNOWN/BLOCKED，不盲目合并。

## 沉淀与维护

使用 reflect 提取有证据、可复用的经验。项目条目先在所属项目记录；经脱敏、核实适用性、审查后才向 Domain 或 Global 提出变更。禁止自动跨项目传播、自动发布、存储密钥或原始敏感日志。

新增条目至少包含：标题、适用范围（芯片/SDK/协议版本或限制）、观察与建议、证据来源/版本、验证方法、已知例外。初始通用检查清单明确标明为工程建议而非实测结果；缺来源的产品事实只能列为假设。避免重复内容，优先链接现有条目。知识更新随 eStack 版本管理；不自动升级消费者项目。
