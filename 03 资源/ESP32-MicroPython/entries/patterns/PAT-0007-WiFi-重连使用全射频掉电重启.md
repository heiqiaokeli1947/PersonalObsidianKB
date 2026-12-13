---
id: PAT-0007
type: pattern
title: WiFi 重连使用全射频掉电重启
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at: 2026-10-07
projects: [Aotomizer4ESP32S3]
tags: [wifi, reconnect, stability]
updated: 2026-11-15
source: Aotomizer4ESP32S3:domain/wifi.py
---

## 问题

设备运行数十小时后进入「已连接但无流量」状态，直接 `wlan.connect()` 无法恢复。

## 方案

每次重连执行：`active(False)` → `sleep(1)` → `active(True)` → `connect(ssid, pwd)`；主循环每 30 秒检查一次，不再引入额外状态机。

## 关键代码

```python
wlan.active(False); time.sleep(1); wlan.active(True); wlan.connect(ssid, pwd)
```

## 适配点

1 秒复位等待远小于 30 秒看门狗窗口；重连线程创建失败要捕获并复位标志。

## 来源

Aotomizer4ESP32S3（2026-10-07 硬件验证）。
