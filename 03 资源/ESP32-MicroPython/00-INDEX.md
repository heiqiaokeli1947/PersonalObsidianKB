# 跨项目知识库索引

> 本文件由 `python tools/kb.py index` 自动生成，请勿手工编辑。
> 共 114 条 · 硬件已验证 110 · 仅代码推断 4 · 生成日期 2026-12-03
> 数据手册索引：[01-DATASHEETS.md](01-DATASHEETS.md)（`python tools/kb.py datasheets`）

## 按类型

### CON 硬约束（23）

| ID | 标题 | 平台 | 验证 | 标签 | 更新 |
|---|---|---|---|---|---|
| [CON-0001](entries/constraints/CON-0001-定时逻辑统一使用-ticks-ms-并避免对启动快照做差.md) | 定时逻辑统一使用 ticks_ms 并避免对启动快照做差 | ESP32-S3 | hardware / 2026-09-22 | [ticks, time, ntp] | 2026-11-15 |
| [CON-0002](entries/constraints/CON-0002-PWM-对象只在初始化时创建一次.md) | PWM 对象只在初始化时创建一次 | ESP32-S3 | hardware / 2026-11-08 | [pwm, bsp] | 2026-11-15 |
| [CON-0003](entries/constraints/CON-0003-配置热更新只能在主循环执行.md) | 配置热更新只能在主循环执行 | ESP32-S3 | hardware / 2026-11-08 | [web, concurrency, reload] | 2026-11-15 |
| [CON-0004](entries/constraints/CON-0004-数据库访问必须加锁且值以字符串存储.md) | 数据库访问必须加锁且值以字符串存储 | ESP32-S3 | hardware / 2026-11-08 | [btree, db, thread] | 2026-11-15 |
| [CON-0005](entries/constraints/CON-0005-I2C-总线长度不超过-1-5-米并使用-2-2k-上拉.md) | I2C 总线长度不超过 1.5 米并使用 2.2k 上拉 | ESP32-S3 | hardware | [i2c, hardware] | 2026-11-15 |
| [CON-0006](entries/constraints/CON-0006-传感器无效值统一为-9999-且-10-秒老化.md) | 传感器无效值统一为 -9999 且 10 秒老化 | ESP32-S3 | hardware / 2026-09-22 | [sensor, invalid, frontend] | 2026-11-15 |
| [CON-0007](entries/constraints/CON-0007-看门狗采用主循环活性检测-30-秒.md) | 看门狗采用主循环活性检测（30 秒） | ESP32-S3 | hardware / 2026-11-08 | [watchdog, wdt] | 2026-11-15 |
| [CON-0008](entries/constraints/CON-0008-ESP32-S3-的-LEDC-共-8-个-PWM-通道.md) | ESP32-S3 的 LEDC 共 8 个 PWM 通道 | ESP32-S3 | hardware | [esp32s3, pwm, ledc] | 2026-11-15 |
| [CON-0009](entries/constraints/CON-0009-ESP32-S3-Strapping-引脚仅-GPIO0-3-45-46.md) | ESP32-S3 Strapping 引脚仅 GPIO0/3/45/46 | ESP32-S3 | hardware | [esp32s3, pin, strapping] | 2026-11-15 |
| [CON-0010](entries/constraints/CON-0010-PMS5003I-需-SET-引脚接地切-I2C-并预热-10-秒.md) | PMS5003I 需 SET 引脚接地切 I2C 并预热 10 秒 | ESP32-S3 | hardware / 2026-11-13 | [pms5003, i2c, sensor, hotplug] | 2026-11-15 |
| [CON-0011](entries/constraints/CON-0011-温度传感器失效时散热必须满速兜底.md) | 温度传感器失效时散热必须满速兜底 | ESP32-S3 | hardware / 2026-11-08 | [thermal, fail-safe, fan] | 2026-11-15 |
| [CON-0012](entries/constraints/CON-0012-ESP32-S3-旋转编码器驱动需跳过-GPIO39-黑名单.md) | ESP32-S3 旋转编码器驱动需跳过 GPIO39 黑名单 | ESP32-S3 | hardware / 2026-11-08 | [rotary, encoder, esp32s3] | 2026-11-15 |
| [CON-0013](entries/constraints/CON-0013-水冷散热采用级联拓扑.md) | 水冷散热采用级联拓扑 | ESP32-S3 | hardware / 2026-11-08 | [thermal, pump, fan] | 2026-11-15 |
| [CON-0014](entries/constraints/CON-0014-控制逻辑每-tick-全流程执行-不做状态轮转.md) | 控制逻辑每 tick 全流程执行，不做状态轮转 | ESP32-S3 | hardware / 2026-11-08 | [fsm, loop, ramp] | 2026-11-15 |
| [CON-0015](entries/constraints/CON-0015-矩阵显示参数范围-速度与亮度均为-1-100.md) | 矩阵显示参数范围：速度与亮度均为 1~100 | ESP32-S3 | hardware / 2026-11-11 | [matrix, param, ui] | 2026-11-15 |
| [CON-0016](entries/constraints/CON-0016-使用-LVGL-必须烧录自编译固件且绑定版本固定.md) | 使用 LVGL 必须烧录自编译固件且绑定版本固定 | ESP32-S3 | hardware / 2026-11-15 | [lvgl, firmware, build, version] | 2026-11-15 |
| [CON-0017](entries/constraints/CON-0017-LVGL-固件必须使用-16MiB-Flash-与双-5MiB-OTA-槽分区.md) | LVGL 固件必须使用 16MiB Flash 与双 5MiB OTA 槽分区 | ESP32-S3 | hardware / 2026-11-15 | [lvgl, partition, ota, flash, font] | 2026-11-15 |
| [CON-0018](entries/constraints/CON-0018-固件-OTA-三条硬约束-仅非活动槽-仅-bin-分块写入.md) | 固件 OTA 三条硬约束：仅非活动槽、仅写 micropython.bin、分块流式写入 | ESP32-S3 | hardware / 2026-11-15 | [ota, firmware, partition] | 2026-11-16 |
| [CON-0019](entries/constraints/CON-0019-定时器回调内禁止阻塞操作-耗时动作交给主循环或线程.md) | 定时器回调内禁止阻塞操作，耗时动作交给主循环或线程 | ESP32-S3 | hardware / 2026-09-22 | [timer, blocking, watchdog, architecture] | 2026-11-16 |
| [CON-0020](entries/constraints/CON-0020-密码类参数写日志前必须脱敏-pwd-devicepwd-APPwd.md) | 密码类参数写日志前必须脱敏（pwd / devicepwd / APPwd） | ESP32-S3 | hardware / 2026-09-22 | [security, logging, wifi, config] | 2026-11-16 |
| [CON-0021](entries/constraints/CON-0021-错误响应必须携带可读-msg-errCode-1-不能只有错误码.md) | 错误响应必须携带可读 msg，errCode=-1 不能只有错误码 | ESP32-S3 | hardware / 2026-09-22 | [api, http, contract, frontend] | 2026-11-16 |
| [CON-0022](entries/constraints/CON-0022-rotary-irq-esp-py-默认禁用引脚含-GPIO33-37-编码器接线前先查黑名单.md) | rotary_irq_esp.py 默认禁用引脚含 GPIO33~37，编码器接线前先查黑名单 | ESP32-S3 | hardware / 2026-11-09 | [encoder, gpio, psram, hardware] | 2026-11-16 |
| [CON-0023](entries/constraints/CON-0023-ESP32-S3-SPI2-只支持整数分频-请求-61MHz-跳-80MHz-致花屏.md) | ESP32-S3 SPI2 只支持整数分频，请求 ≥61MHz 会跳到 80MHz 导致彩屏花屏 | ESP32-S3 | hardware / 2026-11-18 | [spi, clock, display, st7796] | 2026-11-19 |

### PAT 工程模式（20）

| ID | 标题 | 平台 | 验证 | 标签 | 更新 |
|---|---|---|---|---|---|
| [PAT-0001](entries/patterns/PAT-0001-三层架构-driver-硬件抽象-domain-业务-main-调度.md) | 三层架构：driver 硬件抽象 / domain 业务 / main 调度 | ESP32-S3 | hardware / 2026-11-08 | [architecture] | 2026-11-15 |
| [PAT-0002](entries/patterns/PAT-0002-FSM-公共基类-applyConfig-统一单位换算.md) | FSM 公共基类 + _applyConfig 统一单位换算 | ESP32-S3 | hardware / 2026-11-09 | [fsm, config, refactor] | 2026-11-15 |
| [PAT-0003](entries/patterns/PAT-0003-渐变限速并对-elapsed-做钳制.md) | 渐变限速并对 elapsed 做钳制 | ESP32-S3 | hardware / 2026-11-08 | [pwm, ramp, smooth] | 2026-11-15 |
| [PAT-0004](entries/patterns/PAT-0004-Web-配置写入使用声明式字段表.md) | Web 配置写入使用声明式字段表 | ESP32-S3 | hardware / 2026-09-22 | [web, validation, config] | 2026-11-15 |
| [PAT-0005](entries/patterns/PAT-0005-gzip-静态资源用-send-file-compressed-True-服务.md) | gzip 静态资源用 send_file(compressed=True) 服务 | ESP32-S3 | hardware / 2026-11-08 | [web, static, gzip] | 2026-11-15 |
| [PAT-0006](entries/patterns/PAT-0006-设备-AP-的-SSID-采用-设备IP-设备名称.md) | 设备 AP 的 SSID 采用「设备IP_设备名称」 | ESP32-S3 | hardware / 2026-11-09 | [wifi, ap, discovery] | 2026-11-15 |
| [PAT-0007](entries/patterns/PAT-0007-WiFi-重连使用全射频掉电重启.md) | WiFi 重连使用全射频掉电重启 | ESP32-S3 | hardware / 2026-10-07 | [wifi, reconnect, stability] | 2026-11-15 |
| [PAT-0008](entries/patterns/PAT-0008-传感器三级自愈-老化标记-重建总线-周期扫描.md) | 传感器三级自愈：老化标记 / 重建总线 / 周期扫描 | ESP32-S3 | hardware / 2026-11-13 | [i2c, sensor, hotplug, recovery] | 2026-12-03 |
| [PAT-0009](entries/patterns/PAT-0009-前端编辑期间暂停自动刷新-5-秒.md) | 前端编辑期间暂停自动刷新 5 秒 | ESP32-S3 | hardware / 2026-11-08 | [web, frontend, ux] | 2026-11-15 |
| [PAT-0010](entries/patterns/PAT-0010-静态响应加-Cache-Control-max-age-0.md) | 静态响应加 Cache-Control: max-age=0 | ESP32-S3 | hardware / 2026-11-11 | [web, cache, static] | 2026-11-15 |
| [PAT-0011](entries/patterns/PAT-0011-主循环固定-10Hz-节拍-每-tick-全流程执行.md) | 主循环固定 10Hz 节拍，所有周期任务每 tick 全流程执行 | ESP32-S3 | hardware / 2026-11-09 | [architecture, scheduling, ramp, timing] | 2026-11-16 |
| [PAT-0012](entries/patterns/PAT-0012-稳定固件-文件系统-Python-应用-双-OTA-共享-VFS.md) | 稳定固件 + 文件系统 Python 应用的架构，双 OTA 槽共享 VFS | ESP32-S3 | hardware / 2026-11-15 | [architecture, ota, deployment, lvgl] | 2026-11-16 |
| [PAT-0013](entries/patterns/PAT-0013-可恢复硬件异常在驱动层隔离不上抛到框架.md) | 可恢复的硬件异常在驱动层吞掉并告知框架，不上抛 | ESP32-S3 | hardware / 2026-11-16 | [lvgl, i2c, exception, robustness, ssd1306] | 2026-11-16 |
| [PAT-0014](entries/patterns/PAT-0014-配置读取三重防御-get-默认值-JSON-try-except-nv-v-def-归一化.md) | 配置读取三重防御：.get 默认值 + JSON try/except + nv(v,def) 归一化 | ESP32-S3 | hardware / 2026-09-22 | [config, json, defensive, btree] | 2026-11-16 |
| [PAT-0015](entries/patterns/PAT-0015-数据库方法用-try-finally-保证释放锁-异常路径不得跳过解锁.md) | 数据库方法用 try/finally 保证释放锁，异常路径不得跳过解锁 | ESP32-S3 | hardware / 2026-09-22 | [btree, lock, exception, thread] | 2026-11-16 |
| [PAT-0016](entries/patterns/PAT-0016-统计类数据节流落盘-60s-状态变更事件立即落盘.md) | 统计类数据节流落盘（60s），状态变更事件立即落盘 | ESP32-S3 | hardware / 2026-09-22 | [persistence, flash, wear, stats] | 2026-11-16 |
| [PAT-0017](entries/patterns/PAT-0017-移动端-768px-指标区固定两列-压缩内边距与字号避免折行.md) | 移动端（≤768px）指标区固定两列，压缩内边距与字号避免折行 | ESP32-S3 | hardware / 2026-11-11 | [frontend, responsive, layout, mobile] | 2026-11-16 |
| [PAT-0018](entries/patterns/PAT-0018-LVGL-多页界面刷新三原则-只刷可见页-值未变跳过-触摸期间暂停.md) | LVGL 多页界面刷新三原则：只刷可见页、值未变跳过、触摸期间暂停 | ESP32-S3 | hardware / 2026-11-21 | [lvgl, ui, performance, mult-page, refresh] | 2026-11-25 |
| [PAT-0019](entries/patterns/PAT-0019-自动手动模式控制权与参数组应用顺序-先应用上限再约束目标.md) | 自动/手动模式控制权与参数组应用顺序：自动模式下用户操作先切手动，先应用上限再约束目标 | ESP32-S3 | code-only | [control, auto-mode, manual-mode, parameters, ordering] | 2026-11-25 |
| [PAT-0020](entries/patterns/PAT-0020-直接刷姿态画布并错开刻度带更新预算.md) | 直接刷姿态画布并错开刻度带更新预算 | ESP32-S3 N16R8 | hardware / 2026-12-03 | [lvgl, pfd, spi, fps, scheduling] | 2026-12-03 |

### REC 参考实现（21）

| ID | 标题 | 平台 | 验证 | 标签 | 更新 |
|---|---|---|---|---|---|
| [REC-0001](entries/recipes/REC-0001-microdot-Web-框架与压缩静态资源服务.md) | microdot Web 框架与压缩静态资源服务 | ESP32-S3 | hardware / 2026-11-08 | [web, microdot, static] | 2026-11-15 |
| [REC-0002](entries/recipes/REC-0002-DBUtils-btree-加锁读写与配置合并.md) | DBUtils：btree 加锁读写与配置合并 | ESP32-S3 | hardware / 2026-11-08 | [btree, db, config] | 2026-11-15 |
| [REC-0003](entries/recipes/REC-0003-WiFi-管理-STA-重连-AP-配网-NTP-同步.md) | WiFi 管理：STA 重连、AP 配网、NTP 同步 | ESP32-S3 | hardware / 2026-10-07 | [wifi, ap, ntp] | 2026-11-15 |
| [REC-0004](entries/recipes/REC-0004-双色温-PWM-调光与功率校准曲线.md) | 双色温 PWM 调光与功率校准曲线 | ESP32-S3 | hardware / 2026-11-09 | [pwm, led, color-temp, calibration] | 2026-11-15 |
| [REC-0005](entries/recipes/REC-0005-I2C-传感器驱动族-BMP280-HDC1080-BH1750-LM75A-HTU21D-SHT20-PMS5003.md) | I2C 传感器驱动族（BMP280/HDC1080/BH1750/LM75A/HTU21D/SHT20/PMS5003） | ESP32-S3 | hardware / 2026-11-13 | [i2c, sensor, driver] | 2026-12-03 |
| [REC-0006](entries/recipes/REC-0006-旋转编码器驱动-双边沿中断.md) | 旋转编码器驱动（双边沿中断） | ESP32-S3 | hardware / 2026-11-11 | [rotary, encoder, input] | 2026-11-15 |
| [REC-0007](entries/recipes/REC-0007-矩阵动画与滚动文字.md) | 矩阵动画与滚动文字 | ESP32-S3 | hardware / 2026-11-11 | [matrix, ws2812, animation] | 2026-11-15 |
| [REC-0008](entries/recipes/REC-0008-Modbus-RTU-TCP-从库-uModBus.md) | Modbus RTU/TCP 从库（uModBus） | ESP32-S3 | hardware | [modbus, rs485, tcp] | 2026-11-15 |
| [REC-0009](entries/recipes/REC-0009-前端骨架-jQuery-Spectre-Chart-js-SweetAlert.md) | 前端骨架：jQuery + Spectre + Chart.js + SweetAlert | ESP32-S3 | hardware / 2026-11-11 | [frontend, static] | 2026-11-15 |
| [REC-0010](entries/recipes/REC-0010-LVGL-显示与触摸接入使用-ST77xx-与-FT6x36-纯-Python-驱动.md) | LVGL 显示与触摸接入使用 ST77xx 与 FT6x36 纯 Python 驱动 | ESP32-S3 | hardware / 2026-11-15 | [lvgl, display, touch, st7789, ft6236, spi, i2c] | 2026-11-15 |
| [REC-0011](entries/recipes/REC-0011-自编译-LVGL-固件构建基线.md) | 自编译 LVGL 固件构建基线 | ESP32-S3 | hardware / 2026-11-15 | [lvgl, build, idf, firmware, ota, manifest] | 2026-11-15 |
| [REC-0012](entries/recipes/REC-0012-ST7796U-480x320-SPI-彩屏-FT6336U-触摸接入参考.md) | ST7796U 480×320 SPI 彩屏 + FT6336U 触摸接入参考 | ESP32-S3 | hardware / 2026-11-18 | [lvgl, display, st7796, touch, recipe] | 2026-11-19 |
| [REC-0013](entries/recipes/REC-0013-LVGL-9-3-MicroPython-绑定-API-差异清单.md) | LVGL 9.3 MicroPython 绑定 API 差异清单（写应用前先看） | ESP32-S3 | hardware / 2026-11-21 | [lvgl, binding, api, ui, all] | 2026-11-26 |
| [REC-0014](entries/recipes/REC-0014-ESP32-S3-LVGL-屏幕截图回读-snapshot-take-离屏截取与主机转-PNG.md) | ESP32-S3 LVGL 屏幕截图回读：snapshot_take 离屏截取与主机转 PNG | ESP32-S3 | hardware / 2026-11-26 | [lvgl, debug, deploy, mpremote] | 2026-12-03 |
| [REC-0015](entries/recipes/REC-0015-LVGL-高频自绘仪表-canvas-micropython-viper-整幅填充-直推-SPI.md) | LVGL 高频自绘仪表：canvas + micropython.viper 整幅填充 + 直推 SPI | ESP32-S3 | hardware / 2026-11-26 | [lvgl, canvas, viper, spi, performance, bitmap-font, culling] | 2026-12-03 |
| [REC-0016](entries/recipes/REC-0016-LVGL-文件系统应用开发迭代与调测流程.md) | LVGL 文件系统应用开发迭代与调测流程（上传、冷启动、分阶段验证） | ESP32-S3 | hardware / 2026-11-25 | [lvgl, development, debug, deploy, mpremote] | 2026-12-03 |
| [REC-0017](entries/recipes/REC-0017-BNO085-SHTP-over-I2C-数据解析-Q14-四元数.md) | BNO085 SHTP over I2C 数据解析：分包、通道、Q14 四元数与欧拉角 | ESP32-S3 | hardware / 2026-12-02 | [bno085, shtp, i2c, quaternion, sensor, driver] | 2026-12-03 |
| [REC-0018](entries/recipes/REC-0018-湿球温度计算-AACOptimized-二分求解与动态气压回退.md) | 湿球温度计算：AACOptimized 二分求解与 BMP280 动态气压回退 | ESP32-S3 | code-only | [sensor, humidity, pressure, algorithm, hdc1080, bmp280] | 2026-12-03 |
| [REC-0019](entries/recipes/REC-0019-LVGL-滚轮校时时按年月限制日期.md) | LVGL 滚轮校时时按年月限制日期 | ESP32-S3 N16R8 | hardware / 2026-12-03 | [lvgl, roller, datetime, rtc] | 2026-12-03 |
| [REC-0020](entries/recipes/REC-0020-BNO085-HDC1080-DS3231-共享-SoftI2C-与故障恢复.md) | BNO085 HDC1080 DS3231 共享 SoftI2C 与故障恢复 | ESP32-S3 N16R8 | code-only | [i2c, bno085, hdc1080, ds3231, hotplug] | 2026-12-03 |
| [REC-0021](entries/recipes/REC-0021-MicroPython-串口解析-NMEA-地速和海拔.md) | MicroPython 串口解析 NMEA 地速和海拔 | ESP32-S3 N16R8 | hardware / 2026-12-03 | [gps, nmea, uart, micropython] | 2026-12-03 |

### PIT 踩坑与修复（46）

| ID | 标题 | 平台 | 验证 | 标签 | 更新 |
|---|---|---|---|---|---|
| [PIT-0001](entries/pitfalls/PIT-0001-亮度设为-0-直接写占空比导致状态未重置.md) | 亮度设为 0 直接写占空比导致状态未重置 | ESP32-S3 | hardware / 2026-11-09 | [light, state, persist] | 2026-11-15 |
| [PIT-0002](entries/pitfalls/PIT-0002-主循环阻塞导致渐变窗口被拉长.md) | 主循环阻塞导致渐变窗口被拉长 | ESP32-S3 | hardware / 2026-11-08 | [ramp, gc, wifi] | 2026-11-15 |
| [PIT-0003](entries/pitfalls/PIT-0003-单位换算只在-reloadConfig-遗漏.md) | 单位换算只在 reloadConfig 遗漏 | ESP32-S3 | hardware / 2026-09-22 | [config, reload, unit] | 2026-11-15 |
| [PIT-0004](entries/pitfalls/PIT-0004-扫描-AP-用-SSID-作唯一键导致条目被覆盖.md) | 扫描 AP 用 SSID 作唯一键导致条目被覆盖 | ESP32-S3 | hardware / 2026-11-09 | [wifi, scan, ap] | 2026-11-15 |
| [PIT-0005](entries/pitfalls/PIT-0005-文件大小相同被判定为已更新-上传未覆盖.md) | 文件大小相同被判定为已更新，上传未覆盖 | ESP32-S3 | hardware / 2026-11-11 | [deploy, mpremote, upload] | 2026-11-15 |
| [PIT-0006](entries/pitfalls/PIT-0006-未启用-PWM-通道测量到非零占空比.md) | 未启用 PWM 通道测量到非零占空比 | ESP32-S3 | hardware / 2026-11-09 | [pwm, oscilloscope, crosstalk] | 2026-11-15 |
| [PIT-0007](entries/pitfalls/PIT-0007-示波器-UI-死锁只能物理断电恢复.md) | 示波器 UI 死锁只能物理断电恢复 | ESP32-S3 | hardware / 2026-11-10 | [oscilloscope, siglent, recovery] | 2026-11-15 |
| [PIT-0008](entries/pitfalls/PIT-0008-mpremote-上传时用户程序仍在运行导致截断.md) | mpremote 上传时用户程序仍在运行导致截断 | ESP32-S3 | hardware / 2026-10-07 | [deploy, mpremote, repl] | 2026-11-15 |
| [PIT-0009](entries/pitfalls/PIT-0009-UART-read-可能返回-None-导致解析崩溃.md) | UART.read() 可能返回 None 导致解析崩溃 | ESP32-S3 | hardware | [uart, sensor, parsing] | 2026-11-15 |
| [PIT-0010](entries/pitfalls/PIT-0010-前端用-兜底把-0-0-当作无效值.md) | 前端用 || 兜底把 0.0 当作无效值 | ESP32-S3 | hardware | [frontend, javascript] | 2026-11-15 |
| [PIT-0011](entries/pitfalls/PIT-0011-MicroPython-的-bytearray-没有-clear-方法.md) | MicroPython 的 bytearray 没有 clear() 方法 | ESP32-S3 | hardware | [micropython, buffer] | 2026-12-03 |
| [PIT-0012](entries/pitfalls/PIT-0012-传感器失败日志按秒刷屏拖垮串口.md) | 传感器失败日志按秒刷屏拖垮串口 | ESP32-S3 | hardware / 2026-09-22 | [log, i2c, sensor] | 2026-11-15 |
| [PIT-0013](entries/pitfalls/PIT-0013-小步长调整时渐变效果消失.md) | 小步长调整时渐变效果消失 | ESP32-S3 | hardware / 2026-11-11 | [ramp, smooth, encoder] | 2026-11-15 |
| [PIT-0014](entries/pitfalls/PIT-0014-前端运行时间省略秒数导致误以为未增长.md) | 前端运行时间省略秒数导致误以为未增长 | ESP32-S3 | hardware / 2026-11-11 | [frontend, format] | 2026-11-15 |
| [PIT-0015](entries/pitfalls/PIT-0015-硬件驱动配置函数漏写寄存器导致参数不生效.md) | 硬件驱动配置函数漏写寄存器导致参数不生效 | ESP32-S3 | hardware / 2026-11-09 | [driver, register, i2c] | 2026-11-15 |
| [PIT-0016](entries/pitfalls/PIT-0016-死传感器驱动顶层导入拖慢启动.md) | 死传感器驱动顶层导入拖慢启动 | ESP32-S3 | hardware / 2026-11-09 | [import, startup, sensor] | 2026-11-15 |
| [PIT-0017](entries/pitfalls/PIT-0017-矩阵动画用固定帧间隔驱动导致卡顿.md) | 矩阵动画用固定帧间隔驱动导致卡顿 | ESP32-S3 | hardware / 2026-11-11 | [matrix, animation, timing] | 2026-11-15 |
| [PIT-0018](entries/pitfalls/PIT-0018-文件存在性检查用-uos-stat-更快.md) | 文件存在性检查用 uos.stat 更快 | ESP32-S3 | hardware / 2026-11-09 | [filesystem, performance] | 2026-11-15 |
| [PIT-0019](entries/pitfalls/PIT-0019-LVGL-固件在-2MiB-factory-分区上链接溢出.md) | LVGL 固件在 2MiB factory 分区上链接溢出 | ESP32-S3 | hardware / 2026-11-15 | [lvgl, partition, link, overflow] | 2026-11-15 |
| [PIT-0020](entries/pitfalls/PIT-0020-Windows-构建-LVGL-固件时-QSTR-展开超过-32KiB-命令限制.md) | Windows 构建 LVGL 固件时 QSTR 展开超过 32KiB 命令限制 | Windows 构建主机 | hardware / 2026-11-15 | [qstr, windows, build, toolchain] | 2026-11-15 |
| [PIT-0021](entries/pitfalls/PIT-0021-IDF-5-5-6-的-WiFi-认证枚举导致编译静态断言失败.md) | ESP-IDF 5.5.6 的 WiFi 认证枚举导致编译静态断言失败 | ESP32-S3 | hardware / 2026-11-15 | [idf, wifi, build, patch] | 2026-11-15 |
| [PIT-0022](entries/pitfalls/PIT-0022-LVGL-9-3-0-使用-I1-色彩格式会卡死.md) | LVGL 9.3.0 使用 LV_COLOR_FORMAT.I1 会卡死 | ESP32-S3 | hardware / 2026-11-15 | [lvgl, ssd1306, mono, display] | 2026-11-15 |
| [PIT-0023](entries/pitfalls/PIT-0023-LVGL-运行后软复位会出现巨额-MemoryError.md) | LVGL 运行后软复位会出现巨额 MemoryError | ESP32-S3 | hardware / 2026-11-15 | [lvgl, reset, memory] | 2026-11-15 |
| [PIT-0024](entries/pitfalls/PIT-0024-LVGL-event_loop-的-scheduled-计数不归还导致两次异常后永久停摆.md) | LVGL event_loop 的 scheduled 计数不归还，两次异常后 UI 永久停摆 | ESP32-S3 | hardware / 2026-11-16 | [lvgl, scheduler, exception, freeze, i2c] | 2026-11-16 |
| [PIT-0025](entries/pitfalls/PIT-0025-后台线程栈-4KiB-导致栈溢出重启循环.md) | 后台线程栈 4KiB 导致栈溢出重启循环，需 16KiB 并用 RTS+Ctrl-C 抢回 REPL | ESP32-S3 | hardware / 2026-11-16 | [thread, stack, watchdog, repl, recovery] | 2026-11-16 |
| [PIT-0026](entries/pitfalls/PIT-0026-SSD1306-逐像素二值化使单帧-flush-达-117ms.md) | SSD1306 逐像素 Python 二值化使单帧 flush 达 117ms，滚动动画吃掉近半 CPU | ESP32-S3 | hardware / 2026-11-16 | [lvgl, ssd1306, performance, flush] | 2026-11-16 |
| [PIT-0027](entries/pitfalls/PIT-0027-固件-OTA-未启用自动回滚需手动切槽或擦-otadata.md) | 固件 OTA 未启用自动回滚，写入失败后需手动切槽或擦 otadata | ESP32-S3 | hardware / 2026-11-15 | [ota, recovery, rollback, otadata] | 2026-11-16 |
| [PIT-0028](entries/pitfalls/PIT-0028-重复-CMake-配置会清空-LVGL-绑定.md) | 重复执行 CMake 配置会清空 LVGL 绑定，需补丁保证绑定目录不被重置 | ESP32-S3 | hardware / 2026-11-15 | [lvgl, build, cmake, firmware] | 2026-11-16 |
| [PIT-0029](entries/pitfalls/PIT-0029-死代码引用不存在的-STATUS-属性-运行到即-AttributeError.md) | 死代码引用不存在的 STATUS 属性，运行到即 AttributeError | ESP32-S3 | hardware / 2026-09-22 | [deadcode, refactor, attribute, runtime] | 2026-11-16 |
| [PIT-0030](entries/pitfalls/PIT-0030-N16R8-上-machine-SPI-2-默认-MISO-GPIO37-与-Octal-PSRAM-冲突.md) | N16R8 上 machine.SPI(2) 默认 MISO=GPIO37 与 Octal PSRAM 冲突，必须显式指定空闲 miso | ESP32-S3 | hardware / 2026-11-18 | [spi, psram, miso, watchdog] | 2026-11-19 |
| [PIT-0031](entries/pitfalls/PIT-0031-LVGL-同时挂载两个-display-Ctrl-C-后旧回调悬空触发-IllegalInstruction.md) | LVGL 同时挂载两个 display，Ctrl-C 后旧 display 回调悬空触发 IllegalInstruction | ESP32-S3 | hardware / 2026-11-18 | [lvgl, display, crash] | 2026-11-19 |
| [PIT-0032](entries/pitfalls/PIT-0032-ST77xx-彩屏颜色异常先在硬件层验证数据通路与字节序-再调镜像旋转.md) | ST77xx 彩屏颜色异常先在硬件层验证数据通路与字节序，再调镜像/旋转 | ESP32-S3 | hardware / 2026-11-18 | [lvgl, display, color, byteorder, st77xx] | 2026-11-19 |
| [PIT-0033](entries/pitfalls/PIT-0033-ft6x36-触摸坐标-width-height-传-swap-前原生分辨率-大端解析-INVERT-X-影响-Y-轴.md) | ft6x36 触摸坐标：width/height 传 swap 前原生分辨率、大端解析、INVERT_X 影响 Y 轴 | ESP32-S3 | hardware / 2026-11-18 | [touch, ft6x36, coordinate, i2c] | 2026-11-19 |
| [PIT-0034](entries/pitfalls/PIT-0034-LVGL-PARTIAL-缓冲高度须覆盖脏区域-无-TE-引脚撕裂不可消除-SD-卡改写共享-SPI-波特率.md) | LVGL PARTIAL 缓冲高度须覆盖脏区域，无 TE 引脚撕裂不可消除；SD 卡会改写共享 SPI 波特率 | ESP32-S3 | hardware / 2026-11-18 | [lvgl, display, tearing, buffer, spi] | 2026-11-19 |
| [PIT-0035](entries/pitfalls/PIT-0035-LVGL-9-3-绑定必须显式启动-tick-定时器调用-lv-tick-inc-否则整屏黑屏触摸无响应.md) | LVGL 9.3 绑定必须显式启动 tick 定时器调用 lv.tick_inc，否则整屏黑屏、触摸无响应 | ESP32-S3 | hardware / 2026-11-21 | [lvgl, tick, timer, black-screen] | 2026-11-25 |
| [PIT-0036](entries/pitfalls/PIT-0036-主循环禁止每轮-os-listdir-littlefs-遍历根目录约-110ms-把主循环压到-5Hz.md) | 主循环禁止每轮 os.listdir，littlefs 遍历根目录约 110ms 会把主循环压到 5Hz | ESP32-S3 | hardware / 2026-11-21 | [littlefs, filesystem, main-loop, performance, watchdog] | 2026-11-25 |
| [PIT-0037](entries/pitfalls/PIT-0037-LVGL-控件必须显式指定内置中文字体-内置字体无-fallback-符号需替换.md) | LVGL 控件必须显式指定内置中文字体，内置字体不支持 fallback，符号需替换为字体已有字符 | ESP32-S3 | hardware / 2026-11-21 | [lvgl, font, chinese, ui] | 2026-11-25 |
| [PIT-0038](entries/pitfalls/PIT-0038-MicroPython-ESP32-时间纪元-2000-01-01-NTP-秒需减-946684800-RTC-无效不伪造时间.md) | MicroPython ESP32 时间纪元为 2000-01-01，NTP 秒需减 946684800；RTC 无效时不得伪造时间 | ESP32-S3 | code-only | [time, ntp, rtc, epoch, timezone] | 2026-11-25 |
| [PIT-0039](entries/pitfalls/PIT-0039-I2C-从设备拉低-SDA-锁死整条总线-软复位无效必须-DTR-硬复位.md) | I2C 从设备拉低 SDA 会锁死整条总线，软复位无法解除，必须 DTR 硬复位 | ESP32-S3 | hardware / 2026-11-21 | [i2c, bus-lock, reset, dtr, touch, rtc] | 2026-11-25 |
| [PIT-0040](entries/pitfalls/PIT-0040-自写-raw-上传脚本会静默截断文件-部署后必须校验大小与-CRC-优先用-mpremote.md) | 自写 raw 上传脚本会静默截断文件，部署后必须校验大小与 CRC，优先用 mpremote | ESP32-S3 | hardware / 2026-11-21 | [deploy, upload, mpremote, crc, verification] | 2026-11-25 |
| [PIT-0041](entries/pitfalls/PIT-0041-mpremote-raw-REPL-执行会污染-LVGL-堆-LVGL-应用必须冷启动-main-py-验证.md) | mpremote raw-REPL 执行会污染 LVGL 堆，LVGL 应用必须冷启动 main.py 验证 | ESP32-S3 | hardware / 2026-11-26 | [lvgl, mpremote, repl, reset, memory, startup] | 2026-11-26 |
| [PIT-0042](entries/pitfalls/PIT-0042-LVGL-软件渲染避免整树-transform-rotation-与大面积渐变-罗盘刻度用位置法.md) | LVGL 软件渲染避免整树 transform_rotation 与大面积渐变，罗盘刻度用位置法 | ESP32-S3 | hardware / 2026-11-26 | [lvgl, performance, ui, animation] | 2026-11-26 |
| [PIT-0043](entries/pitfalls/PIT-0043-BNO085-时钟拉伸使硬件-I2C-扫不到-高频-SHTP-轮询会拖死整机.md) | BNO085 时钟拉伸使硬件 I2C 扫不到，高频 SHTP 轮询会拖死整机 | ESP32-S3 | hardware / 2026-12-02 | [bno085, shtp, i2c, softi2c, clock-stretching, recovery] | 2026-12-03 |
| [PIT-0044](entries/pitfalls/PIT-0044-I2C-触摸驱动一次读失败即永久禁用-自愈函数定义了却从未调用.md) | I2C 触摸驱动一次读失败即永久禁用，自愈函数定义了却从未调用 | ESP32-S3 | hardware / 2026-12-03 | [touch, ft6336, i2c, hot-plug, self-healing] | 2026-12-03 |
| [PIT-0045](entries/pitfalls/PIT-0045-地平线填充只实现单侧天空-滚转变号后天地颜色来回互换.md) | 地平线填充只实现单侧天空，滚转变号后天地颜色来回互换 | ESP32-S3 | hardware / 2026-12-03 | [adi, pfd, lvgl, rendering, geometry] | 2026-12-03 |
| [PIT-0046](entries/pitfalls/PIT-0046-LVGL-截图与-ST7796-实机黑白互换时检查显示反相.md) | LVGL 截图与 ST7796 实机黑白互换时检查显示反相 | ESP32-S3 N16R8 | hardware / 2026-12-03 | [lvgl, st7796, rgb565, inversion] | 2026-12-03 |

### TOOL 工具与设备（4）

| ID | 标题 | 平台 | 验证 | 标签 | 更新 |
|---|---|---|---|---|---|
| [TOOL-0001](entries/tooling/TOOL-0001-Siglent-SDS2204X-HD-示波器远程测量技能.md) | Siglent SDS2204X HD 示波器远程测量技能 | Siglent SDS2204X HD | hardware / 2026-11-15 | [scope, scpi, pwm, vnc, measurement] | 2026-11-15 |
| [TOOL-0002](entries/tooling/TOOL-0002-ESP32-S3-DevKitC-1-开发板硬件资料与引脚约束.md) | ESP32-S3 DevKitC-1 开发板硬件资料与引脚约束 | ESP32-S3 | hardware / 2026-11-15 | [board, pinout, esp32-s3, devkitc, hardware] | 2026-11-15 |
| [TOOL-0003](entries/tooling/TOOL-0003-传感器与芯片数据手册索引.md) | 传感器与芯片数据手册索引 | ESP32-S3 | hardware / 2026-11-15 | [datasheet, sensor, i2c, index] | 2026-11-15 |
| [TOOL-0004](entries/tooling/TOOL-0004-ESP32-S3-串口调试工具链-DTR-RTS-硬复位-冷启动串口捕获-mpremote-首连重试.md) | ESP32-S3 串口调试工具链：DTR/RTS 硬复位、冷启动串口捕获、mpremote 首连重试 | ESP32-S3 | hardware / 2026-11-26 | [mpremote, reset, deploy, recovery, lvgl] | 2026-11-26 |

## 待硬件验证（4）

- PAT-0019 自动/手动模式控制权与参数组应用顺序：自动模式下用户操作先切手动，先应用上限再约束目标（来源：SmartAquariumController:Doc/DESIGN.md）
- PIT-0038 MicroPython ESP32 时间纪元为 2000-01-01，NTP 秒需减 946684800；RTC 无效时不得伪造时间（来源：SmartAquariumController:Doc/DESIGN.md）
- REC-0018 湿球温度计算：AACOptimized 二分求解与 BMP280 动态气压回退（来源：ReadingLampController4ESP32S3:domain/AACOps.py）
- REC-0020 BNO085 HDC1080 DS3231 共享 SoftI2C 与故障恢复（来源：Cockpit@d570bce）

## 标签

lvgl(30) · i2c(16) · sensor(10) · display(7) · frontend(7) · mpremote(7) · wifi(7) · config(6) · deploy(6) · performance(6) · pwm(6) · recovery(6) · spi(6) · web(6) · build(5) · ota(5) · ramp(5) · touch(5) · ui(5) · watchdog(5) · architecture(4) · btree(4) · encoder(4) · firmware(4) · reset(4) · static(4) · animation(3) · ap(3) · bno085(3) · driver(3) · esp32s3(3) · exception(3) · hardware(3) · hotplug(3) · matrix(3) · ntp(3) · partition(3) · repl(3) · rtc(3) · ssd1306(3) · st7796(3) · thread(3) · api(2) · buffer(2) · db(2) · debug(2) · fan(2) · filesystem(2) · flash(2) · font(2) · fsm(2) · hdc1080(2) · idf(2) · memory(2) · micropython(2) · oscilloscope(2) · pfd(2) · psram(2) · refactor(2) · reload(2) · rotary(2) · scheduling(2) · shtp(2) · smooth(2) · startup(2) · thermal(2) · time(2) · timer(2) · timing(2) · uart(2) · upload(2) · adi(1) · algorithm(1) · all(1) · attribute(1) · auto-mode(1) · binding(1) · bitmap-font(1) · black-screen(1) · blocking(1) · bmp280(1) · board(1) · bsp(1) · bus-lock(1) · byteorder(1) · cache(1) · calibration(1) · canvas(1) · chinese(1) · clock(1) · clock-stretching(1) · cmake(1) · color(1) · color-temp(1) · concurrency(1) · contract(1) · control(1) · coordinate(1) · crash(1) · crc(1) · crosstalk(1) · culling(1) · datasheet(1) · datetime(1) · deadcode(1) · defensive(1) · deployment(1) · development(1) · devkitc(1) · discovery(1) · ds3231(1) · dtr(1) · epoch(1) · esp32-s3(1) · fail-safe(1) · flush(1) · format(1) · fps(1) · freeze(1) · ft6236(1) · ft6336(1) · ft6x36(1) · gc(1) · geometry(1) · gpio(1) · gps(1) · gzip(1) · hot-plug(1) · http(1) · humidity(1) · import(1) · index(1) · input(1) · invalid(1) · inversion(1) · javascript(1) · json(1) · layout(1) · led(1) · ledc(1) · light(1) · link(1) · littlefs(1) · lock(1) · log(1) · logging(1) · loop(1) · main-loop(1) · manifest(1) · manual-mode(1) · measurement(1) · microdot(1) · miso(1) · mobile(1) · modbus(1) · mono(1) · mult-page(1) · nmea(1) · ordering(1) · otadata(1) · overflow(1) · param(1) · parameters(1) · parsing(1) · patch(1) · persist(1) · persistence(1) · pin(1) · pinout(1) · pms5003(1) · pressure(1) · pump(1) · qstr(1) · quaternion(1) · recipe(1) · reconnect(1) · refresh(1) · register(1) · rendering(1) · responsive(1) · rgb565(1) · robustness(1) · rollback(1) · roller(1) · rs485(1) · runtime(1) · scan(1) · scheduler(1) · scope(1) · scpi(1) · security(1) · self-healing(1) · siglent(1) · softi2c(1) · st7789(1) · st77xx(1) · stability(1) · stack(1) · state(1) · stats(1) · strapping(1) · tcp(1) · tearing(1) · tick(1) · ticks(1) · timezone(1) · toolchain(1) · unit(1) · ux(1) · validation(1) · verification(1) · version(1) · viper(1) · vnc(1) · wdt(1) · wear(1) · windows(1) · ws2812(1)
