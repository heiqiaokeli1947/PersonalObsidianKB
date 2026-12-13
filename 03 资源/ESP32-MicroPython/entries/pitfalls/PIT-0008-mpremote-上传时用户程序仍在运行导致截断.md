---
id: PIT-0008
type: pitfall
title: mpremote 上传时用户程序仍在运行导致截断
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-10-07
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [deploy, mpremote, repl]
updated: 2026-11-15
source: Aotomizer4ESP32S3:project_memory.md
---

## 症状

上传报 `could not enter raw repl`、`unexpected read during raw paste`，或文件变成 0 字节。

## 根因

用户程序在跑，日志输出与定时器中断打断 raw REPL；上传过程中还可能触发 WDT 复位。

## 解法

上传前复位并停在 REPL（boot.py/main.py 不运行）；校验每个文件大小；禁止并行 mpremote 会话，单 COM 口单进程，用 `+` 串联命令。

## 验证

硬件验证：同一批文件上传后可正常运行。

## 来源

Aotomizer4ESP32S3（2026-10-07 部署规程）。
