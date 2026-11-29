# bugfix

Skills: investigate → implement → review → verify → deliver

遵守 embedded-mode 风险、状态与 Gate 规则。R1 可简化诊断但不得盲改。

1. 明确预期/实际行为、复现条件与验收（G1）；调查日志、状态及可区分的根因假设。不能复现时不宣称根因已确认。
2. 选择最小修复；涉及接口、状态机或高风险硬件行为时追加 architect 评估影响与回退（适用 G2）；实现并审查（G3）。
3. verify 检查原缺陷条件、修复效果及回归（G4）。必要测试无法执行记 BLOCKED/NOT_RUN，不宣称已修复；失败按证据回退。
4. deliver 区分已确认根因、假设性修复、未验证候选（G5）。

输出：复现证据、根因或假设、修复与回归证据、Gate、结果与下一步。有证据的可复用经验才加载 reflect。
