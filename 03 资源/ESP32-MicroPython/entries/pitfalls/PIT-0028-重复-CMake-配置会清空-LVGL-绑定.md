---
id: PIT-0028
type: pitfall
title: 重复执行 CMake 配置会清空 LVGL 绑定，需补丁保证绑定目录不被重置
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [lvgl, build, cmake, firmware]
updated: 2026-11-16
source: CustomMicropython:project_memory.md
similar: PIT-0020
---

## 现象

首次构建通过，二次执行 `cmake` 配置后 `lvgl` 模块消失，或编译时报绑定源码缺失。

## 根因

重复配置阶段会重新生成用户 C 模块清单，把已加入的 LVGL 绑定目录覆盖掉。

## 修复

在 `micropython.cmake` 中加入幂等保护：追加绑定目录前先判断是否已存在，避免重复配置时被重置。

## 规避

- 改动构建参数后优先清理构建目录再重新配置，不要在原目录反复 `cmake`；
- 构建成功后的配置参数（`MICROPY_BOARD`、`MICROPY_BOARD_VARIANT`、LVGL 变量）固化到脚本，减少手工重配。

## 来源

`CustomMicropython:project_memory.md`。
