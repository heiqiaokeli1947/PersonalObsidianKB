---
id: PIT-0042
type: pitfall
title: LVGL 软件渲染避免整树 transform_rotation 与大面积渐变，罗盘刻度用位置法
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-26
projects: [Cockpit]
reused_by: 
tags: [lvgl, performance, ui, animation]
updated: 2026-11-26
source: Cockpit:ui/widgets/adi.py
similar: PAT-0018, REC-0013, REC-0015, CON-0023
---

## 症状

Cockpit PFD 初版整屏仅 **4fps**：地平线一帧一顿、滚转呈 5px 阶梯。改为「40 条横条拼地平线」后升到 12~17 次/秒，但 flush 次数高达 115~145 次/秒，滚动带数字明显卡。最终形态（单 canvas 自绘）稳定 **16~17fps**。

## 根因（全部为 COM35 实机测量）

1. **SPI 是硬天花板**：40MHz 实际 4.7MB/s（CON-0023）。全屏 480×320×2 = 307200B → 64ms → **15fps 理论上限**；仅 ADI 区域 236×200 = 94400B 也要 **20ms**。
2. **transform_rotation ≈ 80~106ms/帧**（同区域纯平移 26ms）→ 任何旋转姿态球/罗盘方案都不可用。
3. **圆形/圆角裁剪**逐像素遮罩 68ms/帧（236² 窗口）→ clip_corner + radius 必须去掉。
4. **小对象 + 小 flush 的固定开销主导**：40 条横条每帧改宽度产生十几次小 flush，传输字节不多但时间被固定开销吃光（fl 115~145/s）；344 大于父 236 的嵌套还会触发图层合成。
5. **Python 直写 canvas 不可行**：`bytearray` 切片赋值在本固件 PSRAM 大堆下 **3.4ms/次且与长度无关** → 逐行绘制 1609ms/帧。
6. **主循环空转**：每 10ms 调一次 `lv.task_handler()` 会吃掉近一半周期；`time.sleep_ms` 在本固件按 FreeRTOS 10ms 粒度取整，50ms 周期会被拖成 ~57ms。

## 解法

1. **大面积高频图形用一个 canvas 整幅自绘**：`@micropython.viper` + `ptr16` 填充（47200px ≈ 7ms），再 `blit()` 直推 SPI，绕过 LVGL 逐像素拷贝（省 ≈15ms/帧）。完整契约见 REC-0015。
2. 静止装饰（滚转刻度、飞机符号、边框）画进同一 canvas，不再建子对象 → 每帧只有 1 次 flush。
3. 滚动带/读数 5Hz 节流，姿态跟 UI tick（20Hz）；`set_text`/`set_style` 全部带值缓存，只刷可见页（PAT-0018）。
4. 罗盘玫瑰用**位置法**：刻度文本始终正立，每帧只按 `(基准角-航向)` 重算 `set_pos`，标签密度降到 30°（对象数 48→24），航向不变时整环跳过。
5. `lv.task_handler()` 只在 UI tick 内调用一次；等待余量用 `time.sleep_us(1000)` 而不是 `sleep_ms`。
6. 天空/地面用平色（经典 PFD 本就平色），不用 bg_grad 渐变。

## 验证

- hardware（COM35，2026-11-26，截图 + `#STAT` 探针）：4fps → **16~17 次/秒**，地平线平滑无阶梯；flush 从 115~145/s 降到 ~13/s，SPI 占用约 1.7MB/s。
- 单帧预算实测：viper 绘制 ≈13ms + 直推 94400B ≈20ms + LVGL 其余 ≈10ms + 周期量化 ≈10ms ≈ 58~62ms。
- 直推前（canvas 交给 LVGL 渲染）同区域多花 ≈15ms/帧，帧率仅 13~16，证实拷贝路径是瓶颈之一。
- 截图能力（REC-0014）是本轮定位视觉/几何错误的关键工具：地平线符号错误、带数字方向、航向标签缺失都是截图发现的。

## 来源

`Cockpit:ui/widgets/adi.py`（viper 自绘姿态球）、`Cockpit:drivers/st7796.py`（blit 直推）、`Cockpit:ui/pages/nd.py`（罗盘位置法）、`Cockpit:core/app.py`（tick 调度与 #STAT 探针）。
