# Deep Retention 唤醒：区分 RAM 保留与硬件重配

## 1. Problem Description

预防深度保留唤醒后业务状态被清空、或保留状态仍在但外设没有恢复。此为官方约束案例，不是假定发生的现场故障。

## 2. Engineering Environment

TC321x 与单连接 SDK；具体芯片、SDK patch、链接脚本、保留大小须随工程确认。

## 3. Observed Behavior

官方区分 suspend、deep sleep、deep sleep retention、shutdown；deep retention 不等于保持外设寄存器。

## 4. Expected Behavior

分类后只恢复该路径丢失的硬件状态；确实位于保留区的变量不被冷启动初始化覆盖。

## 5. Investigation Timeline

资料提供唤醒流程和 API，不提供该项目的故障排查时间线。

## 6. Hypotheses

候选：实际未进入 retention；变量落在非保留区；boot 初始化覆盖；外设寄存器复位后未恢复。对各项分别留证。

## 7. Failed Attempts

来源未记录失败尝试；不要把重复执行完整冷启动当作已经验证的修法。

## 8. Root Cause Analysis

保留 SRAM、外设状态重置和冷启动路径是不同条件。错误分类或段布局可分别造成相似现象。 [S1]

## 9. Solution

先记录唤醒分类，再看 MAP/链接段与初始化路径，再按实际 SDK 样例恢复必要硬件。 [S1]

## 10. Implementation Details

`pm_is_MCU_deepRetentionWakeup()` 返回 1 表示 retention 唤醒；0 不区分上电与普通 deep sleep。核对 `user_init_normal` / `user_init_deepRetn`。文档跨系列容量示例不作 TC321x 固定值。 [S1]

## 11. Verification Procedure

见 tests/verification.md。分开触发冷启动、suspend 和 retention；用哨兵、入口计数与实际 BLE 恢复信号验收。

## 12. Verification Results

官方描述确认；当前试行没有示波器、MAP 或设备运行结果。

## 13. Applicability & Limitations

SDK BLE PM 的适用链路角色和状态须按所用版本核对。不可把旧 B85/B87 示例、容量或功耗直接套到 TC321x。 [S1]

## 14. Lessons Learned

低功耗优化先验证恢复正确，再比较事件电荷和平均电流。

## 15. Reuse Guidance

适合制定诊断计划。可自动审查 MAP 和启动分支；实际保留与唤醒恢复需真机。SDK/链接条件不符时重新调查。

## 16. References

- [S1] [Low Power Management → TC321x Low Power Mode、API pm_is_MCU_deepRetentionWakeup、BLE PM for Link Layer](https://doc.telink-semi.cn/doc/en/software/res/sdk/ble/tc_ble_en/tc_ble_single_connection_en/)
