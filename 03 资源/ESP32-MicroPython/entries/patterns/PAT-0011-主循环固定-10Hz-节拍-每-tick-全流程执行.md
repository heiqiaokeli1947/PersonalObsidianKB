---
id: PAT-0011
type: pattern
title: 主循环固定 10Hz 节拍，所有周期任务每 tick 全流程执行
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-09
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [architecture, scheduling, ramp, timing]
updated: 2026-11-16
source: project_memory.md @Aotomizer4ESP32S3 / ReadingLampController4ESP32S3
similar: PAT-0002, PAT-0003
---

## 做法

主循环 `utime.sleep_ms(100)` 固定 10Hz，每一轮都依次执行全部周期任务（渐变、采样、持久化、Web 标志检查），不做「状态轮转 / 轮流执行」。

```python
while True:
    now = ticks_ms()
    elapsed = ticks_diff(now, last)
    last = now
    elapsed = min(elapsed, 500)      # 阻塞后钳制
    fsm.tick(elapsed)
    sensors.poll()
    persist.maybeFlush()
    time.sleep_ms(100)
```

## 原因

- 若按状态轮流执行（本 tick 只跑其中一个模块），每个模块的实际执行频率变成设计值的 1/N，渐变速率、超时判定全部被稀释。
- 10Hz 对按键、门磁、渐变足够；更高频率收益低，且增加 Web 线程竞态窗口。
- `elapsed` 钳制防止 GC 或 WiFi 重连造成的长阻塞把渐变一次性拉满。

## 适配点

- 任何新增周期任务都必须能承受 100ms 粒度，或自行做分频计数。
- 阻塞操作（射频复位、大量文件写入）放独立线程，不放进主循环。

## 来源

`Aotomizer4ESP32S3:project_memory.md`（10Hz 主循环与 FSM 毫秒计时）；`ReadingLampController4ESP32S3:project_memory.md`（每 tick 全流程、elapsed 钳制）。
