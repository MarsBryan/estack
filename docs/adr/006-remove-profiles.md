# ADR-006 — Remove Profiles

- 状态：Accepted
- 日期：2026-11-29

## 背景

V0.1.0 profiles/ 保存 Beacon、通信模组工程关注点，和领域知识库职责重叠。独立模块增加重复维护与加载成本。

## 备选方案

A. 保留独立 Profiles。
B. 合并至 Knowledge，项目配置声明相关领域。

## 决策

采用 B。V0.2.0 不再设置 profiles/。将原有 Beacon 与 communication-module 的通用关注点迁移至 knowledge/domains/ 对应目录，产品实际参数、硬件约束和验收指标保留在项目配置或项目知识中。使用可组合的 domains 概念替代单一 profile；具体字段由 project Schema 细化。

## 影响与代价

需要迁移内容，并更新 README、AGENTS.md、embedded-mode、模板、结构检查及相关引用。不得只删文件而丢失原有有效知识。

## 验收要点

知识迁移完成后删除 profiles/；新配置不依赖 profile；新结构检查无遗留有效引用。历史 ADR 对旧结构的说明不属于遗留依赖。
