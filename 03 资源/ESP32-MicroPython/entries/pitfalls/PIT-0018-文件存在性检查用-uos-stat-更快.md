---
id: PIT-0018
type: pitfall
title: 文件存在性检查用 uos.stat 更快
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-09
projects: [ReadingLampController4ESP32S3]
tags: [filesystem, performance]
updated: 2026-11-15
source: ReadingLampController4ESP32S3 项目记忆
similar: 
---

## 症状

频繁检查文件是否存在时，主循环耗时偏高。

## 根因

使用了较重的存在性判断方式（如 open/异常或 os.listdir）。

## 解法

优先用 `uos.stat(path)` 包裹 try/except 判断存在性。

## 验证

硬件验证：对比调用耗时。

## 来源

ReadingLampController4ESP32S3 项目记忆。
