# build adapter

填入工程实际编译命令；记录工具链、board、配置与退出码，失败不得忽略。

通过上级 tools/run.py --root PROJECT build --run-id ID --allow-run 与项目 YAML 配置调用。核对真实授权，退出码和日志不等价于验收。
