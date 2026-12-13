# CustomMicropython

[[01 项目/项目索引|项目索引]] · [[02 领域/嵌入式开发|嵌入式开发]]

以下条目来自原库的项目关联记录。

## 硬约束（4）

- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0016-使用-LVGL-必须烧录自编译固件且绑定版本固定|CON-0016 · 使用 LVGL 必须烧录自编译固件且绑定版本固定]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0017-LVGL-固件必须使用-16MiB-Flash-与双-5MiB-OTA-槽分区|CON-0017 · LVGL 固件必须使用 16MiB Flash 与双 5MiB OTA 槽分区]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0018-固件-OTA-三条硬约束-仅非活动槽-仅-bin-分块写入|CON-0018 · 固件 OTA 三条硬约束：仅非活动槽、仅写 micropython.bin、分块流式写入]]
- [[03 资源/ESP32-MicroPython/entries/constraints/CON-0023-ESP32-S3-SPI2-只支持整数分频-请求-61MHz-跳-80MHz-致花屏|CON-0023 · ESP32-S3 SPI2 只支持整数分频，请求 ≥61MHz 会跳到 80MHz 导致彩屏花屏]]

## 工程模式（2）

- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0012-稳定固件-文件系统-Python-应用-双-OTA-共享-VFS|PAT-0012 · 稳定固件 + 文件系统 Python 应用的架构，双 OTA 槽共享 VFS]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0013-可恢复硬件异常在驱动层隔离不上抛到框架|PAT-0013 · 可恢复的硬件异常在驱动层吞掉并告知框架，不上抛]]

## 参考实现（4）

- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0010-LVGL-显示与触摸接入使用-ST77xx-与-FT6x36-纯-Python-驱动|REC-0010 · LVGL 显示与触摸接入使用 ST77xx 与 FT6x36 纯 Python 驱动]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0011-自编译-LVGL-固件构建基线|REC-0011 · 自编译 LVGL 固件构建基线]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0012-ST7796U-480x320-SPI-彩屏-FT6336U-触摸接入参考|REC-0012 · ST7796U 480×320 SPI 彩屏 + FT6336U 触摸接入参考]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0016-LVGL-文件系统应用开发迭代与调测流程|REC-0016 · LVGL 文件系统应用开发迭代与调测流程（上传、冷启动、分阶段验证）]]

## 踩坑与修复（15）

- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0019-LVGL-固件在-2MiB-factory-分区上链接溢出|PIT-0019 · LVGL 固件在 2MiB factory 分区上链接溢出]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0020-Windows-构建-LVGL-固件时-QSTR-展开超过-32KiB-命令限制|PIT-0020 · Windows 构建 LVGL 固件时 QSTR 展开超过 32KiB 命令限制]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0021-IDF-5-5-6-的-WiFi-认证枚举导致编译静态断言失败|PIT-0021 · ESP-IDF 5.5.6 的 WiFi 认证枚举导致编译静态断言失败]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0022-LVGL-9-3-0-使用-I1-色彩格式会卡死|PIT-0022 · LVGL 9.3.0 使用 LV_COLOR_FORMAT.I1 会卡死]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0023-LVGL-运行后软复位会出现巨额-MemoryError|PIT-0023 · LVGL 运行后软复位会出现巨额 MemoryError]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0024-LVGL-event_loop-的-scheduled-计数不归还导致两次异常后永久停摆|PIT-0024 · LVGL event_loop 的 scheduled 计数不归还，两次异常后 UI 永久停摆]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0025-后台线程栈-4KiB-导致栈溢出重启循环|PIT-0025 · 后台线程栈 4KiB 导致栈溢出重启循环，需 16KiB 并用 RTS+Ctrl-C 抢回 REPL]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0026-SSD1306-逐像素二值化使单帧-flush-达-117ms|PIT-0026 · SSD1306 逐像素 Python 二值化使单帧 flush 达 117ms，滚动动画吃掉近半 CPU]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0027-固件-OTA-未启用自动回滚需手动切槽或擦-otadata|PIT-0027 · 固件 OTA 未启用自动回滚，写入失败后需手动切槽或擦 otadata]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0028-重复-CMake-配置会清空-LVGL-绑定|PIT-0028 · 重复执行 CMake 配置会清空 LVGL 绑定，需补丁保证绑定目录不被重置]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0030-N16R8-上-machine-SPI-2-默认-MISO-GPIO37-与-Octal-PSRAM-冲突|PIT-0030 · N16R8 上 machine.SPI(2) 默认 MISO=GPIO37 与 Octal PSRAM 冲突，必须显式指定空闲 miso]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0031-LVGL-同时挂载两个-display-Ctrl-C-后旧回调悬空触发-IllegalInstruction|PIT-0031 · LVGL 同时挂载两个 display，Ctrl-C 后旧 display 回调悬空触发 IllegalInstruction]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0032-ST77xx-彩屏颜色异常先在硬件层验证数据通路与字节序-再调镜像旋转|PIT-0032 · ST77xx 彩屏颜色异常先在硬件层验证数据通路与字节序，再调镜像/旋转]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0033-ft6x36-触摸坐标-width-height-传-swap-前原生分辨率-大端解析-INVERT-X-影响-Y-轴|PIT-0033 · ft6x36 触摸坐标：width/height 传 swap 前原生分辨率、大端解析、INVERT_X 影响 Y 轴]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0034-LVGL-PARTIAL-缓冲高度须覆盖脏区域-无-TE-引脚撕裂不可消除-SD-卡改写共享-SPI-波特率|PIT-0034 · LVGL PARTIAL 缓冲高度须覆盖脏区域，无 TE 引脚撕裂不可消除；SD 卡会改写共享 SPI 波特率]]

## 工具与设备（1）

- [[03 资源/ESP32-MicroPython/entries/tooling/TOOL-0002-ESP32-S3-DevKitC-1-开发板硬件资料与引脚约束|TOOL-0002 · ESP32-S3 DevKitC-1 开发板硬件资料与引脚约束]]
