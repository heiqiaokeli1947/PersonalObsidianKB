---
id: PIT-0034
type: pitfall
title: LVGL PARTIAL 缓冲高度须覆盖脏区域，无 TE 引脚撕裂不可消除；SD 卡会改写共享 SPI 波特率
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-18
projects: [CustomMicropython]
tags: [lvgl, display, tearing, buffer, spi]
updated: 2026-11-19
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar: REC-0010, REC-0012, CON-0023
---

## 症状

- 动画 / 移动方块时屏幕出现多条横向撕裂带；
- SD 卡读写后显示变慢、花屏或退回低速。

## 根因与修复

1. **撕裂的物理原理**：屏幕以 60 Hz（16.7 ms/帧）逐行扫描，SPI 写入与扫描并行。写入某段数据时，扫描器已把上面的行显示出来，于是上方新内容、下方旧内容，形成横向错位带。无 TE（Tearing Effect）信号时无法在消隐期对齐写入，**撕裂不可消除**。本模组 14 pin 排针未引出 TE。

2. **缓冲高度必须覆盖常见脏区域**：40 行缓冲会把 107 行的脏矩形切成 3 次 flush，块间屏幕扫描已推进，撕裂成 3 条横带；128 行缓冲可一次覆盖移动方块新旧位置并集，单次写入连续完成。缓冲从 307 KB 降到 122 KB，帧率同时从 13 fps 提升到 26–83 fps。

3. **靠限制单帧字节数压窄撕裂带**：撕裂带行数 ≈ 字节数 ÷ 250（由 40 MHz 实测吞吐 4.77 MB/s 与 320 行 / 16.7 ms 推导）。界面更新尽量只改变化的控件区域，避免大范围背景重绘。

4. **SD 卡会改写共享 SPI 波特率**：SD 卡与屏共用 SPI，SD 卡读写会改写共享 SPI 的波特率；读写结束后必须调用 `port.restore_spi()` 恢复屏的波特率（配置 60 MHz，实际 40 MHz，见 `CON-0023`），否则显示退回低速甚至异常。

## 验证

ST7796 实机：128 行 PARTIAL 缓冲 + 局部刷新，界面运行稳定；SD 卡读写后调用 `restore_spi()` 恢复正常。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 10.9.7、10.9.8 节。
