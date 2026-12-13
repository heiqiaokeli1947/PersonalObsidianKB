---
id: PIT-0020
type: pitfall
title: Windows 构建 LVGL 固件时 QSTR 展开超过 32KiB 命令限制
platform: Windows 构建主机
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [qstr, windows, build, toolchain]
updated: 2026-11-15
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar:
---

## 症状

Windows 下构建报 `CreateProcess` 命令行过长；或规则执行时 `cat`、`sed`、`touch` 与重定向失败。

## 根因

QSTR 生成把全部源文件与预处理参数拼成一条命令，展开后超过 Windows 约 32 KiB 上限；原规则还依赖 Unix 命令与管道。

## 解法

配套应用 `mkrules.cmake` 与 `makeqstrdefs.py` 的响应文件补丁（指南附录 A），并改用 CMake `touch` 与 Python `preprocess` 子命令。只安装 awk 或只改构建目录中的生成文件无效，必须改源码规则。

## 验证

补丁应用后 QSTR 生成与整体构建通过，含 LVGL 变体。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 6.1 节、附录 A。
