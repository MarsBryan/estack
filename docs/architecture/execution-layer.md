# Execution Layer — V0.2.0 implementation

依据 ADR-001/002/003/004/008 与 [Data Contracts 1.0.0](data-contracts.md)。Python 执行确定性操作，不驱动 LLM、不替代 Harness，不判定工程语义正确性。

| 入口 | 职责 |
| --- | --- |
| tools/state.py | 初始化、读取、显式状态转换、风险升级、恢复与提交前门禁 |
| tools/gate.py | 校验适用默认门禁、声明的验收项与证据一致性 |
| tools/run.py | 新 YAML 配置入口（runner.py），保留旧 JSON CLI |
| tools/evidence.py | 录入结构化观察，核对上下文与引用 |
| tools/common.py | 路径检查、Git 指纹、锁、原子 JSON |

## 使用

先安装 requirements.txt；目标项目必须是已有 HEAD 的 Git 仓库，配置位于 .estack/project.yaml。以下命令从共享 eStack 根执行，PROJECT 代表实际目标项目路径。按风险决定是否持久化，不强制简单任务运行状态管理器。

    python tools/validate.py project PROJECT/.estack/project.yaml
    python tools/state.py --root PROJECT init TASK-001 feature R3
    python tools/state.py --root PROJECT show TASK-001
    python tools/state.py --root PROJECT context
    python tools/state.py --root PROJECT update TASK-001 PROJECT/.estack/candidate.json --expect SHA256
    python tools/run.py --root PROJECT build --run-id BUILD-001 --allow-run
    python tools/evidence.py --root PROJECT PROJECT/.estack/observation.json
    python tools/gate.py --root PROJECT TASK-001

show/init/update 输出 JSON（state 与当前文件 sha256）；从 state 复制并编辑候选 JSON，保存在 .estack 下而非普通源码目录，使用上一次读取的 sha256 作为 --expect。context 输出当前指纹；若需绑定固件，state.py 和 gate.py 的 --artifact PROJECT_RELATIVE_BINARY 放在子命令或 task 参数之前或其允许的位置，evidence.py 同样提供 --artifact。所有操作必须指向同一产物。命令示例不授权执行真实烧录。

## 状态转换与门禁

CREATED → PLANNED → EXECUTING → VERIFYING → COMPLETED。CREATED 可 BLOCKED；PLANNED/EXECUTING/VERIFYING 可按实现规则 BLOCKED/PARTIAL；EXECUTING/VERIFYING 可回退 PLANNED，VERIFYING 可回退 EXECUTING；BLOCKED/PARTIAL 恢复到 PLANNED；COMPLETED 不再更新。除 COMPLETED 外允许同状态更新。禁止降级风险；Inquiry 与 R0 对应，若转为修改任务，应开启新任务。进入 EXECUTING 需声明 G1 PASS 与判断记录，R2/R3 还需 G2。上下文或风险改变必须回到 PLANNED 并重置所有 Gate 和证据关联，再选择受影响验证。解除阻塞才恢复。

完成时必须通过 gate.issues；R1 默认 G1/G3/G4/G5，R2/R3 G1–G5；修改任务至少一个必要验证项。G1/G2/G3/G5 等适用非 G4 门禁需要判断记录（reason）。G4 证据必须匹配 task_id、check_id、层级、criterion（expected）、当前上下文以及有效 PASS，引用文件必须存在；重复 check ID 拒绝。L4–L6 必须提供目标板与实际产物哈希。必要项缺失或非 PASS 不能完成。执行层无法判断 Agent 是否遗漏了必要验收项或理由是否真实，必须人工/Agent 审查任务范围、计划和证据语义。

## 指纹、写入和隔离

context 使用当前 HEAD、所有 tracked 与非忽略 untracked 文件的路径及 SHA-256（含 tracked 删除标记，按路径字节排序）、project.yaml 文件 SHA-256、board 及可选固件 SHA-256。排除 .estack 运行数据；配置单独计算。忽略的构建输入、外部 SDK、项目知识、仪器配置等不自动指纹化，必须在配置/验收记录中显式追踪；不能把空值视作任意目标。路径、文件内容变化使旧证据不再匹配；实际构建产物变化时更新 context 并重规划。子模块/符号链接等不支持的文件布局会阻塞相关操作。

状态更新通过独占 lock 文件、文件内容 SHA-256 比较与同目录临时文件原子替换。初始化与证据写入使用原子不覆盖创建（要求文件系统支持硬链接）。异常终止遗留 lock 时需人工确认无活动写入者再移除，禁止自动抢锁。单项目协作机制并非分布式锁；不得并发修改工作树、配置或产物。证据记录经 collector 创建后不会被工具覆盖，但不提供防篡改签名或日志内容哈希，引用文件仍须妥善保存并审核。外部直接编辑状态/证据不受 CLI 限制。

## Runner 与证据

新模式以 --root 读取项目 YAML，要求非空 ref/name/board 与动作 argv；cwd 必须在项目根内、禁止路径穿越和符号链接。所有动作必须显式 --allow-run；flash 还需 --allow-flash，实际授权由人和 Agent 确认。命令以 argv、shell=False 执行；可信命令仍可有任意副作用，不是 OS 沙箱，不能自动判断脚本是否暗含烧录/擦除。先审查命令、设备、镜像与授权。默认 120 秒超时（124），启动失败 2，正常退出码传播；超时不保证终止所有派生进程。日志独占创建于 .estack/evidence/logs/，禁止重用 run-id；本地输出可能包含敏感数据，不应提交或未经审核分享。旧 --config JSON 模式仅为 V0.1.0 兼容，安全限制不同，新任务使用 --root。

Runner 仅产生原始日志与退出码，不自动产生 PASS。Agent/人工按 evidence schema 记录实际验收结果、来源、条件与项目内引用，再由 evidence.py 核对指纹并录入独立 evidence ID。不得用模拟烧录、退出码或自述代替真实硬件测试。Gate Checker 输出 PASS 仅表示已声明的记录一致，不是独立验收。

## 验证与待办

tests/test_execution.py：临时 Git 仓库、模拟工具进程，覆盖状态转换、风险、CAS、完成门禁、证据失效、引用、权限、退出码、超时、新 CLI。无物理硬件操作。与原契约及旧 Runner 测试一并运行。阶段 6 仍需实际 Harness、跨平台/文件系统验证、共享版本解析、依赖锁定、真实项目与仪器试点；重试预算由 Agent 判断，不新增自动重试。没有自动证明证据真实性、自动选择必要测试或自动审查日志秘密的能力。
