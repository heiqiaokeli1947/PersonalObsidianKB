---
id: PAT-0010
type: pattern
title: "静态响应加 Cache-Control: max-age=0"
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-11
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [web, cache, static]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:main.py
---

## 问题

设备升级后浏览器仍使用缓存的前端，界面与后端不匹配。

## 方案

静态资源响应统一附加 `Cache-Control: max-age=0`，强制每次校验。

## 适配点

与 gzip 预压缩配合；升级时同时替换 `.gz`。

## 来源

ReadingLampController4ESP32S3 项目记忆。
