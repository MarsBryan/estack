# porting

Skills: investigate → architect → implement → review → verify → deliver

按 embedded-mode 的 Risk 与 Gate 选择活动。

1. Mapping：明确源/目标 board、SoC、SDK、工具链及验收；逐项核实 pin/IRQ/clock/flash/power 差异，未知标 UNKNOWN。
2. Adapt：设计最小板级适配，隔离产品逻辑；每个差异有映射、兼容及回退依据。
3. Change：实现并审查两平台影响。
4. Verify platforms：分别记录适用构建、源板回归、目标板实机结果；缺目标板或授权标缺口。
5. Delivery：差异映射与两平台证据逐项对应，报告未验证项、风险与回退；由 embedded-mode 决定退出。
