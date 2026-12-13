---
id: PIT-0041
type: pitfall
title: mpremote raw-REPL 执行会污染 LVGL 堆，LVGL 应用必须冷启动 main.py 验证
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-26
projects: [Cockpit]
reused_by: 
tags: [lvgl, mpremote, repl, reset, memory, startup]
updated: 2026-11-26
source: Cockpit:core/app.py
similar: PIT-0023, PIT-0031, PIT-0035, TOOL-0004
---

## 症状

同一份 LVGL 代码，经 `mpremote run` / `exec`（raw-REPL）执行时：

- `lv.display_create()` / `disp.set_buffers()` 报 `MemoryError: allocating 0xB4A2A2B6`（天文数字）或 Guru Meditation 硬崩；
- `lv.display_get_default()` 返回垃圾对象；调用 `lv.screen_active()` 崩溃；
- 与缓冲大小无关（960B / 19KB / 122KB 同样崩），`gc.disable()` 无效，`gc.mem_free()` 显示约 8MB 空闲（并非 OOM）；
- 已验证可用的参考项目自己的驱动在同一路径下也同样崩。

**同一代码放入 `main.py` 冷启动（硬复位后自动执行）则完全正常**，UI 构建、触摸、主循环全部稳定。

## 根因

`lv_conf.h` 中 `LV_USE_STDLIB_MALLOC = LV_STDLIB_MICROPYTHON`：LVGL 与 Python 共用 GC 堆。raw-REPL 的执行/导入堆分配顺序会使 lv 内部指针失效，后续 lv 调用读到垃圾。**不是固件坏、不是 PSRAM 坏、不是 CPU 频率问题**——均已逐项硬件排除（PSRAM 2MB+4MB 读写校验通过；默认即 240MHz；参考应用同固件冷启动曾连续运行 7.74 小时）。

排查教训：**先换执行上下文（冷启动 vs raw-REPL），再怀疑硬件/固件**；不要在 raw-REPL 里做 LVGL 有效性结论。

## 解法

1. LVGL 应用一律通过**冷启动 `main.py`** 运行验证，串口捕获启动输出（工具链见 TOOL-0004）；不要用 `mpremote run` 验证 LVGL。
2. 启动顺序硬约束：轻量导入（config / drivers / lvgl）→ `lv.display_create()` 并**捕获 display 实例** → 之后才导入重 UI 模块（页面/主题）构建控件。开机阶段的重导入会在 display 创建前污染 lv 全局。
3. display 创建后只用实例方法 `disp.get_screen_active()` 取屏；不再调用 `lv.screen_active()` / `lv.display_get_default()`。
4. lv 对象身份比较用 `==`，不要用 `is`（绑定每次调用返回新 wrapper）。
5. 重跑前一律硬复位；不要调 `lv.deinit()`（会破坏堆，见 PIT-0023 / PIT-0031）。

## 验证

Cockpit PFD：raw-REPL 下 100% 复现崩溃；改冷启动后 PFD/ND/SYS 三页构建成功、触摸在线、主循环稳定运行，多次硬复位均可确定性复现成功。

## 来源

Cockpit 项目 2026-11-25~26 调试记录；`Cockpit:core/app.py`（启动顺序与注释）、`Cockpit:_bootcap.py`。
