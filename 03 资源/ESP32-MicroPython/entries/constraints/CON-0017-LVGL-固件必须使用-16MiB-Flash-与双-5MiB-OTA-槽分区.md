---
id: CON-0017
type: constraint
title: LVGL 固件必须使用 16MiB Flash 与双 5MiB OTA 槽分区
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [lvgl, partition, ota, flash, font]
updated: 2026-11-15
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar:
---

## 约束

带 LVGL 与中文字体的固件必须用 16 MiB Flash 配置 + 自定义分区表：`ota_0` 5 MiB、`ota_1` 5 MiB、`vfs` 6016 KiB，结束地址 `0x1000000`。`sdkconfig.lvgl` 中必须同时设置 `CONFIG_ESPTOOLPY_FLASHSIZE_16MB=y` 与 `CONFIG_PARTITION_TABLE_CUSTOM_FILENAME="boards/ESP32_GENERIC_S3/partitions-16MiB.csv"`。

## 原因

- 加入 GB2312 全字符集中文字体后固件约 3.59 MiB，4 MiB 槽余量不足；
- 默认单 `factory` 应用分区约 2 MiB，放不下 LVGL 固件（链接期即溢出）。

## 违反后果

- 链接阶段报 `overflow`，固件无法产出。
- 分区表变更后 VFS 起始地址变化，旧文件系统不可挂载，表现为「文件消失」；升级前必须备份。

## 适用范围

ESP32-S3 N16R8。若换用 32 MiB Flash 板，需重新计算槽位与 VFS 偏移，不得直接套用。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 8.7、8.10、9.1、9.2 节。
