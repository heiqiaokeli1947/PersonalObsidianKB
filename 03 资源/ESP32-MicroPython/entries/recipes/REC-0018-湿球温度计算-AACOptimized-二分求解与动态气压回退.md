---
id: REC-0018
type: recipe
title: 湿球温度计算：AACOptimized 二分求解与 BMP280 动态气压回退
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: code-only
verified_at: 
projects: [ReadingLampController4ESP32S3]
reused_by: 
tags: [sensor, humidity, pressure, algorithm, hdc1080, bmp280]
updated: 2026-12-03
source: ReadingLampController4ESP32S3:domain/AACOps.py
similar: REC-0005, CON-0006
---

## 用途

由干球温度、相对湿度和大气压计算湿球温度，适用于 HDC1080/SHT20 等温湿度传感器与 BMP280 气压传感器组合的环境监测页面。

## API 契约

```python
aac = AACOptimized()          # 别名 AAC
tw = aac.ts(tg, rh)           # tg 单位 ℃；rh 为 0~1，不是 0~100
aac.set_pressure(p_pa)        # 接受 30000~110000 Pa，非法值忽略
aac.reset_pressure()          # 回退 101325 Pa
```

- `rh >= 1` 时湿球温度等于干球温度；无效输入返回 `-9999`。
- 有 BMP280 有效气压时动态调用 `set_pressure()`；气压数据老化或传感器失效时调用 `reset_pressure()`，不要沿用陈旧气压。
- 搜索区间为 `[tg-20, tg]`，最多 50 次二分迭代；实现已预计算干球侧常量并内联重复公式。

## 接入方式

1. 温湿度与气压先做统一无效值/老化处理，必要时做 EMA 滤波。
2. 湿度百分比除以 100 后传入 `ts()`。
3. 输出按需要保留 1 位小数；无效值继续按项目约定显示 `--`，不要伪造正常读数。

## 验证状态

code-only：已核对 `domain/AACOps.py` 的实现与 ReadingLamp 设计文档接入方式；知识库中尚无与标准湿球表或参考仪器的精度对照记录。

## 来源

`ReadingLampController4ESP32S3:domain/AACOps.py`、`Doc/DESIGN.md` v1.6。
