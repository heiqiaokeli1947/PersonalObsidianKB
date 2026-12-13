---
id: PIT-0023
type: pitfall
title: LVGL 运行后软复位会出现巨额 MemoryError
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [lvgl, reset, memory]
updated: 2026-11-15
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar:
---

## 症状

LVGL 界面运行过一次后执行软复位（`soft-reset`），随后出现巨额 `MemoryError`，甚至 `InstrFetchProhibited`。

## 根因

软复位保留部分原生 LVGL 状态，重复创建显示对象不安全。

## 解法

使用硬复位（`machine.reset()` / `reset`）重新运行，不要连续软复位重建显示。硬复位不涉及重新烧录固件。

## 验证

改为硬复位后界面重复启动正常。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 10.5、12.1、12.2.4 节。
