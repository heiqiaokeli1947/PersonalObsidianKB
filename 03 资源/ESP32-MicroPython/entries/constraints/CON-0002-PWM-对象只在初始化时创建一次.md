---
id: CON-0002
type: constraint
title: PWM 对象只在初始化时创建一次
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-08
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [pwm, bsp]
updated: 2026-11-15
source: Aotomizer4ESP32S3:driver/bsp.py
---

## 约束

`PWM`/`LEDC` 实例必须只在 `bsp.initHW()` 中构造一次；后续参数变化只能调用 `freq()`/`duty()` 原地更新。

## 原因

重复构造会泄漏定时器/通道资源，并在重建瞬间产生输出毛刺。

## 违反后果

长时间运行后 PWM 通道耗尽、灯光闪烁、风扇/水泵瞬断。

## 适用范围

所有使用 PWM 的 ESP32 项目。

## 来源

Aotomizer4ESP32S3 项目记忆（P0 级约束）。
