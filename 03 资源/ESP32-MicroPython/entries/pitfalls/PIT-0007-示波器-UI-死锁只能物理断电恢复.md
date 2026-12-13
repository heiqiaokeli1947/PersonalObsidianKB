---
id: PIT-0007
type: pitfall
title: 示波器 UI 死锁只能物理断电恢复
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-10
projects: [ReadingLampController4ESP32S3]
tags: [oscilloscope, siglent, recovery]
updated: 2026-11-15
source: d:\develop\ESP32\ReadingLampController4ESP32S3\Doc\示波器操作指南.md
---

## 症状

SCPI、VNC、Web 代理全部无响应，远程命令均超时。

## 根因

示波器 UI 进程死锁，命令无法送达。

## 解法

物理断电重启。预防：截图属于高危操作，仅在有人在场时执行，默认禁用自动截图。

## 验证

断电重启后各通道恢复。

## 来源

ReadingLampController4ESP32S3 示波器操作指南。
