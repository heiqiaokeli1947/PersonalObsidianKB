---
id: PIT-0025
type: pitfall
title: 后台线程栈 4KiB 导致栈溢出重启循环，需 16KiB 并用 RTS+Ctrl-C 抢回 REPL
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-16
projects: [CustomMicropython]
tags: [thread, stack, watchdog, repl, recovery]
updated: 2026-11-16
source: CustomMicropython:debug-esp32-lvgl-freeze.md
similar: PIT-0024
---

## 症状

启动后立即报 `***ERROR*** A stack overflow in task mp_thread has been detected.`，设备进入重启循环，`mpremote` 无法进入 raw REPL。

## 根因

插桩时用 `_thread.stack_size(4096)` 创建心跳线程，4 KiB 不足以承载 `print` + 格式化 + 函数调用链，线程启动即溢出并触发复位。

## 修复

- 后台/心跳线程栈至少 `16384`；涉及 LVGL 或复杂格式化的线程建议 32 KiB。
- `stack_size()` 是全局设置，创建线程前调用一次，不要在线程内反复设置。

## 故障恢复

重启循环中无法正常连接时，用 RTS 复位 + 连续 Ctrl-C 抢 REPL：

```python
# interrupt_repl.py：拉低 RTS 复位，随后密集发送 0x03
```

抢到 REPL 后先删除导致重启的故障文件（如 `ui/app.py`），再恢复上传。

## 适用范围

所有在 MicroPython 上创建 `_thread` 的项目；本项目 Web 线程已使用 32 KiB。

## 来源

`CustomMicropython:debug-esp32-lvgl-freeze.md`（采集 1）。
