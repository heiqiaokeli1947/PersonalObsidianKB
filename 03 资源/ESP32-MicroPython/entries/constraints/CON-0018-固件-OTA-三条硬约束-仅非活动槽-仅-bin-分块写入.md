---
id: CON-0018
type: constraint
title: 固件 OTA 三条硬约束：仅非活动槽、仅写 micropython.bin、分块流式写入
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [ota, firmware, partition]
updated: 2026-11-16
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar: CON-0017
---

## 约束

固件级 OTA 必须同时满足：

1. 目标槽取 `esp32.Partition(esp32.Partition.RUNNING).get_next_update()`，**禁止写入当前运行槽**。
2. 只写 `micropython.bin`，**不得附带** `partition-table.bin`、`ota_data_initial.bin` 等。
3. 按 4 KiB block 分块流式写入，**不得整包读入内存**。

写入完成后调用 `set_boot()` 再硬复位；新固件首次启动成功后调用 `mark_app_valid_cancel_rollback()`。

## 原因

- 写运行中的槽会在写入过程中破坏正在执行的代码，必然失败或变砖。
- 附带分区表会改变 `ota_0/ota_1/vfs` 偏移，导致已存文件系统不可挂载。
- 固件约 3.59 MiB，整包加载在 MicroPython 堆上会直接 MemoryError。

## 违反后果

分区表被覆盖、文件系统丢失、设备只能 USB 重烧。

## 适用范围

ESP32-S3 N16R8，双 OTA 槽 + 共享 VFS 分区（见 CON-0017）。单槽 factory 分区不适用。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 9 节；`CustomMicropython:project_memory.md`。
