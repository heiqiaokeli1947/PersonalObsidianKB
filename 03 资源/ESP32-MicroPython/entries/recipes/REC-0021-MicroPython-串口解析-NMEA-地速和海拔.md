---
id: REC-0021
type: recipe
title: MicroPython 串口解析 NMEA 地速和海拔
platform: ESP32-S3 N16R8
firmware: Cockpit 自编译 MicroPython + LVGL 9.3
verified: hardware
verified_at: 2026-12-03
projects: [Cockpit]
tags: [gps, nmea, uart, micropython]
updated: 2026-12-03
source: Cockpit@ec8aee7
similar:
---

## 用途

从 GPS 的 NMEA 0183 串口输出读取地速与平均海平面海拔，用于 ESP32-S3 摩托车仪表。Cockpit 使用 UART2、9600 baud、8N1，模块 TX 接 GPIO1（RX），与 ESP32 共地。GPIO2 被配置为 TX，可悬空。接线前核对具体模块的波特率和信号电平。

## 数据契约

- `RMC`：状态为 `A` 时读取地速，节乘 `1.852` 转成 km/h。
- `GGA`：定位质量符合项目接收规则且高度单位为 `M` 时，直接使用海拔米数，支持负海拔。当前实现接收质量码 1–5。
- 按句型后缀识别 `GPRMC`、`GNRMC` 等 talker。解析前验证 `*` 后的两位 XOR 校验。速度和海拔分别过期，3 秒未更新则显示 `--`。有效的零速仍显示 `0`。
- 用定长接收缓冲区和长度索引拼行，支持 UART 分片、越界后的重新同步及坏校验丢弃。每个应用周期最多读取 192 字节，串口不等数据。这个固件的 `bytearray` 切片删除会失败，见 PIT-0011。

## 参考实现与适配

`drivers/nmea_gps.py::NmeaGps` 提供 `poll(now)`、`speed`、`altitude` 和 `status(now)`，从 `core/app.py` 接入。Cockpit 的 PFD 刻度为 0–240 km/h、−500–6500 m，量程外读数仍可显示，刻度停在边界。不同模块的波特率、句型启用和输出频率应单独核对。

## 验证范围

ESP32-S3 实机验证 UART2 能初始化，并在板端注入带校验的 RMC、GGA 报文，解得 100.008 km/h、−42.5 m 与 `GPS OK`。实机无模块时可显示 `GPS OFF` 和 `--`。主机测试覆盖分片、坏校验、无定位、负海拔和超时。GPS 模块的实际电气连接、定位与道路数据仍待验证。
