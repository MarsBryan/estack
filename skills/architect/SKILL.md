---
name: architect
description: Design：功能、接口、硬件抽象或平台移植需要设计取舍时，评估影响与回退，支持 G2。
---

# architect

1. Map：列出每个受影响模块、接口、状态机、内存、时序、ISR/并发、NVM 和功耗约束，标明适用性；关键未知硬件能力阻塞受影响方案。
2. Design：复用现有抽象，隔离 board pin/clock/IRQ 与产品逻辑；比较必要备选，逐项说明取舍、方案或限制。
3. Verify plan：每项验收及风险有验证方法、适用回退；新风险交 embedded-mode 重评。

完成：最小设计、影响映射、约束、风险、回退及验证计划足以判断 G2；小任务可合并记录。
