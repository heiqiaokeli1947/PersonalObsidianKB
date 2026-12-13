---
id: PIT-0004
type: pitfall
title: 扫描 AP 用 SSID 作唯一键导致条目被覆盖
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-09
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [wifi, scan, ap]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:domain/wifi.py
---

## 症状

同名设备只显示一个，扫描结果数量少于实际。

## 根因

以 SSID 为字典 key 存扫描结果，同名 AP 互相覆盖。

## 解法

扫描结果返回列表而非字典；需要去重时用 SSID + BSSID 组合键。未关联网络时默认只返回缓存，必须强制全量扫描。

## 验证

硬件验证：两台同名设备同时广播，均可见并可区分。

## 来源

Aotomizer4ESP32S3 / ReadingLampController4ESP32S3 项目记忆。
