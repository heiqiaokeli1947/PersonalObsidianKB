---
id: REC-0016
type: recipe
title: LVGL 文件系统应用开发迭代与调测流程（上传、冷启动、分阶段验证）
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-25
projects: [CustomMicropython]
reused_by: 
tags: [lvgl, development, debug, deploy, mpremote]
updated: 2026-12-03
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar: PAT-0012, TOOL-0004, PIT-0041, REC-0013
---

## 用途

在已烧录自编译 LVGL 固件的板卡上开发文件系统应用时，固定一条可重复的迭代路径，避免把应用问题误判成固件问题，也避免反复重编固件。

## 先判断改哪一层

| 层 | 典型位置 | 修改后的动作 |
|---|---|---|
| 固件层 | `micropython/`、LVGL 绑定、`lv_conf.h`、分区、板型 | 重新编译并烧录 |
| 冻结模块 | 板级 `modules/` 下的 `st77xx`、`lv_utils` 等 | 重新编译并烧录 |
| 文件系统应用 | `ui/`、`domain/`、`driver/`、`lib/`、`config.py`、`main.py` | 只上传 Python 文件 |

日常业务改动应落在第三层；只有字体、绑定、冻结驱动或分区变化才重编固件（架构原则见 PAT-0012）。

## 一次迭代的标准动作

1. 上传改动文件；多文件 `mpremote cp` 用 `+` 分隔，并检查命令退出码。
2. DTR/RTS 硬复位，等待板内 `boot.py` 输出结束（通常 8~12 秒）。
3. **用冷启动的 `main.py` 做最终验证**，不要在 raw REPL 里重新创建 LVGL 对象作为验收依据（会污染 LVGL 堆，见 PIT-0041）。
4. 需要连续观察画面时，不要再开 Thonny/串口助手；`mpremote connect` 会打断正在运行的应用。

调试期可保持 `AUTO_START=False` 便于抢回 REPL；功能稳定后再打开，并做一次上电自启动验收。串口 `could not enter raw repl` 时优先硬复位并等待启动输出结束，工具细节见 TOOL-0004。

## 调测方法

- 统一打印 `#DBG key=value`；心跳中携带调度计数 `cyc`。心跳仍在而 `cyc` 停止，说明渲染调度卡住，而不是整机死机。
- 按「单 display → 多 display → 完整应用」分阶段验证；每阶段先跑色块/文字，再接入真实页面和传感器。
- 屏幕问题按「几何 → 颜色 → 内容」定位：先 MADCTL/旋转，再 BGR/INVON/RGB565 字节序，最后查缓冲、SPI 和撕裂。
- 运行时状态尽量在同一个连接里读取，减少反复连接造成的复位。

## 对象与调度硬规则

1. display、screen、port、图片/canvas 描述符等长期对象必须由应用对象持续引用，不能只靠局部变量，否则 GC 后回调可能指向已释放内存。
2. 传感器、SD 卡等耗时 I/O 与界面刷新解耦，UI 只读缓存值。
3. 多 display 场景不要用默认 display 隐式创建对象；从捕获的 display 实例取 `get_screen_active()`，并显式指定 parent。
4. 每个 flush 路径都必须最终调用 `flush_ready()`，包括可恢复的 I2C/OSError 异常路径（见 PAT-0013）。

## 最小验收

- 目标屏幕组合连续运行 30 分钟，无 panic、无 `loop_stalled`。
- 断开任一可缺失 I2C 设备，应用明确降级而不是崩溃。
- `gc.mem_free()` 不持续下降；硬复位可复现正常启动。
- `AUTO_START=True` 后上电即进入界面；断电重启后文件系统正常。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 16 节（2026-11-25 提交 `ec5f63e`）。
