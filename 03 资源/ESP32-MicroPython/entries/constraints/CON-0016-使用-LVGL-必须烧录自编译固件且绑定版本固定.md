---
id: CON-0016
type: constraint
title: 使用 LVGL 必须烧录自编译固件且绑定版本固定
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [lvgl, firmware, build, version]
updated: 2026-11-15
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar:
---

## 约束

ESP32-S3 上使用 LVGL，必须烧录集成了 `lv_binding_micropython` 的自编译固件；官方 stock 固件不含 `lvgl` 模块。已验证基线：MicroPython v1.29.0（`0fd6c57`）、LVGL 9.3.0（`c033a98`）、LVGL 绑定提交 `032dda4`、ESP-IDF 5.5.6（`880a203`）。

## 原因

官方固件未编译 LVGL 的 C 模块与绑定层。绑定代码与 MicroPython 整数 API 强耦合，版本漂移会直接编译失败（如 `mp_obj_int_to_bytes_impl` 未声明）。

## 违反后果

- `import lvgl` 报 ImportError，界面代码完全无法运行。
- 随意升级 MicroPython 或 LVGL 绑定，会在编译阶段出现生成模板与 API 不匹配的错误。
- 只改生成产物不重新生成，问题会在下次清理构建时复现。

## 适用范围

ESP32-S3 N16R8（16 MiB Flash / 8 MiB Octal PSRAM）。其他板型需重新确认 Flash 与 PSRAM 型号。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 1、2、8.1 节。
