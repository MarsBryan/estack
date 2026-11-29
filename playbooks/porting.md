# porting

Skills: investigate → architect → implement → review → verify → deliver

建立源/目标 board 及 SDK 差异表 → 映射 pin/IRQ/clock/flash/power → 适配板级代码 → 分别编译 → 目标实机验证。保留产品逻辑与原板回归。

输出：验收条件、变更摘要、验证状态/证据、风险及下一步。只有出现可复用失败时才加载 reflect。
