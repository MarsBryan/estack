# nRF Sniffer：RSSI 捕获门限可能隐藏 BLE 数据帧

## 1. Problem Description

排查某一方向 ATT 数据是否因 RSSI 门限而没进入捕获。该场景是官方能力衍生的诊断案例，不是实测报告。

## 2. Engineering Environment

Nordic nRF Sniffer、Wireshark、具备合法采集授权的测试连接。记录软件版本、接口、过滤项和独立端点日志。

## 3. Observed Behavior

官方文档定义按 RSSI 过滤的捕获行为。本文没有某个实际连接的观测数据。 [S1]

## 4. Expected Behavior

若报文被硬件接收且通过捕获条件，应进入捕获；业务交付另以接收端为准。

## 5. Investigation Timeline

官方资料不是故障时间线。建议先核查门限并取消门限采集，再检查目标连接、句柄和接收端。

## 6. Hypotheses

候选为捕获门限、跟链失败、射频漏捕、发送端本来未发，或收件应用未交付。

## 7. Failed Attempts

无来源支持的实际失败记录。保留从连接前开始的无门限 PCAP；不要把能打开但没有报文的文件标为通过。

## 8. Root Cause Analysis

工具过滤是观测层原因：低于设定下限的报文不进入该次捕获。它不能解释所有链路丢失。 [S1]

## 9. Solution

先不设置 RSSI 捕获条件定位有代表性的目标帧，再用显示条件缩窄视图并保留原始文件。

## 10. Implementation Details

区分 capture filter 与 display filter。可通过当前 Wireshark 版本提供的 RSSI 字段做显示筛选；按实际 ATT Value Handle 与 opcode 区分业务写和 CCCD。

## 11. Verification Procedure

见 tests/verification.md。同一原始文件的显示筛选可校验文件内排除逻辑；若要验证捕获阶段另做受控 A/B。

## 12. Verification Results

官方规则已核。未运行回放或硬件测试；无法判定某个产品是否丢包。

## 13. Applicability & Limitations

限定使用了该捕获功能的工具版本；不能从射频抓包结论推导 UART 交付、持续吞吐或客户兼容性。

## 14. Lessons Learned

先验证观测工具边界，再诊断被测模块；保留来自端点的独立证据。

## 15. Reuse Guidance

可自动检查非空及已知帧，未提供有效 RSSI 或无法解码时勿强行推断。若要判定丢字节，须用接收端字节比对。

## 16. References

[S1] [Nordic: Running nRF Sniffer](https://docs.nordicsemi.com/r/bundle/nrfutil/page/nrfutil-ble-sniffer/wireshark_sniffer_running.html)
