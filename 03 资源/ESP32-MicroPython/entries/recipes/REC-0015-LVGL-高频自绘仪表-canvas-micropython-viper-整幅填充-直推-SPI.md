---
id: REC-0015
type: recipe
title: LVGL 高频自绘仪表：canvas + micropython.viper 整幅填充 + 直推 SPI
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-26
projects: [Cockpit]
reused_by: 
tags: [lvgl, canvas, viper, spi, performance, bitmap-font, culling]
updated: 2026-12-03
source: Cockpit:ui/widgets/adi.py
similar: PIT-0042, REC-0013, CON-0023
---

## 用途

软件渲染 + 40MHz SPI 的 ESP32-S3 上，需要在 ≥20Hz 刷新一块大面积自绘图形（姿态球、雷达、波形）时，绕开「每帧几十个控件 → 几十次小 flush」和「整树 transform_rotation」两条慢路径：一块 canvas + 原生填充 + 一次直推。

## 来源

- `Cockpit:ui/widgets/adi.py`（ADI 姿态球：天空/地面/白地平线/俯仰梯/滚转刻度/飞机符号，单 canvas 整幅重绘）
- `Cockpit:drivers/st7796.py` 的 `blit(buf, w, h, x, y)`

## 依赖

- 固件编入 `lv.canvas`（LVGL 9.3 默认可用）与 `@micropython.viper`（`ptr16/ptr32`）。注意：`hasattr(micropython, "viper")` 返回 False 属正常——viper 是编译期识别的 qstr，能否用应以「定义并调用 ptr16 函数不报错」为准，不能靠 hasattr 判断。
- 显示 `color_format` = `RGB565_SWAPPED` 时，canvas 也用 `RGB565_SWAPPED`，像素值需自行字节交换。

## API 契约

```python
class Gauge:
    def __init__(self, parent, on_frame=None):  # on_frame(buf, w, h) 由宿主直推
        self.cbuf = bytearray(w * h * 2)
        self.cv = lv.canvas(parent)
        self.cv.set_buffer(self.cbuf, w, h, lv.COLOR_FORMAT.RGB565_SWAPPED)

    def update(self, *args):        # 每帧：viper 整幅重绘 → on_frame/或 invalidate
```

```python
def blit(self, buf, w, h, x, y):    # 驱动侧
    self._window(x, y, x + w - 1, y + h - 1)
    self.cs.value(0); self.dc.value(1)
    self.spi.write(buf); self.cs.value(1)
```

viper 函数全部入参为 int，颜色预先算成 16 位（可字节交换）；`ptr16(b)` 直写缓冲区。

## 移植步骤

1. 在页面里建 `bytearray(w*h*2)` 与 `lv.canvas`，格式用与 display 相同的 `RGB565_SWAPPED`。
2. 把绘制写成 `@micropython.viper def _render(buf, w:int, h:int, ...)`：按行求分界、`ptr16` 填色；线条用 Bresenham + 线宽方块；不调用 Python 对象、不分配。
3. `update()` 内先算几何再调 `_render`，最后 `on_frame(cbuf, w, h)`（有直推）或 `cv.invalidate()`（回退路径）。
4. 宿主提供 `blit`：只在目标页可见时调用，避免覆盖其它页。
5. canvas 对象仍保留：页切换、`lv.snapshot_take` 等 LVGL 完整重绘场景靠它出图。

## 适配点

- 直推区域必须是**完全自绘且不被其它控件覆盖**的矩形；读数框/带必须放在区域外。
- 缓冲区字节序必须与 `display.set_color_format()` 一致，否则整屏偏色（截图可立即发现）。
- 直推期间不要同时让 LVGL 重绘同一区域；页面隐藏/切页时停止直推即可，无需手动清理。
- viper 只吃整数：角度用 Q8/Q16 定点，`math.sin/tan` 在 Python 侧算一次再传 int。
- `blit` 的 SPI 传输是阻塞的，整幅 94KB ≈ 20ms，必须计入帧预算。

## 点阵文字（canvas 内画数字）

直推 canvas 会覆盖上层 LVGL 标签，所以**不能**在地仪里叠 label 显示读数，只能自己画字。

- 字模：3×5 点阵，每行 3 bit，5 行 ×1 字节；数字 0-9 加 `+ - . 空格` 共 14 个字符，整表 ~70 字节。
- 放大：`scale=2` → 6×10px、笔画 2px；字距 `4*scale`（=3 宽 + 1 间隔）。
- 绘制：viper `_text(buf,w,h,x,y,idx,n,fontb,scale,c)`，内部 `ptr8(fontb)` 取位、`ptr16(buf)` 写像素；逐位检查 `bits & (4>>col)`，只画置位点。
- 字符编码在主循环（Python 侧）完成：`bytearray` 存字模索引，viper 只做纯整数循环。
- 缓存键必须并入"显示用的整数值"（如 `int(pitch*10)`），否则 0.1° 变化时几何未变、读数不刷新。
- 成本：约 3000 次像素写 / 帧（14 个两位数标签 + 1 个读数），<0.5ms，不新增 flush。

排版约定（真机 PFD 同款）：刻度数字**竖直不旋转**，只贴在线段两端外侧；横线随滚转转，数字不转。

## 视口外图元跳过

俯仰梯拉到 ±75° 后，同一时刻绝大多数刻度在窗口外（±75° × 4px/° = ±300px，窗口仅 200px 高）。若逐条照画，会白跑 20 多条 Bresenham。

- 判据：线段两端点都在画布外且同侧（`(y0<-8 and y1<-8) or (y0>h+8 and y1>h+8)`）→ 整条跳过；直线段两端同侧即可保证整段不可见，判定是精确的。
- 数字标签随之跳过（与所在线段同条件），避免 `_text` 空跑。
- 效果：±75° 与 ±20° 的每帧耗时基本一致。

## 验证状态

COM35（ESP32-S3 N16R8 + ST7796，SPI 实测 4.7MB/s）236×200 姿态球，2026-11-26：

- viper `ptr16` 整幅填充 47200 px ≈ 6.6~7ms（对照：Python 逐行切片赋值 3.4ms/次 → 1609ms/帧，完全不可行）。
- 直推 94400B ≈ 20ms；单帧 58~62ms → **16~17fps**（改造前 4fps）。
- 与「canvas 交给 LVGL 渲染」相比省掉约 15ms/帧的逐像素拷贝。
