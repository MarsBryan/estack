---
name: deliver
description: Delivery：汇总验收、审查、版本、证据与剩余风险，支持 G5 和任务退出。
---

# deliver

1. Account：逐项核对验收、适用 Gate、审查及 Evidence；记录 Git/固件、目标板、SDK、构建配置（按适用性）、变更、未验证项、风险及回退。
2. Decide：按 embedded-mode 退出规则选择 COMPLETED/BLOCKED/PARTIAL。G5 是记录完整性而非 G4；必要证据缺失标候选，风险接受不等于 PASS。确认的范围调整保留原结果及理由、重评 Gate。
3. Report：简单任务简报，复杂任务更新 task.md 和适用状态；发布、tag、push 或覆盖产物需授权。

完成：每个验收有结果或明确缺口；结论与 Evidence 一致，下一步及适用回退可执行。
