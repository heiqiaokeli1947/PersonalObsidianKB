---
id: CON-0008
type: constraint
title: ESP32-S3 的 LEDC 共 8 个 PWM 通道
platform: ESP32-S3
firmware: 不限
verified: hardware
verified_at: 
projects: [ESP32-S3]
tags: [esp32s3, pwm, ledc]
updated: 2026-11-15
source: ESP32-S3 技术参考手册
---

## 约束

ESP32-S3 LEDC 提供 8 个通道（高速 4 + 低速 4），本项目已用 4 个，扩展余量 4 个。

## 原因

通道数量决定可独立调光的负载上限。

## 违反后果

超出通道数会创建失败或复用通道导致联动。

## 适用范围

ESP32-S3 项目。

## 来源

Aotomizer4ESP32S3 项目记忆。
