---
id: PIT-0009
type: pitfall
title: UART.read() 可能返回 None 导致解析崩溃
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at: 
projects: [Aotomizer4ESP32S3]
tags: [uart, sensor, parsing]
updated: 2026-11-15
source: Aotomizer4ESP32S3:project_memory.md
---

## 症状

传感器偶发 `TypeError` 或数据错乱。

## 根因

MicroPython `UART.read()` 在无数据时返回 `None`，未判空直接索引。

## 解法

读取后先判空并检查长度，再做帧头/校验解析；解析失败返回 `None` 由上层置 `-9999`。

## 验证

硬件验证：拔插传感器无异常抛出。

## 来源

Aotomizer4ESP32S3 项目记忆。
