# feature

Skills: architect → implement → review → verify → deliver

遵守 embedded-mode 风险、状态与 Gate 规则。此为默认路径，不是固定流水线。

1. 明确用户可观察行为、边界和验收（G1）；评估接口、状态机、配置兼容及功耗（适用 G2）。
2. R1 可合并设计、实现与自审；R2/R3 按需调用 architect，保留设计及审查证据（G3）。
3. verify 覆盖正常、异常和受影响回归（G4）；涉及实机、空口或性能时选择必要 L4–L6。缺必要实机证据不得完成。
4. deliver 汇总验收、风险、证据与结论（G5）；失败按原因回退或阻塞。

输出：验收条件、变更、验证证据、Gate、任务结果与下一步。有证据的可复用经验才加载 reflect。
