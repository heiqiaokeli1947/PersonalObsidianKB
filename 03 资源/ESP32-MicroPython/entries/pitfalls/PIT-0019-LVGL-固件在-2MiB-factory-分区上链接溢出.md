---
id: PIT-0019
type: pitfall
title: LVGL 固件在 2MiB factory 分区上链接溢出
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [lvgl, partition, link, overflow]
updated: 2026-11-15
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar:
---

## 症状

链接阶段报 `micropython.bin size 0x26f5d0`、`factory size 0x1f0000`、`overflow 0x7f5d0`。

## 根因

默认分区表只有单 `factory` 应用分区，容量约 2 MiB；带 LVGL 的固件远超该容量。

## 解法

改用 16 MiB Flash 配置与双 5 MiB OTA 槽分区（见 `CON-0017`），不要试图裁剪 LVGL 或字体来挤进 2 MiB。迁移分区前先备份文件系统。

## 验证

`CustomMicropython` 按 `partitions-16MiB.csv` 构建成功，固件 3.59 MiB，并完成 `ota_0` → `ota_1` 实际切换。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 8.7、9.1、9.4 节。
