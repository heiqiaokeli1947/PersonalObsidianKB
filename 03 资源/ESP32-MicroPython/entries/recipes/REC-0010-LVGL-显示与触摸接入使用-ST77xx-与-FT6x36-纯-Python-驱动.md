---
id: REC-0010
type: recipe
title: LVGL 显示与触摸接入使用 ST77xx 与 FT6x36 纯 Python 驱动
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [lvgl, display, touch, st7789, ft6236, spi, i2c]
updated: 2026-11-15
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar:
---

## 用途

把 SPI 彩屏和 I2C 电容触摸接入 LVGL 9，全程 Python，不依赖 ESP-IDF 原生显示绑定。

## 来源

- 端口参考：`CustomMicropython:device/driver/st7789.py`、`device/driver/ssd1306.py`
- 驱动：`modules/lv_binding_micropython/driver/generic/st77xx.py`、`ft6x36.py`（已冻结进固件）

## 依赖

- 自编译 LVGL 固件（见 `CON-0016`），冻结 `st77xx.py` 与 `ft6x36.py`；
- 屏幕：ST7789（240×320）或 SSD1306（128×64）；
- 触摸：FT6236/FT6336，I2C 地址 `0x38`。

## API 契约

```python
lv.init()
disp = lv.display_create(width, height)
disp.set_color_format(lv.COLOR_FORMAT.RGB565)
disp.set_buffers(buf, None, len(buf), lv.DISPLAY_RENDER_MODE.PARTIAL)
disp.set_flush_cb(flush)          # flush 内把 RGB565 缓冲写到屏

indev = lv.indev_create()
indev.set_type(lv.INDEV_TYPE.POINTER)
indev.set_read_cb(read_touch)     # 返回 (PRESSED/RELEASED, x, y)
```

主循环调用 `lv.timer_handler()`；刷新用 `lv.timer_create(cb, period, None)`。

## 移植步骤

1. 在 `config.py` 填 `LCD_SCK/MOSI/CS/DC/RST/BACKLIGHT`、`LCD_WIDTH/HEIGHT`、`SPI_BAUDRATE`、`LCD_BUFFER_FACTOR`。
2. 填 `TOUCH_SDA/SCL`、`TOUCH_ADDR=0x38` 与方向参数。
3. 创建 display 与 indev，按屏幕方向设置缓冲区大小。
4. 上板确认图像方向、偏移、色彩顺序与触摸方向。
5. 单色屏必须用 RGB565 + flush 二值化，不要用 I1（见 `PIT-0022`）。

## 适配点

- `LCD_OFFSET_X/Y`：控制器显存偏移，不是触摸校准值；
- `LCD_BGR`：红蓝顺序；
- `TOUCH_INVERT_X/Y`、`TOUCH_SWAP_XY`：触摸坐标方向；
- 触摸 IC 实际地址可能是 `0x38` 之外的值，接线以模块原理图为准，不要照搬库默认 GPIO 21/22；
- 320×240 需求通常用 240×320 屏旋转实现，旋转后逻辑尺寸与触摸方向要同步调整。

## 验证状态

hardware：ST7789 256×192 + FT6x36 在 N16R8 上通过，页面、标签、按钮与事件回调正常。
