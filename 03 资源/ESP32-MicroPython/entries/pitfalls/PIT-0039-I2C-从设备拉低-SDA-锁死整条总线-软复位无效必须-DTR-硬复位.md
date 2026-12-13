---
id: PIT-0039
type: pitfall
title: I2C 从设备拉低 SDA 会锁死整条总线，软复位无法解除，必须 DTR 硬复位
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-21
projects: [SmartAquariumController]
tags: [i2c, bus-lock, reset, dtr, touch, rtc]
updated: 2026-11-25
source: SmartAquariumController:Doc/DESIGN.md
similar: PAT-0008, CON-0005
---

## 症状

`i2c.scan()` 只能扫到一个设备（例如 HDC1080 `0x40`），而且对它读写也报 ENODEV；同总线上的其它设备（触摸 `0x38`、RTC `0x68`）完全无响应。看起来像“多个传感器同时坏了”。

## 根因

某个从设备（触摸或 RTC）进入**总线锁定态**，持续把 SDA 拉低。I2C 协议要求总线空闲时 SDA/SCL 均为高，一条线被钉死会导致主机无法产生起始条件，**整条总线瘫痪**，所有设备通信失败。

## 解法

- **软复位（soft reset）无效**：GPIO 可能被外设保持，SDA 仍被拉低。
- 必须做 **DTR 硬复位**（断电/硬复位），让 ESP32 GPIO 回到输入态，SDA/SCL 被外部上拉电阻拉回高电平，总线才重新空闲。
- 上电或初始化失败后，先查是不是单个设备把总线锁死，而不是逐个怀疑传感器损坏。

## 适配点

- 该故障与 `CON-0005` 的物理层要求相关：上拉、走线、共地不良会提高锁死概率。
- 可在初始化时先做总线恢复（发送 9 个 SCL 脉冲）作为软方案；但本项目实测无效时仍需硬复位。

## 验证

SmartAquariumController 上出现后，DTR 硬复位恢复，随后全部设备正常扫描与读写。

## 来源

`SmartAquariumController:Doc/DESIGN.md` 第 15.3 节。
