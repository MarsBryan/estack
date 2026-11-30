# feature

Skills: architect → implement → review → verify → deliver

按 embedded-mode 的 Risk 与 Gate 选择活动，R1 可合并。

1. Behavior：列出用户可观察行为、边界及验收；接口、状态机、配置兼容、功耗变化完成适用设计。
2. Change：每项新增行为有对应 diff，完成适用审查。
3. Regression：正常、异常及受影响旧行为逐项有验证结果；按需 L4–L6。
4. Delivery：报告行为覆盖及证据，由 embedded-mode 决定退出。
