---
id: CON-0022
type: constraint
title: rotary_irq_esp.py 默认禁用引脚含 GPIO33~37，编码器接线前先查黑名单
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-09
projects: [ReadingLampController4ESP32S3]
tags: [encoder, gpio, psram, hardware]
updated: 2026-11-16
source: project_memory.md @ReadingLampController4ESP32S3
---

## 约束

MicroPython 的 `rotary_irq_esp` 模块内置 `_esp32_deny_pins` 黑名单，包含 GPIO33~37 等引脚。编码器使用前必须确认所选引脚不在黑名单内，否则构造不报错但中断不触发。

## 原因

GPIO33~37 在 Octal PSRAM 模组上被 Flash/PSRAM 占用，模块层直接禁用。

## 适配点

- 编码器 A/B 脚优先选 GPIO4~18 区间；
- 换板或换固件后重新确认黑名单内容，不同版本范围可能变化；
- 现象是“旋钮无反应但按键正常”，先查引脚是否被禁用。

## 来源

`project_memory.md @ReadingLampController4ESP32S3`。
