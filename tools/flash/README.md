# flash adapter

填入厂商烧录 CLI；核对设备、镜像、地址、是否擦除及授权。默认不执行，必须提供 --allow-flash。

通过上级 tools/run.py --root PROJECT flash --run-id ID --allow-run --allow-flash 与项目 YAML 配置调用。核对真实授权，退出码和日志不等价于验收。
