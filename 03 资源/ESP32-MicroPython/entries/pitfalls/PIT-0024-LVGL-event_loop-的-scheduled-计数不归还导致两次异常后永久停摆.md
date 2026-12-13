---
id: PIT-0024
type: pitfall
title: LVGL event_loop 的 scheduled 计数不归还，两次异常后 UI 永久停摆
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-16
projects: [CustomMicropython]
tags: [lvgl, scheduler, exception, freeze, i2c]
updated: 2026-11-16
source: CustomMicropython:debug-esp32-lvgl-freeze.md
similar: PAT-0013, PIT-0025
---

## 症状

设备运行数小时后屏幕与按键完全无响应，但串口仍在输出、`machine.Timer` 与用户线程仍在运行。复现实例：约 7.74 小时后冻结。

## 证据

```
#DBG t=27880549 ev=flush_exc e=OSError(19,)   ← I2C OLED ENODEV
Traceback ... File "lv_utils.py", line 148, in task_handler
#DBG t=27886686 ev=hb cyc=596813
#DBG t=27891717 ev=loop_stalled cyc=596813    ← 主循环仍在，但 tick 不再递增
```

## 根因

`lv_utils.event_loop.task_handler` 中 `self.scheduled -= 1` 位于 `try` 块内：

```python
def task_handler(self, _):
    try:
        if lv._nesting.value == 0:
            lv.task_handler()
        self.scheduled -= 1        # 异常时被跳过
    except Exception as e:
        if self.exception_sink:
            self.exception_sink(e)
```

回调抛一次异常，计数就不归还。累计达到 `max_scheduled`（本版本为 2）后，`timer_cb` 里的 `micropython.schedule` 永久不再调度，`lv.task_handler` 停止执行。

触发源是 SSD1306 在 I2C 1 MHz 下偶发 `OSError ENODEV`，异常从 `_flush` 穿透 C→Python 边界。

## 修复

1. 驱动层：`OSError` 记录日志 + `flush_ready()` + 不抛出（见 PAT-0013）。
2. 框架层：`lv_utils.py` 用 `finally` 保证递减，需重编固件生效。

## 排查提示

- 看到「屏幕冻结但串口仍在输出」优先查是否有 `flush_exc` / `tick_exc`。
- 心跳线程检测 `cyc` 连续两次不变即可确认停摆，比观察屏幕可靠。

## 来源

`CustomMicropython:debug-esp32-lvgl-freeze.md`（根因确认 2026-11-16，修复已部署、持续观察）。
