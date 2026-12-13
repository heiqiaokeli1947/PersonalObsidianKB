---
id: PAT-0001
type: pattern
title: 三层架构：driver 硬件抽象 / domain 业务 / main 调度
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-08
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3, PM5350PMonitor4ESP32S3]
tags: [architecture]
updated: 2026-11-15
source: Aotomizer4ESP32S3 项目结构
---

## 问题

业务逻辑与硬件寄存器操作混在一个文件，换板或换传感器时改动面失控。

## 方案

- `driver/`：芯片/传感器/板级 BSP，只做寄存器与协议。
- `domain/`：FSM、数据库、WiFi、日志等业务能力。
- `main.py`：主循环调度 + Web 路由 + 配置应用。
- `lib/`：第三方库（microdot、rotary、modbus），不改。

## 关键代码

无（结构性约定）。

## 适配点

新项目直接沿用目录结构；`bsp.py` 是唯一允许出现具体引脚号的地方。

## 来源

三个 ESP32 项目共用同一结构。
