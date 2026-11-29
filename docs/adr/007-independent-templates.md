# ADR-007 — Independent Templates

- 状态：Accepted
- 日期：2026-11-29

## 背景

项目和任务文件需要一致的初始结构；在 Python 内硬编码所有文档内容会增加耦合。

## 备选方案

A. 独立文件模板。
B. Python 程序化生成，不维护独立模板。

## 决策

采用 A。保留 templates/，最小集合为 AGENTS.md、project.yaml、task.md、state.json。plan 与 verification 内容合并至 task.md，不另设常规 plan.md 或 test-report.md 模板。模板只定义初始结构及可填写内容，不承载工程知识、调度逻辑或校验规则。初始化工具可复制、填充模板，但不得覆盖已有项目文件，除非明确授权。

## 影响与代价

模板需要与 Schema、规范同步。占位值不得被当作已确认的硬件参数或可执行命令。

## 验收要点

模板易读、可独立编辑；初始化数据符合适用 Schema；未配置工具不得被执行；已有 AGENTS.md 采用合并而非默认覆盖。
