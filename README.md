# eStack — Embedded Engineering Agent Stack

V0.1.0 | 适用于 Beacon、BLE/LoRaWAN 通信模组及小型 MCU 固件。

本仓库是独立编写的轻量化工作流实现，受 pstack 思路启发；没有复制或 fork 上游代码，也未声明与其 API 兼容。

## V0.2.0 设计基线

下一版本的架构规范和八项已接受决策见 [设计文档](docs/README.md)。开发中已重构 [embedded-mode 决策层](skills/embedded-mode/SKILL.md)、Playbooks 及相关 Skills；[行为验收用例](tests/decision-layer-cases.md) 待 Harness 实测。已完成 [分层知识库](knowledge/README.md) 与 [知识迁移规范](docs/architecture/knowledge-management.md)。[数据契约](docs/architecture/data-contracts.md) 与独立 Schema 已实现；[确定性执行层](docs/architecture/execution-layer.md) 已实现；全局安装机制、Harness 和实机集成验收仍待完成，V0.2.0 尚未发布。

## 使用方式

1. 将 `templates/AGENTS.md` 复制到目标固件项目根目录；已有 AGENTS.md 时手工合并，不覆盖。
2. 将本仓库放在目标项目的 `estack/`（或在 AGENTS.md 中指定实际路径）。
3. 复制 `templates/project.yaml` 至项目 `.estack/project.yaml`，填写固定版本、适用领域（可多选）、板卡、SDK、工具链及验收阈值；按任务读取 [知识索引](knowledge/README.md) 的相关条目。具体项目知识保存在项目 `.estack/knowledge/`（按需创建）。
4. 在支持读取项目文件的 Agent 中明确要求：读取 `estack/skills/embedded-mode/SKILL.md`，执行任务。
5. 按任务选择一个 playbook，按需读取 Skill。默认单 Agent，不要求多 Agent 或生成大量文档。

如需 Harness 原生 Skill 自动发现，请按其实际版本安装或链接 skills 子目录；本版本提供通用文件读取方式，不保证自动发现。

## 工作流

| 类型 | 路径 |
|---|---|
| 功能开发 | [feature](playbooks/feature.md) |
| 缺陷修复 | [bugfix](playbooks/bugfix.md) |
| 平台移植 | [porting](playbooks/porting.md) |
| 性能优化 | [optimization](playbooks/optimization.md) |

## 核心约束

- 不猜测引脚、寄存器、射频参数、SDK API 或硬件测量结果。
- 区分编译通过、软件测试通过、实机通过和待验证。
- 保留现有用户改动；未经授权不擦除 Flash、不烧录、不更改安全配置或发布。
- 不把密钥、设备身份凭据、客户数据和私有日志提交到 Git。
- 默认最小变更、可回退、按风险选择验证。

## 数据校验

安装 `requirements.txt` 后，使用 `python tools/validate.py project templates/project.yaml`、`python tools/validate.py state templates/state.json` 检查结构；合法模板不表示可以执行或验收。详见 [数据契约](docs/architecture/data-contracts.md)。

## CLI 执行层

新项目使用 .estack/project.yaml；从共享 eStack 根执行（PROJECT 为实际目标 Git 项目路径）。

```sh
python tools/state.py --root PROJECT init TASK-001 feature R3
python tools/state.py --root PROJECT show TASK-001
python tools/run.py --root PROJECT build --run-id BUILD-001 --allow-run
python tools/gate.py --root PROJECT TASK-001
```

状态更新、证据录入及授权约束见 [Execution Layer](docs/architecture/execution-layer.md)。烧录额外需要 --allow-flash 和真实授权；日志与退出码不等于验收通过。旧版 --config JSON 模式仍保留兼容，新项目不使用旧模式。

## 自检

```sh
python -m pip install -r requirements.txt
python tools/check.py
python -m unittest discover -s tests -v
```

当前版本不包含特定厂商 SDK 的可运行烧录配置；未在实际 Beacon/通信模组上验证。
