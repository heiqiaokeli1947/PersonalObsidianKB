---
id: PIT-0036
type: pitfall
title: 主循环禁止每轮 os.listdir，littlefs 遍历根目录约 110ms 会把主循环压到 5Hz
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-21
projects: [SmartAquariumController]
tags: [littlefs, filesystem, main-loop, performance, watchdog]
updated: 2026-11-25
source: SmartAquariumController:Doc/DESIGN.md
similar: PIT-0018
---

## 症状

主循环频率从约 50 Hz 掉到约 5 Hz，页面滑动卡顿、触摸迟滞，看起来像渲染问题。

## 根因

本板 littlefs 上 `os.listdir("/")` 遍历一次约耗时 **110 ms**。放进每轮主循环后，单轮耗时被拉长 10 倍以上，主循环被锁死在约 5 Hz，所有周期任务一起被拖慢。

## 解法

- 绝不在主循环每轮调用 `os.listdir`。
- 需要探测某个文件是否存在时，改用 `os.stat(path)`（单文件元数据查询，不遍历目录），并做时间节流，例如每 500 ms 查一次：

```python
if time.ticks_diff(now, _shot_check) >= 500:
    _shot_check = now
    try:
        os.stat("/screenshot_request")
    except OSError:
        pass
    else:
        ...
```

文件存在性判断本身也应优先 `os.stat` 而非 `open`/异常或 `os.listdir`（见 `PIT-0018`）。

## 验证

改为 500 ms 节流的 `os.stat` 探测后，主循环恢复到约 50 Hz，滑动流畅。

## 来源

`SmartAquariumController:Doc/DESIGN.md` 第 10.5、15.3 节；`main.py` L76-L85。
