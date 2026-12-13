---
id: PIT-0026
type: pitfall
title: SSD1306 逐像素 Python 二值化使单帧 flush 达 117ms，滚动动画吃掉近半 CPU
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-16
projects: [CustomMicropython]
tags: [lvgl, ssd1306, performance, flush]
updated: 2026-11-16
source: CustomMicropython:debug-esp32-lvgl-freeze.md
similar: PIT-0024
---

## 现象

LVGL 单色 OLED 方案中，每次 `_flush` 固定耗时约 117 ms（最大 125 ms），瓶颈不在 I2C 带宽，而在 Python 逐像素把 RGB565 转成 1bpp。

## 数据（60 秒窗口）

| 场景 | flush 次数 | 单次最大 | CPU 占比 |
|---|---:|---:|---:|
| 无告警 | 73 | 125 ms | 约 14% |
| 双告警 + 滚动 + 闪烁 | 234 | 125 ms | 约 46% |

## 根因

8192 像素在 Python 层逐点判断 + 拼字节，单帧数十万次解释器操作。I2C 1 MHz 传输 1 KiB 仅约 10 ms。

## 缓解方向

- 用 `framebuf` 或查表法批量转换，减少逐点循环；
- 降低刷新频率（LVGL `refresh_period`），或只在内容变化时 flush；
- 滚动类动画避免长期常驻，告警结束后停止；
- 换 SPI 彩屏时改为 DMA/整块传输，不受此瓶颈约束。

## 判定方法

在 `_flush` 前后打点，若耗时与 I2C 理论传输时间相差一个数量级，即为转换开销。

## 来源

`CustomMicropython:debug-esp32-lvgl-freeze.md`（采集 2~4 的 A/B 对照）。
