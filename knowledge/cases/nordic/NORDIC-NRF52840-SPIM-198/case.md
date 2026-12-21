# SPIM3 发送损坏：检查 TX 缓冲区所在 AHB RAM

## 1. Problem Description

nRF52840 SPIM3 在特定 CPU/EasyDMA 访问条件下可能发错数据。

## 2. Engineering Environment

限定 Nordic Revision 1、CKAA-Cx0 / QIAA-Cx0；其他修订查自己的勘误，不据此推断。

## 3. Observed Behavior

官方描述 TX 损坏；没有发生频率、实测样本和工程板信息。

## 4. Expected Behavior

总线输出与准备好的 TX 向量完全一致。

## 5. Investigation Timeline

厂商给出条件、后果和规避；未公开完整诊断时间线。

## 6. Hypotheses

同一 RAM AHB slave 上的 CPU/EasyDMA 同周期访问符合异常条件；信号完整性、缓冲区生命周期和 SPI 模式错误仍是独立候选。

## 7. Failed Attempts

未提供，不能宣称降速或 volatile 已失效。

## 8. Root Cause Analysis

特定并发访问时仲裁未按预期阻塞，导向 SPIM3 TX 损坏；限定 Nordic 公布条件。 [S1]

## 9. Solution

给 TX 缓冲区专用 RAM AHB slave，隔离 CPU 应用数据；并同步禁止 CPU 在发送期间写 TX 缓冲区。 [S1]

## 10. Implementation Details

核对 SPI 实例、`SPIM3.TXD.PTR`、RAM AHB slave 边界和 MAP。仅把数组移到同一 slave 的不同偏移不是等价隔离。 [S1]

## 11. Verification Procedure

见 tests/verification.md。固定波形条件，做基线与规避配置的并发 A/B，比对 MOSI 完整字节。

## 12. Verification Results

公开原文有结论但无可复用原始数据；当前未上板。

## 13. Applicability & Limitations

不泛化到其它 SPIM 实例或未核对修订；一次无错误不能证明规避已覆盖实际负载。 [S1]

## 14. Lessons Learned

同时核对物理 RAM 分区和并发所有权；异常编号比模糊症状更适合检索。

## 15. Reuse Guidance

可执行 MAP 与驱动路径审查；贴合目标版本后可实施候选。最终必须用目标芯片和真实负载验证。

## 16. References

- [S1] [Anomaly 198，Conditions / Workaround](https://docs.nordicsemi.com/r/bundle/errata_nrf52840_rev1/page/err/nrf52840/rev1/latest/anomaly_840_198.html?contentId=5DcOyCIiWR6HM5qb9DJgZQ)
