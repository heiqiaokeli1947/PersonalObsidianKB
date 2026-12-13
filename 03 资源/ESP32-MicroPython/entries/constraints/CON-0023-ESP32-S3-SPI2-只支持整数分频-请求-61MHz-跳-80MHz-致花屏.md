---
id: CON-0023
type: constraint
title: ESP32-S3 SPI2 只支持整数分频，请求 ≥61MHz 会跳到 80MHz 导致彩屏花屏
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-18
projects: [CustomMicropython]
tags: [spi, clock, display, st7796]
updated: 2026-11-19
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar:
---

## 约束

配置 SPI 波特率时，ESP32-S3 的 SPI2 主机只支持 80 MHz 的整数分频（80/N），没有中间档位：

| 请求波特率 | 实际时钟 | 结果 |
|---|---|---|
| 40 / 50 / 60 MHz | 80/2 = 40 MHz | 正常 |
| 61 ~ 80 MHz | 80/1 = 80 MHz | 花屏 |

60 与 61 之间不是“快 1 MHz”，而是从 40 MHz 直接跳到 80 MHz 超频。配置里写 60 MHz 只是让分频器落在 40 MHz 档，**不代表真实跑 60 MHz**。ST7796 模组在 80 MHz 下花屏，40 MHz 实际时钟是该模组的稳定上限。

## 原因

ESP32-S3 SPI2 时钟源为 80 MHz，仅支持整数分频，无法输出 50 / 60 MHz 等非整数分频值。

## 违反后果

屏幕花屏、显示不稳定，容易误判为驱动 bug 或接线问题；逐档测试时 60→61 MHz 的突变会让人误以为“只加了 1 MHz 就坏了”。

## 适用范围

ESP32-S3 SPI2 外设。不同屏模组/走线的上限不同，必须用 `spi.init(baudrate=...)` 逐档实测确认，不能套用其它模组的数值。

## 验证

ST7796U 480×320 实机逐档切换：40 / 50 / 60 MHz 正常，61 MHz 起花屏。全屏 307200 字节实测 64.3 ms、4.77 MB/s，约 40 MHz 时钟的 95% 效率，印证实际时钟为 40 MHz。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 10.9.6 节。
