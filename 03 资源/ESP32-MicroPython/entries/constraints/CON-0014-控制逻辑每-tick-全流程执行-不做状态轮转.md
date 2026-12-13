---
id: CON-0014
type: constraint
title: 控制逻辑每 tick 全流程执行，不做状态轮转
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-08
projects: [ReadingLampController4ESP32S3]
tags: [fsm, loop, ramp]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:project_memory.md
similar: 
---

## 约束

主循环每 tick 执行完整控制流程，不要把一个流程拆成 N 个状态轮流执行。

## 原因

轮转会把渐变/控制速率稀释到设计值的 1/N，表现为动作明显变慢且随 N 变化。

## 违反后果

调光、散热渐变速度与设计值不符，调整 N 后行为再次漂移。

## 适用范围

所有周期性控制逻辑。

## 来源

ReadingLampController4ESP32S3 项目记忆。
