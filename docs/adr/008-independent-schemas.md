# ADR-008 — Independent Schemas

- 状态：Accepted
- 日期：2026-11-29

## 背景

Markdown 决策层与 Python 执行层交换项目配置、任务状态和验证证据。仅靠文本约定或 Python 私有模型不利于跨语言检查。

## 备选方案

A. 独立 JSON Schema。
B. Python 内置数据模型与校验。
C. Markdown 约定，无严格 Schema。

## 决策

采用 A。在 schemas/ 中独立维护 project.schema.json、state.schema.json、evidence.schema.json。project.yaml 解析成数据对象后使用 JSON Schema 校验；state.json 与 evidence.json 直接校验。结构校验与业务规则分离：状态转换、证据有效性、门禁逻辑仍由 Python 实现。

## 影响与代价

需要明确 Schema 方言、解析及验证依赖、版本兼容和错误处理策略。上述实现选择尚未确认；不得自行宣称已选定依赖或实现。Schema 合法不代表真实硬件验证通过。

## 验收要点

合法模板通过结构校验；缺字段、非法枚举及错误类型被拒绝；语义无效或过期证据即使 Schema 合法仍不能满足 Gate。
