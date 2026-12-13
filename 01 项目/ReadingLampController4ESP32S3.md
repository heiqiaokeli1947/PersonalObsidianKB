# ReadingLampController4ESP32S3

[[01 项目/项目索引|项目索引]] · [[02 领域/嵌入式开发|嵌入式开发]]

以下条目来自原库的项目关联记录。

## 硬约束（13）

- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0001-定时逻辑统一使用-ticks-ms-并避免对启动快照做差|CON-0001 · 定时逻辑统一使用 ticks_ms 并避免对启动快照做差]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0002-PWM-对象只在初始化时创建一次|CON-0002 · PWM 对象只在初始化时创建一次]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0003-配置热更新只能在主循环执行|CON-0003 · 配置热更新只能在主循环执行]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0004-数据库访问必须加锁且值以字符串存储|CON-0004 · 数据库访问必须加锁且值以字符串存储]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0005-I2C-总线长度不超过-1-5-米并使用-2-2k-上拉|CON-0005 · I2C 总线长度不超过 1.5 米并使用 2.2k 上拉]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0006-传感器无效值统一为-9999-且-10-秒老化|CON-0006 · 传感器无效值统一为 -9999 且 10 秒老化]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0007-看门狗采用主循环活性检测-30-秒|CON-0007 · 看门狗采用主循环活性检测（30 秒）]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0010-PMS5003I-需-SET-引脚接地切-I2C-并预热-10-秒|CON-0010 · PMS5003I 需 SET 引脚接地切 I2C 并预热 10 秒]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0012-ESP32-S3-旋转编码器驱动需跳过-GPIO39-黑名单|CON-0012 · ESP32-S3 旋转编码器驱动需跳过 GPIO39 黑名单]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0013-水冷散热采用级联拓扑|CON-0013 · 水冷散热采用级联拓扑]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0014-控制逻辑每-tick-全流程执行-不做状态轮转|CON-0014 · 控制逻辑每 tick 全流程执行，不做状态轮转]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0015-矩阵显示参数范围-速度与亮度均为-1-100|CON-0015 · 矩阵显示参数范围：速度与亮度均为 1~100]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0022-rotary-irq-esp-py-默认禁用引脚含-GPIO33-37-编码器接线前先查黑名单|CON-0022 · rotary_irq_esp.py 默认禁用引脚含 GPIO33~37，编码器接线前先查黑名单]]

## 工程模式（9）

- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0001-三层架构-driver-硬件抽象-domain-业务-main-调度|PAT-0001 · 三层架构：driver 硬件抽象 / domain 业务 / main 调度]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0002-FSM-公共基类-applyConfig-统一单位换算|PAT-0002 · FSM 公共基类 + _applyConfig 统一单位换算]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0003-渐变限速并对-elapsed-做钳制|PAT-0003 · 渐变限速并对 elapsed 做钳制]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0005-gzip-静态资源用-send-file-compressed-True-服务|PAT-0005 · gzip 静态资源用 send_file(compressed=True) 服务]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0006-设备-AP-的-SSID-采用-设备IP-设备名称|PAT-0006 · 设备 AP 的 SSID 采用「设备IP_设备名称」]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0008-传感器三级自愈-老化标记-重建总线-周期扫描|PAT-0008 · 传感器三级自愈：老化标记 / 重建总线 / 周期扫描]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0010-静态响应加-Cache-Control-max-age-0|PAT-0010 · 静态响应加 Cache-Control: max-age=0]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0011-主循环固定-10Hz-节拍-每-tick-全流程执行|PAT-0011 · 主循环固定 10Hz 节拍，所有周期任务每 tick 全流程执行]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0017-移动端-768px-指标区固定两列-压缩内边距与字号避免折行|PAT-0017 · 移动端（≤768px）指标区固定两列，压缩内边距与字号避免折行]]

## 参考实现（9）

- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0001-microdot-Web-框架与压缩静态资源服务|REC-0001 · microdot Web 框架与压缩静态资源服务]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0002-DBUtils-btree-加锁读写与配置合并|REC-0002 · DBUtils：btree 加锁读写与配置合并]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0003-WiFi-管理-STA-重连-AP-配网-NTP-同步|REC-0003 · WiFi 管理：STA 重连、AP 配网、NTP 同步]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0004-双色温-PWM-调光与功率校准曲线|REC-0004 · 双色温 PWM 调光与功率校准曲线]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0005-I2C-传感器驱动族-BMP280-HDC1080-BH1750-LM75A-HTU21D-SHT20-PMS5003|REC-0005 · I2C 传感器驱动族（BMP280/HDC1080/BH1750/LM75A/HTU21D/SHT20/PMS5003）]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0006-旋转编码器驱动-双边沿中断|REC-0006 · 旋转编码器驱动（双边沿中断）]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0007-矩阵动画与滚动文字|REC-0007 · 矩阵动画与滚动文字]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0009-前端骨架-jQuery-Spectre-Chart-js-SweetAlert|REC-0009 · 前端骨架：jQuery + Spectre + Chart.js + SweetAlert]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0018-湿球温度计算-AACOptimized-二分求解与动态气压回退|REC-0018 · 湿球温度计算：AACOptimized 二分求解与 BMP280 动态气压回退]] 〔仅代码推断〕

## 踩坑与修复（15）

- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0001-亮度设为-0-直接写占空比导致状态未重置|PIT-0001 · 亮度设为 0 直接写占空比导致状态未重置]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0002-主循环阻塞导致渐变窗口被拉长|PIT-0002 · 主循环阻塞导致渐变窗口被拉长]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0004-扫描-AP-用-SSID-作唯一键导致条目被覆盖|PIT-0004 · 扫描 AP 用 SSID 作唯一键导致条目被覆盖]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0005-文件大小相同被判定为已更新-上传未覆盖|PIT-0005 · 文件大小相同被判定为已更新，上传未覆盖]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0006-未启用-PWM-通道测量到非零占空比|PIT-0006 · 未启用 PWM 通道测量到非零占空比]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0007-示波器-UI-死锁只能物理断电恢复|PIT-0007 · 示波器 UI 死锁只能物理断电恢复]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0008-mpremote-上传时用户程序仍在运行导致截断|PIT-0008 · mpremote 上传时用户程序仍在运行导致截断]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0010-前端用-兜底把-0-0-当作无效值|PIT-0010 · 前端用 || 兜底把 0.0 当作无效值]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0012-传感器失败日志按秒刷屏拖垮串口|PIT-0012 · 传感器失败日志按秒刷屏拖垮串口]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0013-小步长调整时渐变效果消失|PIT-0013 · 小步长调整时渐变效果消失]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0014-前端运行时间省略秒数导致误以为未增长|PIT-0014 · 前端运行时间省略秒数导致误以为未增长]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0015-硬件驱动配置函数漏写寄存器导致参数不生效|PIT-0015 · 硬件驱动配置函数漏写寄存器导致参数不生效]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0016-死传感器驱动顶层导入拖慢启动|PIT-0016 · 死传感器驱动顶层导入拖慢启动]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0017-矩阵动画用固定帧间隔驱动导致卡顿|PIT-0017 · 矩阵动画用固定帧间隔驱动导致卡顿]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0018-文件存在性检查用-uos-stat-更快|PIT-0018 · 文件存在性检查用 uos.stat 更快]]

## 工具与设备（3）

- [[03 资源/ESP32-MicroPython/entries/tooling/TOOL-0001-Siglent-SDS2204X-HD-示波器远程测量技能|TOOL-0001 · Siglent SDS2204X HD 示波器远程测量技能]]
- [[03 资源/ESP32-MicroPython/entries/tooling/TOOL-0002-ESP32-S3-DevKitC-1-开发板硬件资料与引脚约束|TOOL-0002 · ESP32-S3 DevKitC-1 开发板硬件资料与引脚约束]]
- [[03 资源/ESP32-MicroPython/entries/tooling/TOOL-0003-传感器与芯片数据手册索引|TOOL-0003 · 传感器与芯片数据手册索引]]
