---
id: REC-0003
type: recipe
title: WiFi 管理：STA 重连、AP 配网、NTP 同步
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-10-07
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [wifi, ap, ntp]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:domain/wifi.py
---

## 用途

统一管理 STA 连接、断线重连、AP 配网模式与 NTP 校时。

## API 契约

- `connect(ssid, pwd)`
- `getStationIP()`：失败返回 `None`（不是错误字符串）
- `startReconnect()`：非阻塞，主循环调用
- AP 模式 SSID = `{APIP}_{devicename}`

## 移植步骤

1. 复制 `domain/wifi.py` 与 `ntpSync.py`。
2. 主循环每 30 秒检查连接状态。
3. 启动 STA 约 36 秒失败后进 AP 模式，300 秒无操作重启。

## 适配点

设备名与密码字段来自配置；AP 密码长度需满足 WPA2 要求。

## 验证状态

Aotomizer 2026-10-07 硬件验证；ReadingLamp 已复用。
