---
id: CON-0010
type: constraint
title: PMS5003I 需 SET 引脚接地切 I2C 并预热 10 秒
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-13
projects: [ReadingLampController4ESP32S3]
tags: [pms5003, i2c, sensor, hotplug]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:driver/pms5003.py
---

## 约束

PMS5003I 的 SET 引脚必须接地才是 I2C 模式（悬空为 UART）；上电预热约 10 秒，启动时需多次重试；该型号只输出 PM 数据，无温湿度。

## 原因

模式由 SET 电平决定；激光散射传感器需要风扇稳定与腔体自清洁。

## 违反后果

I2C 扫描不到设备；开机首读全部失败被误判为故障。

## 适用范围

PMS5003I / PMS5003 系列。

## 来源

ReadingLampController4ESP32S3 项目记忆（已硬件验证）。
