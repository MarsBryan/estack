# porting

Skills: investigate → architect → implement → review → verify → deliver

遵守 embedded-mode 风险、状态与 Gate 规则；按实际平台差异评估风险。

1. 明确源/目标 board、SoC、SDK、工具链及功能验收（G1）；核对 pin/IRQ/clock/flash/power 差异，不猜测未知项。
2. architect 设计最小板级适配，隔离产品逻辑，记录映射、兼容及回退（适用 G2）。
3. implement 与 review 评估两平台影响（G3），保留用户改动。
4. verify 分别执行适用构建、源板回归和目标板验证（G4）；缺目标板、授权或证据则阻塞相关验收。未经授权不烧录或擦除。
5. deliver 标明已验证平台、未验证项、风险及回退（G5）。

输出：差异映射、变更、平台对应证据、Gate、结果与下一步。有证据的可复用经验才加载 reflect。
