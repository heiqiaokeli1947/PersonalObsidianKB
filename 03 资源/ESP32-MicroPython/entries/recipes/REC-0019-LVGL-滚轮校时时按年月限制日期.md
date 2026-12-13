---
id: REC-0019
type: recipe
title: LVGL 滚轮校时时按年月限制日期
platform: ESP32-S3 N16R8
firmware: 自编译 MicroPython + LVGL 9.3
verified: hardware
verified_at: 2026-12-03
projects: [Cockpit]
tags: [lvgl, roller, datetime, rtc]
updated: 2026-12-03
source: Cockpit@d570bce
similar:
---

## 用途

在 480×320 触摸屏上通过五列 LVGL 滚轮设置年、月、日、时、分。取消丢弃编辑值，保存交给时钟服务。

## 接口与适配

- 使用 `lv.roller`，年采用有限滚动，月、日、时、分可循环。打开时用本地时间设定初值。
- 年或月变化时，用 `days_in_month(year, month)` 计算日选项数。重建日选项后把原选中日夹在新月份内。保存前再校验一次。
- 本固件通过 `roller.set_selected(index, False)` 关闭程序设值的动画。它没有 `lv.ANIM`；误用该命名空间会让编辑器在打开时出错。
- 逻辑见 Cockpit 的 `ui/pages/sys.py` 与 `drivers/ds3231.py`。界面传本地时间，时区换算及持久化由 `core/environment.py` 完成。

## 验证

COM35 上验证滚轮渲染，程序设值检查了 2028 年二月选 29 日，以及切换至 2029 年同月自动收至 28 日。这里的硬件验证范围是编辑控件与日期逻辑。外置 RTC 写入及断电保时见共享总线参考条目的待验证说明。
