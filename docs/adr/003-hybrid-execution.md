# ADR-003 — Hybrid Execution

- 状态：Accepted
- 日期：2026-11-29

## 背景

LLM 适合语义判断；命令执行、结构校验、状态转换及证据记录适合确定性代码。eStack 不是新的 Agent Harness。

## 备选方案

A. Prompt-driven：易移植，但确定性不足。
B. Code-driven 调度：强约束，但耦合 Harness。
C. Markdown 决策 + Python 确定性执行。

## 决策

采用 C。Markdown Skills/Playbooks 指导 Agent 分类、风险评估、规划和工程判断。Python 提供 State Manager、Gate Checker、Tool Runner、Evidence Collector。Python 不启动 LLM，不接管 Harness Agent Loop，不把结构校验或命令退出码等价为工程语义正确性。

## 影响与代价

需要维护明确的数据契约（ADR-008），为命令及状态逻辑建立测试。Python 可检查记录、规则和证据完整性，但不能替代人工硬件验收或证明 Agent 必然遵守全部规则。

## 验收要点

可独立运行 Python 检查工具；无需模型 API 即可执行确定性部分；缺失、失败或过期证据不能被校验为合格。
