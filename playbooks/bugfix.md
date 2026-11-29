# bugfix

Skills: investigate → implement → review → verify → deliver

按 embedded-mode 的 Risk 与 Gate 选择活动；R1 仍诊断。

1. Reproduce：缺陷条件、预期/实际及证据明确；无法复现保留假设及缺项。
2. Fix：基于诊断最小修复；接口、状态机或高风险硬件行为追加 architect，完成影响及回退分析；实现并审查。
3. Regression：原缺陷条件、修复结果和受影响回归逐项有验证状态。
4. Delivery：区分已确认根因、假设性修复与未验证候选，由 embedded-mode 决定退出。
