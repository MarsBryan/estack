# optimization

Skills: investigate → architect → implement → review → verify → deliver

按 embedded-mode 的 Risk 与 Gate 选择活动；R1 仍需 Baseline。

1. Baseline：明确指标、目标、允许回归、测量条件；记录版本、板卡、电压、环境、工具、配置、窗口及实际基线；缺基线仅调查或提出候选。
2. Bottleneck：用证据定位瓶颈；按需 architect 评估收益、单变量方案、风险与回退。
3. Change：最小实现并审查。
4. Compare：可比条件下复测指标及功能回归；功耗/RF/时序需适用 L6 实测。
5. Delivery：给出基线、复测、差异、回归与限制；缺基线、实测或可比性仅报告候选；由 embedded-mode 决定退出。
