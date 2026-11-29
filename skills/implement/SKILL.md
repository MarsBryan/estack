---
name: implement
description: Implement：验收与适用设计明确后实施最小固件改动，产出 diff 与软件验证证据。
---

# implement

1. Check：核对工作树、G1、适用 G2 与现有测试；保留用户改动。优先建立失败复现或测试，不能执行则记录原因。
2. Change：实现最小 diff；C/C++ 边界、资源、NVM 读 [Coding](../../knowledge/global/coding.md)，ISR/回调/定时器读 [Concurrency](../../knowledge/global/concurrency.md)。动态分配、阻塞及新增依赖需现有设计或需求支持。影响扩大交 embedded-mode 重评。
3. Check build：适用且可用时编译、执行软件测试；记录真实结果，保留失败或未执行状态，遵守入口授权。

完成：每项变更对应验收或设计依据，提供实际 diff 与构建/软件证据；由 review/verify 支持 G3/G4。
