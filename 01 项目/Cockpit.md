# Cockpit

[[01 项目/项目索引|项目索引]] · [[02 领域/嵌入式开发|嵌入式开发]]

以下条目来自原库的项目关联记录。

## 工程模式（1）

- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0020-直接刷姿态画布并错开刻度带更新预算|PAT-0020 · 直接刷姿态画布并错开刻度带更新预算]]

## 参考实现（7）

- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0013-LVGL-9-3-MicroPython-绑定-API-差异清单|REC-0013 · LVGL 9.3 MicroPython 绑定 API 差异清单（写应用前先看）]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0014-ESP32-S3-LVGL-屏幕截图回读-snapshot-take-离屏截取与主机转-PNG|REC-0014 · ESP32-S3 LVGL 屏幕截图回读：snapshot_take 离屏截取与主机转 PNG]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0015-LVGL-高频自绘仪表-canvas-micropython-viper-整幅填充-直推-SPI|REC-0015 · LVGL 高频自绘仪表：canvas + micropython.viper 整幅填充 + 直推 SPI]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0017-BNO085-SHTP-over-I2C-数据解析-Q14-四元数|REC-0017 · BNO085 SHTP over I2C 数据解析：分包、通道、Q14 四元数与欧拉角]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0019-LVGL-滚轮校时时按年月限制日期|REC-0019 · LVGL 滚轮校时时按年月限制日期]]
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0020-BNO085-HDC1080-DS3231-共享-SoftI2C-与故障恢复|REC-0020 · BNO085 HDC1080 DS3231 共享 SoftI2C 与故障恢复]] 〔仅代码推断〕
- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0021-MicroPython-串口解析-NMEA-地速和海拔|REC-0021 · MicroPython 串口解析 NMEA 地速和海拔]]

## 踩坑与修复（6）

- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0041-mpremote-raw-REPL-执行会污染-LVGL-堆-LVGL-应用必须冷启动-main-py-验证|PIT-0041 · mpremote raw-REPL 执行会污染 LVGL 堆，LVGL 应用必须冷启动 main.py 验证]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0042-LVGL-软件渲染避免整树-transform-rotation-与大面积渐变-罗盘刻度用位置法|PIT-0042 · LVGL 软件渲染避免整树 transform_rotation 与大面积渐变，罗盘刻度用位置法]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0043-BNO085-时钟拉伸使硬件-I2C-扫不到-高频-SHTP-轮询会拖死整机|PIT-0043 · BNO085 时钟拉伸使硬件 I2C 扫不到，高频 SHTP 轮询会拖死整机]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0044-I2C-触摸驱动一次读失败即永久禁用-自愈函数定义了却从未调用|PIT-0044 · I2C 触摸驱动一次读失败即永久禁用，自愈函数定义了却从未调用]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0045-地平线填充只实现单侧天空-滚转变号后天地颜色来回互换|PIT-0045 · 地平线填充只实现单侧天空，滚转变号后天地颜色来回互换]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0046-LVGL-截图与-ST7796-实机黑白互换时检查显示反相|PIT-0046 · LVGL 截图与 ST7796 实机黑白互换时检查显示反相]]

## 工具与设备（1）

- [[03 资源/ESP32-MicroPython/entries/tooling/TOOL-0004-ESP32-S3-串口调试工具链-DTR-RTS-硬复位-冷启动串口捕获-mpremote-首连重试|TOOL-0004 · ESP32-S3 串口调试工具链：DTR/RTS 硬复位、冷启动串口捕获、mpremote 首连重试]]
