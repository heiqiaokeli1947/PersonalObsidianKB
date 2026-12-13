# Aotomizer4ESP32S3

[[01 项目/项目索引|项目索引]] · [[02 领域/嵌入式开发|嵌入式开发]]

以下条目来自原库的项目关联记录。

## 硬约束（11）

- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0001-定时逻辑统一使用-ticks-ms-并避免对启动快照做差|CON-0001 · 定时逻辑统一使用 ticks_ms 并避免对启动快照做差]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0002-PWM-对象只在初始化时创建一次|CON-0002 · PWM 对象只在初始化时创建一次]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0003-配置热更新只能在主循环执行|CON-0003 · 配置热更新只能在主循环执行]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0004-数据库访问必须加锁且值以字符串存储|CON-0004 · 数据库访问必须加锁且值以字符串存储]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0005-I2C-总线长度不超过-1-5-米并使用-2-2k-上拉|CON-0005 · I2C 总线长度不超过 1.5 米并使用 2.2k 上拉]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0006-传感器无效值统一为-9999-且-10-秒老化|CON-0006 · 传感器无效值统一为 -9999 且 10 秒老化]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0007-看门狗采用主循环活性检测-30-秒|CON-0007 · 看门狗采用主循环活性检测（30 秒）]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0011-温度传感器失效时散热必须满速兜底|CON-0011 · 温度传感器失效时散热必须满速兜底]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0019-定时器回调内禁止阻塞操作-耗时动作交给主循环或线程|CON-0019 · 定时器回调内禁止阻塞操作，耗时动作交给主循环或线程]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0020-密码类参数写日志前必须脱敏-pwd-devicepwd-APPwd|CON-0020 · 密码类参数写日志前必须脱敏（pwd / devicepwd / APPwd）]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0021-错误响应必须携带可读-msg-errCode-1-不能只有错误码|CON-0021 · 错误响应必须携带可读 msg，errCode=-1 不能只有错误码]]

## 工程模式（13）

- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0001-三层架构-driver-硬件抽象-domain-业务-main-调度|PAT-0001 · 三层架构：driver 硬件抽象 / domain 业务 / main 调度]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0002-FSM-公共基类-applyConfig-统一单位换算|PAT-0002 · FSM 公共基类 + _applyConfig 统一单位换算]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0003-渐变限速并对-elapsed-做钳制|PAT-0003 · 渐变限速并对 elapsed 做钳制]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0004-Web-配置写入使用声明式字段表|PAT-0004 · Web 配置写入使用声明式字段表]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0005-gzip-静态资源用-send-file-compressed-True-服务|PAT-0005 · gzip 静态资源用 send_file(compressed=True) 服务]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0007-WiFi-重连使用全射频掉电重启|PAT-0007 · WiFi 重连使用全射频掉电重启]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0008-传感器三级自愈-老化标记-重建总线-周期扫描|PAT-0008 · 传感器三级自愈：老化标记 / 重建总线 / 周期扫描]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0009-前端编辑期间暂停自动刷新-5-秒|PAT-0009 · 前端编辑期间暂停自动刷新 5 秒]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0010-静态响应加-Cache-Control-max-age-0|PAT-0010 · 静态响应加 Cache-Control: max-age=0]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0011-主循环固定-10Hz-节拍-每-tick-全流程执行|PAT-0011 · 主循环固定 10Hz 节拍，所有周期任务每 tick 全流程执行]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0014-配置读取三重防御-get-默认值-JSON-try-except-nv-v-def-归一化|PAT-0014 · 配置读取三重防御：.get 默认值 + JSON try/except + nv(v,def) 归一化]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0015-数据库方法用-try-finally-保证释放锁-异常路径不得跳过解锁|PAT-0015 · 数据库方法用 try/finally 保证释放锁，异常路径不得跳过解锁]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0016-统计类数据节流落盘-60s-状态变更事件立即落盘|PAT-0016 · 统计类数据节流落盘（60s），状态变更事件立即落盘]]

## 参考实现（5）

- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0001-microdot-Web-框架与压缩静态资源服务|REC-0001 · microdot Web 框架与压缩静态资源服务]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0002-DBUtils-btree-加锁读写与配置合并|REC-0002 · DBUtils：btree 加锁读写与配置合并]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0003-WiFi-管理-STA-重连-AP-配网-NTP-同步|REC-0003 · WiFi 管理：STA 重连、AP 配网、NTP 同步]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0005-I2C-传感器驱动族-BMP280-HDC1080-BH1750-LM75A-HTU21D-SHT20-PMS5003|REC-0005 · I2C 传感器驱动族（BMP280/HDC1080/BH1750/LM75A/HTU21D/SHT20/PMS5003）]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0009-前端骨架-jQuery-Spectre-Chart-js-SweetAlert|REC-0009 · 前端骨架：jQuery + Spectre + Chart.js + SweetAlert]]

## 踩坑与修复（10）

- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0002-主循环阻塞导致渐变窗口被拉长|PIT-0002 · 主循环阻塞导致渐变窗口被拉长]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0003-单位换算只在-reloadConfig-遗漏|PIT-0003 · 单位换算只在 reloadConfig 遗漏]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0004-扫描-AP-用-SSID-作唯一键导致条目被覆盖|PIT-0004 · 扫描 AP 用 SSID 作唯一键导致条目被覆盖]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0008-mpremote-上传时用户程序仍在运行导致截断|PIT-0008 · mpremote 上传时用户程序仍在运行导致截断]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0009-UART-read-可能返回-None-导致解析崩溃|PIT-0009 · UART.read() 可能返回 None 导致解析崩溃]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0010-前端用-兜底把-0-0-当作无效值|PIT-0010 · 前端用 || 兜底把 0.0 当作无效值]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0011-MicroPython-的-bytearray-没有-clear-方法|PIT-0011 · MicroPython 的 bytearray 没有 clear() 方法]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0012-传感器失败日志按秒刷屏拖垮串口|PIT-0012 · 传感器失败日志按秒刷屏拖垮串口]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0016-死传感器驱动顶层导入拖慢启动|PIT-0016 · 死传感器驱动顶层导入拖慢启动]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0029-死代码引用不存在的-STATUS-属性-运行到即-AttributeError|PIT-0029 · 死代码引用不存在的 STATUS 属性，运行到即 AttributeError]]

## 工具与设备（1）

- [[03 资源/ESP32-MicroPython/entries/tooling/TOOL-0002-ESP32-S3-DevKitC-1-开发板硬件资料与引脚约束|TOOL-0002 · ESP32-S3 DevKitC-1 开发板硬件资料与引脚约束]]
