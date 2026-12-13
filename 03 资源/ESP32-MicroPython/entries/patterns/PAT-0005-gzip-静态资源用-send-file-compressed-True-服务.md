---
id: PAT-0005
type: pattern
title: gzip 静态资源用 send_file(compressed=True) 服务
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-08
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [web, static, gzip]
updated: 2026-11-15
source: Aotomizer4ESP32S3:main.py
---

## 问题

ESP32 存储和带宽有限，前端资源需预压缩；手工拼 `.gz` 路径会 404。

## 方案

请求头 `Accept-Encoding` 含 gzip 且同名 `.gz` 存在时，调用 `send_file(path, compressed=True, file_extension='.gz')`，不要自己改路径。

## 适配点

上传新版本时要同时更新 `.js/.css` 与 `.gz`；服务器优先返回 `.gz`。

## 来源

Aotomizer4ESP32S3、ReadingLampController4ESP32S3。
