# optimization

Skills: investigate → architect → implement → review → verify → deliver

遵守 embedded-mode 风险、状态与 Gate 规则。baseline 是测量活动，不是新增 Skill；R1 也不能省略必要基线。

1. 明确性能指标、测量条件、目标与允许回归范围（G1）；获取可信基线，记录版本、板卡、电压、环境、工具、配置及测量窗口。
2. investigate 确认瓶颈；architect 按需评估收益、风险、单变量方案及回退（适用 G2）；最小实现并审查（G3）。
3. verify 在可比条件下复测指标与相关功能（G4）；功耗/RF/时序指标需要适用 L6 实测。缺基线、实测或可比性不得宣称性能改善。
4. deliver 给出基线、复测、差异、回归与限制（G5）；证据不足只报告候选改动及待测事项。

输出：基线/复测证据、变更、Gate、结果与下一步。有证据的可复用经验才加载 reflect。
