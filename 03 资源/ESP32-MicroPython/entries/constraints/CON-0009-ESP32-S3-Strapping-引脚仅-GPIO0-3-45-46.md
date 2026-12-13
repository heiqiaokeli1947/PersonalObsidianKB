---
id: CON-0009
type: constraint
title: ESP32-S3 Strapping 引脚仅 GPIO0/3/45/46
platform: ESP32-S3
firmware: 不限
verified: hardware
verified_at: 
projects: [ESP32-S3]
tags: [esp32s3, pin, strapping]
updated: 2026-11-15
source: ESP32-S3 数据手册
---

## 约束

Strapping 引脚仅 GPIO0/3/45/46；GPIO39/40/41/42 是 JTAG 引脚，可作普通 IO，但会失去 JTAG 调试能力，不影响启动。

## 原因

误把 JTAG 引脚当 Strapping 会做出错误的启动风险判断。

## 违反后果

不必要的引脚避让，或误判启动失败原因。

## 适用范围

ESP32-S3 引脚分配。

## 来源

Aotomizer4ESP32S3 项目记忆。
