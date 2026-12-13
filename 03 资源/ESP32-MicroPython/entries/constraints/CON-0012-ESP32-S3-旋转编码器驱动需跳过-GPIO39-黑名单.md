---
id: CON-0012
type: constraint
title: ESP32-S3 旋转编码器驱动需跳过 GPIO39 黑名单
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-08
projects: [ReadingLampController4ESP32S3]
tags: [rotary, encoder, esp32s3]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:lib/rotary/rotary_irq_esp.py
---

## 约束

`rotary_irq_esp.py` 的 `_esp32_deny_pins` 含 GPIO39，这是 ESP32 的限制；S3 上必须检测平台并跳过该黑名单校验。

## 原因

黑名单是 ESP32 专有约束，S3 的 GPIO39 可正常中断。

## 违反后果

DT 引脚初始化直接抛异常，编码器不可用。

## 适用范围

ESP32-S3 + rotary 库。

## 来源

ReadingLampController4ESP32S3 项目记忆。
