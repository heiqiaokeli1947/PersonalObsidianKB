---
id: PIT-0046
type: pitfall
title: LVGL 截图与 ST7796 实机黑白互换时检查显示反相
platform: ESP32-S3 N16R8
firmware: 自编译 MicroPython + LVGL 9.3
verified: hardware
verified_at: 2026-12-03
projects: [Cockpit]
tags: [lvgl, st7796, rgb565, inversion]
updated: 2026-12-03
source: Cockpit@8ed7969,c3f654c
similar:
---

## 症状

LVGL 截图黑底白字，实机却白底黑字，绿色状态字变紫。关闭面板反相后，早期为补偿反相而交换过的姿态仪天地颜色又显示成棕天蓝地。

## 根因

`lv.snapshot_take()` 从 LVGL 对象离屏绘制，取不到 SPI 面板内部的显示反相。Cockpit 驱动初始化发送了 `0x21`，姿态仪代码另外交换了天空和地面的颜色。黑白互换可以优先用来区分反相与 RGB/BGR 通道互换。

## 解法

在本模组的 ST7796 初始化中发送 `0x20`。姿态仪按语义直接使用 `C_SKY` 和 `C_GROUND`，取消针对旧面板表现的补偿。换模组时以照片和实际屏幕为准，分别核对面板反相、通道顺序和像素字节序。

## 验证

ESP32-S3、480×320 ST7796 实机依次验证屏幕与 LVGL 截图配色一致、蓝天棕地恢复。代码见 Cockpit 的 `drivers/st7796.py` 和 `ui/widgets/adi.py`。
