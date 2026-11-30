---
name: investigate
description: Diagnose：调查异常、复现缺陷、追踪源码/SDK/日志/协议，形成可检验的根因假设。
---

# investigate

1. Reproduce：记录预期/实际、版本、环境、触发条件及复现结果；不能复现则记录缺项。
2. Trace：追踪相关调用链、状态机、事件/ISR、定时器、资源及功耗状态，核对源码和权威规格；事实附位置或证据。
3. Hypothesis：按证据排序假设，为未排除候选提供区分测试；证据支持才确认根因。

完成：复现步骤或阻塞、事实、证据、假设及下一步齐备。Inquiry 只读；Bugfix 即使 R1 仍诊断。新风险或关键缺项交 embedded-mode。
