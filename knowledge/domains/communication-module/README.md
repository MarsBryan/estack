# Communication module

项目需填写：SoC/board、SDK、协议/区域、串口与流控、AT 指令集、工作模式、NVM、唤醒条件、RF 和功耗指标。

重点检查：AT parser 边界、异步事件、超时重试、串口首字节、睡眠/唤醒、状态恢复、掉电保存、区域/信道限制、协议计数器及凭据安全。BLE 检查连接与 GATT；LoRaWAN 检查 join、RX 窗口、ADR、帧计数器和区域配置（按适用性）。

验收：编译；AT 正常/错误/边界；上电和重启；通信端到端；休眠唤醒；按需求进行空口及功耗/RF 实测。具体阈值由产品定义。

来源：原 V0.1.0 通信模组工程检查清单（迁移基线 b257dde4620e7f52674c99da798655258d3b5e5e）；通用建议，非实测。按任务参照 [BLE](../ble/README.md)、[LoRaWAN](../lorawan/README.md)、[Low power](../low-power/README.md)、[RF](../rf/README.md)。具体接口与阈值归项目。
