---
id: PIT-0031
type: pitfall
title: LVGL 同时挂载两个 display，Ctrl-C 后旧 display 回调悬空触发 IllegalInstruction
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-18
projects: [CustomMicropython]
tags: [lvgl, display, crash]
updated: 2026-11-19
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar: PIT-0024, PIT-0025
---

## 症状

OLED 与 ST7796 两个 LVGL display 同时挂载时，用 Ctrl-C 打断主应用后再次渲染，触发 `IllegalInstruction` / `LoadProhibited` 崩溃。

## 根因

Ctrl-C 打断后，旧 display 的回调指针悬空；再次渲染时调用了已失效的回调地址。

## 规避

- 不要在同一应用里同时挂载两个 LVGL display。
- 屏自检脚本必须在 `AUTO_START = False` 的干净环境下运行，避免与主应用已创建的 display 实例冲突。

## 验证

去掉 OLED display、仅保留 ST7796 后，自检与主应用运行均稳定。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 10.9.7 节。
