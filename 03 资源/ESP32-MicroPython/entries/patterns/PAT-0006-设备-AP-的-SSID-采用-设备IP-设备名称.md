---
id: PAT-0006
type: pattern
title: 设备 AP 的 SSID 采用「设备IP_设备名称」
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-09
projects: [ReadingLampController4ESP32S3]
tags: [wifi, ap, discovery]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:domain/wifi.py
---

## 问题

配置模式下设备没有固定地址，用户需要先知道 IP 才能访问配网页。

## 方案

AP SSID 固定拼接为 `{APIP}_{devicename}`，如 `192.168.4.1_Lamp`；扫描端按前缀即可解析设备 IP。

## 适配点

长度受 802.11 SSID 32 字节限制，设备名需截断。

## 来源

ReadingLampController4ESP32S3 项目记忆。
