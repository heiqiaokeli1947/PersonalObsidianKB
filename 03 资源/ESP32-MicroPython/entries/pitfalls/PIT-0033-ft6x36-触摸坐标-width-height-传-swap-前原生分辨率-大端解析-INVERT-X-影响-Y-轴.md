---
id: PIT-0033
type: pitfall
title: ft6x36 触摸坐标：width/height 传 swap 前原生分辨率、大端解析、INVERT_X 影响 Y 轴
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-18
projects: [CustomMicropython]
tags: [touch, ft6x36, coordinate, i2c]
updated: 2026-11-19
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar: REC-0010, REC-0012
---

## 症状

触摸坐标整体偏移 / 错乱；或上下颠倒时改 `TOUCH_INVERT_Y` 没反应；自写采集脚本读到数据但解析出来的坐标全错。

## 根因与修复

1. **`width/height` 必须传 swap 之前的原生分辨率**（竖屏 320×480），不是显示方向（横屏 480×320）。传错会让 `inv_y = height-1-raw_y` 算出负数，坐标整体错乱。

2. **坐标用大端解析**：`ft6x36` 读坐标是 `XH<<8 | XL`（大端）。自写采集脚本若按小端解析，即使读到数据也会解析错误。

3. **`INVERT_X` 最终影响屏幕 Y 轴**：`ft6x36` 的处理顺序是「先 inv 再 swap」，所以 `TOUCH_INVERT_X` 在 swap 后影响的是屏幕 **Y 轴**（命名容易误导）。上下颠倒时改 `TOUCH_INVERT_X`，而不是 `TOUCH_INVERT_Y`。

4. **构造失败只打印、不抛异常**：`ft6x36` 构造失败时只打印日志，返回值上没有 `indev_drv` 属性，不会抛异常。接入时需重试（如 4 次循环）后再判断是否成功。

## 校准映射（横屏 480×320，实测四角标记）

映射：`X = raw_y`，`Y = 319 - raw_x`，对应配置 `TOUCH_SWAP_XY = True`、`TOUCH_INVERT_X = True`、`TOUCH_INVERT_Y = False`。

## 验证

ST7796 + FT6336U 实机四角标记 + 串口打印原始坐标，映射后触摸位置正确。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 10.9.5、10.9.9 节。
