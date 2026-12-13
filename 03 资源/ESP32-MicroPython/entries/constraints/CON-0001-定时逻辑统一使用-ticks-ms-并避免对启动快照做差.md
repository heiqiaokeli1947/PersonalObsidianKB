---
id: CON-0001
type: constraint
title: 定时逻辑统一使用 ticks_ms 并避免对启动快照做差
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-09-22
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [ticks, time, ntp]
updated: 2026-11-15
source: Aotomizer4ESP32S3:project_memory.md
---

## 约束

所有超时、间隔、运行时长必须用 `time.ticks_ms()` + `ticks_diff`，禁止用 `time.time()` 做差值。长时间累计（开机至今）不得用 `ticks_diff(now, bootTick)`。

## 原因

NTP 校时会跳变墙钟；`ticks_ms` 30 位回绕，`ticks_diff` 仅在真实间隔 < 2^29ms（约 6.21 天）时正确。

## 违反后果

长时间运行后定时器全部错乱、运行时长少算 2~9%、自动关灯在错误时间触发。

## 适用范围

所有 MicroPython 项目。

## 来源

Aotomizer4ESP32S3 项目记忆；ReadingLamp 已沿用。
