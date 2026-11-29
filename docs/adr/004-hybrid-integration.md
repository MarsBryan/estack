# ADR-004 — Hybrid Integration

- 状态：Accepted
- 日期：2026-11-29

## 背景

多个产品共享工程方法，但芯片、SDK、工具链、凭据、项目状态不同。复制完整框架造成版本漂移，单一共享项目状态又破坏隔离。

## 备选方案

A. Embedded：每项目复制一套。
B. Global：全局共享所有内容。
C. 全局共享能力，项目独立配置、状态及证据。

## 决策

采用 C。全局 eStack 安装提供 Skills、Playbooks、Knowledge、Templates、Schemas、Tools；项目通过 AGENTS.md 或适用 Harness 的入口引用指定 eStack 版本，维护 .estack/project.yaml、tasks/、evidence/、knowledge/。多个项目可引用不同固定版本，不强制使用最新全局版本。

项目规则、硬件限制和验收指标归项目所有。共享知识不得覆盖明确项目约束或安全要求。AGENTS.md 及 project.yaml 建议纳入 Git；临时任务状态和证据默认忽略，重要结果显式归档。凭据不写入公共配置。

## 影响与代价

需要版本解析、项目根目录定位、初始化与配置检查。不同 Harness 的自动发现行为可能不同，须支持明确路径加载，不承诺尚未验证的集成。

## 验收要点

两项目使用共享能力且状态互不干扰；版本不匹配可检测；目标项目之外的文件不会被任务工具默认修改。
