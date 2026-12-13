---
id: PIT-0021
type: pitfall
title: ESP-IDF 5.5.6 的 WiFi 认证枚举导致编译静态断言失败
platform: ESP32-S3
firmware: MicroPython v1.29.0 / ESP-IDF 5.5.6
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [idf, wifi, build, patch]
updated: 2026-11-15
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar:
---

## 症状

编译 `network_wlan.c` 时报 `WIFI_AUTH_MAX == 17` 相关静态断言失败。

## 根因

ESP-IDF 5.5.6 在 WiFi 认证枚举末尾追加了新成员，MicroPython 的断言仍按旧数量写死。

## 解法

把断言改为 `>= 17`，保留其余常量一致性检查，不要删除整段断言。

## 验证

应用补丁后 `SPIRAM_OCT` 基线与 `SPIRAM_OCT_LVGL` 变体均编译通过。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 6.2 节。
