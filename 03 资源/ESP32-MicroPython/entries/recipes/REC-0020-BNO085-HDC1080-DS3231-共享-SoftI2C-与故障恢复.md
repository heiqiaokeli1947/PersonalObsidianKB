---
id: REC-0020
type: recipe
title: BNO085 HDC1080 DS3231 共享 SoftI2C 与故障恢复
platform: ESP32-S3 N16R8
firmware: 自编译 MicroPython + LVGL 9.3
verified: code-only
verified_at:
projects: [Cockpit]
tags: [i2c, bno085, hdc1080, ds3231, hotplug]
updated: 2026-12-03
source: Cockpit@d570bce
similar:
---

## 用途

在 ESP32-S3 上让 BNO085、HDC1080、DS3231 共用 GPIO13（SDA）和 GPIO14（SCL），连接 3.3 V I²C 总线。Cockpit 的地址分别为 0x4B、0x40、0x68；触摸使用独立总线。

## API 与恢复

- `drivers/sensor_bus.py::SensorBus` 持有唯一总线，客户端通过 `generation` 知道何时重新绑定。单设备缺席时按地址探测和重试；低电平持续时由总线所有者限速尝试释放、发送 STOP 并重建。
- `sources/bno_i2c_source.py` 与 `drivers/bno_i2c.py` 将广告、复位和使能报告拆成主循环中的步骤。切换到 SIM 不释放传感器总线。
- `drivers/hdc1080.py` 复用 REC-0005 指向的驱动换算，合并采集温度和湿度。触发与读取之间由应用调度等待，失联 10 秒后清空旧值。
- `drivers/ds3231.py` 用 UTC 存储，读到 OSF 时不把芯片时间当作有效时间。校时服务支持北京时间显示、写入后清 OSF，以及外置时钟不在线时使用 ESP32 RTC。

## 验证范围

BNO085 在新总线所有者及分步初始化下已实机启动。模拟总线验证了传感器数据过期、重连、DS3231 写入、UTC 换算和板载时钟回退。三器件实际共存、HDC1080 与 DS3231 物理热插拔、低电平故障注入及 DS3231 断电保时仍待接板，整体条目标记为 code-only。恢复思路参见 PAT-0008。
