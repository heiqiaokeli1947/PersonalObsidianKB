---
id: PIT-0027
type: pitfall
title: 固件 OTA 未启用自动回滚，写入失败后需手动切槽或擦 otadata
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [ota, recovery, rollback, otadata]
updated: 2026-11-16
source: CustomMicropython:project_memory.md
similar: CON-0018
---

## 现象

OTA 写入中途失败或新固件无法启动时，设备停在不可用状态，没有自动回退。

## 原因

当前固件未启用「新固件启动后确认」的回滚机制，`set_boot()` 之后新槽即成为启动目标；若该槽内容损坏，启动失败也不会自动切回旧槽。

## 恢复步骤

1. 重新上电，观察是否仍能进入旧槽（部分情况 bootloader 会回退）。
2. 不能进入时，通过 USB 连接，擦除 `otadata` 分区强制回到默认槽：

```python
import esp32
esp32.Partition(esp32.Partition.ENTRY).erase()   # otadata
```

3. 仍不可用时，用 `esptool` 重新烧录 `micropython.bin` 与分区表。

## 预防

- OTA 前确认两个 OTA 槽都处于有效状态；
- 写入后先校验大小与哈希，再 `set_boot()`；
- 保留 USB 物理可达，不把设备封死在无法拆装的位置；
- 需要无人值守升级时，补上 `mark_app_valid_cancel_rollback()` 的回滚流程。

## 来源

`CustomMicropython:project_memory.md`（OTA 约束与当前未启用回滚的说明）。
