---
id: PIT-0032
type: pitfall
title: ST77xx 彩屏颜色异常先在硬件层验证数据通路与字节序，再调镜像/旋转
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-18
projects: [CustomMicropython]
tags: [lvgl, display, color, byteorder, st77xx]
updated: 2026-11-19
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar: REC-0010, REC-0012
---

## 症状

颜色错位（红显示成蓝、绿显示成红、蓝显示成绿的循环错位），或文字左右镜像；同时改 MADCTL / BGR / 字节交换多个参数，越调越乱。

## 根因

LVGL 的 RGB565 是小端，而屏按大端解析；镜像/旋转（MADCTL）、BGR 位、字节交换多个变量混在一起，单次改动无法定位真正原因。

## 排查方法（按顺序，一次只动一个变量）

1. **先硬件层验证数据通路**：绕过 LVGL，硬件层直写 `0x07E0`（绿）和 `0x001F`（蓝）。
   - 硬件层正常而 LVGL 异常 → 字节序问题；
   - 两者都异常 → 寄存器配置问题。
2. **字节序**：在 `display.set_color_format()` 里用 `lv.COLOR_FORMAT.RGB565_SWAPPED`，让 LVGL 渲染阶段完成字节交换；**不要**在 `_flush` 里再手工交换一次，否则二次翻转。
3. **BGR 位与字节交换必须成对设置**：`ST7796_BGR = True` 单独用会红蓝互换，与 `RGB565_SWAPPED` 组合后才正确。改任一开关都要回归验证三原色。
4. **IPS 面板必须 `INVON`**：`st77xx` 默认发 `INVOFF`，IPS 模组表现为黑变白、红变黄；初始化序列末尾改为 `ST77XX_INVON`（`0x21`）后颜色恢复。
5. **方向**：ST7796 横屏用 MADCTL `0x20`（去掉 MX 位）。`st77xx` 旋转表的横屏值 `0x60`（MX|MV）在本模组上会左右镜像；MV 置位时 MX/MY 语义互换，这也是单改 MX 位看似“没反应”的原因。

## 验证

ST7796U 实机三原色、文字方向全部正确。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 10.9.4 节。
