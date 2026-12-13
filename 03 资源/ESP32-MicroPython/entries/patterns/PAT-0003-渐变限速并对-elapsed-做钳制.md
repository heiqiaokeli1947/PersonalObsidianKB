---
id: PAT-0003
type: pattern
title: 渐变限速并对 elapsed 做钳制
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-08
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [pwm, ramp, smooth]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:domain/LightControllFSM.py
---

## 问题

亮度/色温/风速需要平滑变化，但主循环会被 GC、WiFi 重连阻塞，单 tick 累计时间过长导致突变。

## 方案

每 tick 按「最大变化速率 × elapsed」推进，`elapsed` 钳制上限（如 1500ms）；小步长调整时按比例限制单 tick 位移，保留过渡。

## 关键代码

```python
elapsed = min(time.ticks_diff(now, self._lastTick), 1500)
step = self.ramp_rate * elapsed / 1000
```

## 适配点

`ramp_rate` 按负载特性设定；关灯/急停场景可绕过渐变直接写占空比。

## 来源

ReadingLampController4ESP32S3、Aotomizer4ESP32S3。
