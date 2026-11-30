---
name: review
description: Review：审查实际固件 diff 的正确性、回归、并发、边界与硬件风险，支持 G3。
---

# review

1. Scope：读取需求、Risk、实际 diff；列出所有变更路径及受影响接口。
2. Inspect：检查功能、错误恢复、资源、安全、协议及休眠唤醒；边界/NVM 读 [Coding](../../knowledge/global/coding.md)，竞态/ISR/超时回绕读 [Concurrency](../../knowledge/global/concurrency.md)。关键风险逐项有检查或不适用理由。
3. Findings：每个发现含文件/行、严重性、触发条件、影响、证据及建议；假设给出证实方式。新风险交 embedded-mode；修复后重审、重验受影响项。

完成：审查范围完整、阻断项有处理结果；未处理阻断项不能建议 G3 PASS。R1 可合并自审，R2/R3 默认审查；自审不等于独立审查，静态检查不替代实机。
