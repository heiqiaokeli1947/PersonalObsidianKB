---
id: PIT-0006
type: pitfall
title: 未启用 PWM 通道测量到非零占空比
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-09
projects: [ReadingLampController4ESP32S3]
tags: [pwm, oscilloscope, crosstalk]
updated: 2026-11-15
source: d:\develop\ESP32\ReadingLampController4ESP32S3\.trae\skills\siglent-scope-control\SKILL.md
---

## 症状

风扇/水泵 PWM 未启用，示波器却测到稳定占空比。

## 根因

相邻 LED PWM 走线电磁串扰，探头拾取到耦合信号，并非该通道真实输出。

## 解法

测量前确认通道已启用；对未启用通道测量结果只作参考，必要时断开负载或改测使能端。

## 验证

示波器对比启用/未启用两种状态确认。

## 来源

ReadingLampController4ESP32S3 项目记忆。
