---
id: TOOL-0002
type: tool
title: ESP32-S3 DevKitC-1 开发板硬件资料与引脚约束
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-15
projects: [ReadingLampController4ESP32S3, Aotomizer4ESP32S3, PM5350PMonitor4ESP32S3, CustomMicropython]
tags: [board, pinout, esp32-s3, devkitc, hardware]
updated: 2026-11-15
source: Aotomizer4ESP32S3:Doc/ESP32S3开发板引脚分布.jpg
similar:
---

## 用途

统一存放现有项目使用的开发板资料，供新项目选型、接线和引脚分配时直接查阅。

## 连接与前置条件

- 开发板：ESP32-S3-DevKitC-1，**N16R8**（16 MiB Flash / 8 MiB Octal PSRAM）。
- 4 个项目均使用该板型；固件分别为 MicroPython v1.28.0（Aotomizer、PM5350）与 v1.29.0（ReadingLamp、CustomMicropython）。

## 使用方法

1. 先看引脚分布图确认物理位置，再决定接线（符合「物理位置优先」原则）。
2. 用引脚分配表核对已占用引脚，避免与已有外设冲突。
3. 按下方避让清单排除不可用引脚。
4. 新项目确定引脚后，把最终分配写回项目 `Doc/`，并在此条目的 `projects` 中追加。

## 常用命令

```
assets/boards/ESP32S3开发板引脚分布.jpg     # 开发板引脚分布图
assets/boards/ESP32开发板引脚.webp          # 另一版本引脚图
assets/boards/ESP32-S3-DevKitC-1_引脚分配表.xlsx  # 各项目实际引脚分配
```

## 已知陷阱

- 避让 Strapping 引脚：GPIO0 / 3 / 45 / 46（见 `CON-0009`）。
- 避让 USB：GPIO19 / 20。
- Octal PSRAM 模组占用 GPIO26–37，不可外接。
- 避让 JTAG：GPIO39–42。
- LEDC 共 8 个 PWM 通道（见 `CON-0008`），多路调光与蜂鸣器要统一分配。
- 本库收录的是引脚分布图与引脚表，**没有开发板实物照片**；如需实物图需现场补拍后放入 `assets/boards/`。

## 来源

- 引脚分布图：`Aotomizer4ESP32S3:Doc/ESP32S3开发板引脚分布.jpg`
- 引脚图（webp）：`PM5350PMonitor4ESP32S3:Doc/ESP32开发板引脚.webp`
- 引脚分配表：`ReadingLampController4ESP32S3:Doc/ESP32-S3-DevKitC-1_引脚分配表.xlsx`（较新版本）
