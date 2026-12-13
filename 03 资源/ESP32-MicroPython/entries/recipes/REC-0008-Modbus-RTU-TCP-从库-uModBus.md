---
id: REC-0008
type: recipe
title: Modbus RTU/TCP 从库（uModBus）
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at: 
projects: [PM5350PMonitor4ESP32S3]
tags: [modbus, rs485, tcp]
updated: 2026-11-15
source: PM5350PMonitor4ESP32S3:lib/modbus/
---

## 用途

读取电表/仪表寄存器，支持 RTU（RS485）与 TCP。

## 依赖

`lib/modbus/uModBusSerial.py`、`uModBusTCP.py`、`uModBusFunctions.py`、`uModBusConst.py`。

## 移植步骤

1. 复制整个 `lib/modbus/`。
2. 在 `bsp.py` 中配置 UART（波特率、校验位）或 socket。
3. 按仪表手册封装寄存器读写。

## 适配点

从站地址、寄存器偏移、字节序；RS485 需方向控制引脚。

## 验证状态

PM5350PMonitor4ESP32S3 硬件验证。
