---
id: PIT-0003
type: pitfall
title: 单位换算只在 reloadConfig 遗漏
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at: 2026-09-22
projects: [Aotomizer4ESP32S3]
tags: [config, reload, unit]
updated: 2026-11-15
source: Aotomizer4ESP32S3:domain/AotomizerFSM.py
---

## 症状

每次 Web 保存参数后控制效果变差（例如喷雾时间变短），重启后又正常。

## 根因

`__init__` 里做了秒→毫秒换算，`reloadConfig` 里漏做。

## 解法

换算收敛到唯一 `_applyConfig()`，两处都调用它。

## 验证

硬件验证：修改参数并保存，行为与重启后一致。

## 来源

Aotomizer4ESP32S3（P0-1，202609220001）。
