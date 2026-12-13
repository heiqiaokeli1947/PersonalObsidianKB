---
id: REC-0004
type: recipe
title: 双色温 PWM 调光与功率校准曲线
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-09
projects: [ReadingLampController4ESP32S3]
tags: [pwm, led, color-temp, calibration]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:domain/LightControllFSM.py
---

## 用途

冷暖双通道混光 + 亮度调节，含 PWM-亮度非线性功率校准。

## 方案要点

- 色温按线性插值分配冷暖通道占空比。
- 用校准表修正 PWM 到实际亮度的非线性。
- `setBrightness(0)` 复用完整关灯流程，不直接写 0。
- 视疲劳提醒脉冲直接写占空比，绕过渐变。

## 移植步骤

1. 复制 `LightControllFSM.py`。
2. 按实际灯珠重新测校准表。
3. 关灯流程补齐计时落盘与状态重置。

## 适配点

PWM 通道号、频率（25kHz）、亮度范围 0~100。

## 验证状态

硬件运行中。
