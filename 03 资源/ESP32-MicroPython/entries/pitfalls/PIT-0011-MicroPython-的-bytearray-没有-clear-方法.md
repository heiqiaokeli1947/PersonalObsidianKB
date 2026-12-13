---
id: PIT-0011
type: pitfall
title: MicroPython 的 bytearray 没有 clear() 方法
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at:
projects: [Aotomizer4ESP32S3]
tags: [micropython, buffer]
updated: 2026-12-03
source: Aotomizer4ESP32S3:project_memory.md
---

## 症状

调用 `bytearray.clear()` 抛 `AttributeError`。

## 根因

MicroPython 未实现该方法（CPython 有）。

## 解法

需要替换缓冲区时，用 `buf = bytearray()` 重新赋值。串口热路径可预分配 `bytearray(capacity)` 并维护写入长度，清空时只重置长度。切片删除需要单独验证固件支持。

## 验证

硬件验证。

## 来源

Aotomizer4ESP32S3 项目记忆。

## Cockpit 实机补记

2026-12-03，在 ESP32-S3 的 Cockpit 自编译固件上，解析 NMEA 时执行 `del buf[:]` 抛出 `TypeError: 'bytearray' object doesn't support item deletion`。换成定长缓冲区和长度索引后，板端注入的 RMC/GGA 报文通过。此补记的来源为 `Cockpit@ec8aee7` 的 `drivers/nmea_gps.py`，应用方式见 REC-0021。
