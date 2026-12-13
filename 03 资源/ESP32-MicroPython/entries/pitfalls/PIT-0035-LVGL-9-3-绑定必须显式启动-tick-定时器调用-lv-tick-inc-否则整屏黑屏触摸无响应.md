---
id: PIT-0035
type: pitfall
title: LVGL 9.3 绑定必须显式启动 tick 定时器调用 lv.tick_inc，否则整屏黑屏、触摸无响应
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-21
projects: [SmartAquariumController]
tags: [lvgl, tick, timer, black-screen]
updated: 2026-11-25
source: SmartAquariumController:Doc/DESIGN.md
similar: PIT-0022
---

## 症状

LVGL 初始化完成、对象也创建了，但屏幕整屏黑、触摸无响应，看起来像“假死”；用 `lv.task_handler` 驱动渲染时尤其容易遇到。

## 根因

该固件的 LVGL 绑定靠 `lv.task_handler()` 驱动渲染，而 `task_handler` 只有在 LVGL 内部 tick 前进时才会触发 flush。绑定不会自动启动 tick 时钟，缺了它渲染永不发生。

## 解法

初始化时显式启动一个硬件周期定时器推进 tick：

```python
if not getattr(self, "_tick_timer", None):
    self._tick_timer = machine.Timer(-1)
    self._tick_timer.init(
        period=5, mode=machine.Timer.PERIODIC,
        callback=lambda t: lv.tick_inc(5))
```

`period` 与 `tick_inc` 的参数必须一致（此处均 5 ms）。定时器回调里只做 `tick_inc`，不要放渲染或阻塞操作（见 `CON-0019`）。

## 验证

SmartAquariumController 六页 LVGL 界面上板后渲染正常、触摸响应正常。

## 来源

`SmartAquariumController:Doc/DESIGN.md` 第 15.3 节；`ui/lvgl_app.py` L507-L515。
