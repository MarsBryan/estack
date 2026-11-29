# test adapter

填入真实的软件测试或 HIL 命令；退出码不能代替单项验收证据，实机不足标记 NOT_RUN/BLOCKED。

通过上级 tools/run.py --root PROJECT test --run-id ID --allow-run 与项目 YAML 配置调用。核对真实授权，退出码和日志不等价于验收。
