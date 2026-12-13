---
id: PAT-0018
type: pattern
title: LVGL 多页界面刷新三原则：只刷可见页、值未变跳过、触摸期间暂停
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-21
projects: [SmartAquariumController]
tags: [lvgl, ui, performance, mult-page, refresh]
updated: 2026-11-25
source: SmartAquariumController:Doc/DESIGN.md
similar: PAT-0009
---

## 适用场景

LVGL 多页（TileView / 多屏切换）+ 约 50 Hz 主循环的界面，需要同时保证数据刷新和滑动跟手。

## 三条不可回退的约束

1. **只刷新可见页**：`_refresh` 按 `current_page` 分发到单个 `_refresh_*`，隐藏页不重建、不重绘。否则每轮刷新所有页面，渲染量随页数线性增长。
2. **值未变不重设**：`_set_metric` / `_set_chip` / `_set_slider` / `_set_label_color` 等 setter 缓存上次值，相同则跳过 `set_text` / `set_style`。LVGL 每次 set 都会触发失效与重绘，即使值没变。
3. **触摸/滑动期间暂停数据刷新**：触摸按下（`_touch_down`）期间暂停刷新，松手恢复，避免刷新与滚动动画争抢 CPU 造成卡顿尖峰。与 Web 端“编辑期间暂停自动刷新”是同一思路（见 `PAT-0009`）。

## 配套

- 闪烁类动画降低切换频率（如喂食提示每 500 ms 切一次 `bg_opa`），不要每轮改样式。
- 频繁变化的数值刷新带缓存，颜色/文字同理。

## 验证

SmartAquariumController 六页界面在 `TICK_MS=20` 下上板通过性能回归，滑动跟手。

## 来源

`SmartAquariumController:Doc/DESIGN.md` 第 10.5 节。
