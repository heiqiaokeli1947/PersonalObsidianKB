---
id: PIT-0043
type: pitfall
title: BNO085 时钟拉伸使硬件 I2C 扫不到，高频 SHTP 轮询会拖死整机
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-12-02
projects: [Cockpit]
reused_by: 
tags: [bno085, shtp, i2c, softi2c, clock-stretching, recovery]
updated: 2026-12-03
source: Cockpit:drivers/bno_i2c.py
similar: PAT-0008, PAT-0013, REC-0017
---

## 症状

GY-BNO08x（BNO085）接入 ESP32-S3 后：

- 上拉电平正常，但硬件 `I2C.scan()` 返回空，SoftI2C 能扫到 `0x4B`。
- `readfrom_mem()` 持续 `ENODEV`。
- 早期每帧高频读包时，整机卡死、串口无输出，Ctrl-C 也无法进入。

## 根因

1. BNO085 应答后会拉低 SCL 等待主机取数据（时钟拉伸）；本项目的 ESP32 硬件 I2C 路径将其判为 NACK。
2. 模块不支持本驱动所需的 repeated START 读法。
3. 每秒上百次 I2C 事务会把模块和总线压垮，UI 主循环也被阻塞。

## 解法

- 使用 `SoftI2C`，实测 100kHz 稳定；跑通后再评估 400kHz，不要先追求速度。地址可能为 `0x4A` 或 `0x4B`。
- 读操作拆成独立事务：`writeto(addr, b"\x00")` 并以 STOP 结束，再 `readfrom()`；不要用 `readfrom_mem()`。
- 只开启需要的旋转矢量报告 `0x05`，报告周期 20Hz（`interval_us=50000`）。
- UI 侧 `poll()` 限流：最小间隔 25ms、每次最多 3 包、总耗时上限 10ms；连续失败 10 次置 `dead=True`，停止访问，避免拖死 UI。
- 初始化失败按周期重试；重新 `start()` 前先 `deinit()` 旧总线，避免 `already in use`。

## 验证

COM35 实机（2026-12-02）：纯驱动连续运行 3 分钟、7197 帧、0 错误；接入 LVGL UI 后 17~20fps。

## 注意

I2C 总线扫描本身也应谨慎：项目自检脚本注明不要在 BNO 初始化前做裸地址扫描，以免干扰 SHTP 状态。协议解析见 REC-0017。

## 来源

`Cockpit:drivers/bno_i2c.py`、`Cockpit:飞机仪表盘项目方案 .md` 第 5.3.1 节。
