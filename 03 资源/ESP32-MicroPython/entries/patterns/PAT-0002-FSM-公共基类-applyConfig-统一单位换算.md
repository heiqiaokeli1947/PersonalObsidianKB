---
id: PAT-0002
type: pattern
title: FSM 公共基类 + _applyConfig 统一单位换算
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-09
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [fsm, config, refactor]
updated: 2026-11-15
source: Aotomizer4ESP32S3:domain/AotomizerFSM.py
---

## 问题

多个 FSM 重复实现状态机骨架；`__init__` 与 `reloadConfig` 各写一遍单位换算，容易漏改。

## 方案

- 抽取 FSM 基类，统一 tick、状态切换、日志节流。
- 配置解析收敛到唯一 `_applyConfig()`，`__init__` 与 `reloadConfig` 都调用它。
- 配置对外用秒，FSM 内部用毫秒，只在 `_applyConfig` 乘 1000。

## 关键代码

```python
def reloadConfig(self, cfg):
    self._applyConfig(cfg)
```

## 适配点

新增配置字段时只改 `_applyConfig` 与声明式字段表。

## 来源

Aotomizer4ESP32S3（RF-1/2/7/8 重构）。
