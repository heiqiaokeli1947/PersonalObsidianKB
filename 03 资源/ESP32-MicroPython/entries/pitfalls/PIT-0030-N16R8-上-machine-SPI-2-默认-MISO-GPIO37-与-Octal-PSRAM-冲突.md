---
id: PIT-0030
type: pitfall
title: N16R8 上 machine.SPI(2) 默认 MISO=GPIO37 与 Octal PSRAM 冲突，必须显式指定空闲 miso
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-18
projects: [CustomMicropython]
tags: [spi, psram, miso, watchdog]
updated: 2026-11-19
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar: CON-0022
---

## 症状

初始化 `machine.SPI(2)` 后设备立即复位 / 看门狗重启；即使不接 SD 卡、不读 MISO 也复现。

## 根因

ESP32-S3 的 `machine.SPI(2)` 默认 MISO 是 GPIO37，而 N16R8 的 Octal PSRAM 占用 GPIO33–37。SPI 初始化时与 PSRAM 抢总线，触发看门狗复位。

## 修复

构造 SPI 时显式传入一个空闲的 `miso` 引脚，避开 GPIO33–37，即使不需要读 MISO（如只接屏不接 SD 卡）也必须传。

## 验证

ST7796 模组显式指定 `MISO=GPIO16` 后初始化正常，屏与 SD 卡共用 SPI 总线稳定运行。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 10.9.1、10.9.4(1) 节。
