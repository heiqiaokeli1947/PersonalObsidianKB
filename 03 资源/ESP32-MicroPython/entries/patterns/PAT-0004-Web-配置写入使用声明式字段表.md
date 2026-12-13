---
id: PAT-0004
type: pattern
title: Web 配置写入使用声明式字段表
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at: 2026-09-22
projects: [Aotomizer4ESP32S3]
tags: [web, validation, config]
updated: 2026-11-15
source: Aotomizer4ESP32S3:main.py
---

## 问题

`/status?mode=set` 手写逐字段校验与赋值，新增字段要改多处，易漏校验。

## 方案

模块级声明字段表：`NUMERIC_FIELDS`、`PWM_CHANNELS`、`PWM_ALIAS`、`STRING_FIELDS`、`PAIR_CHECKS`；校验与赋值共用同一份表，全量通过才应用（all-or-nothing）。

## 关键代码

```python
NUMERIC_FIELDS = {"pwm1freq": (100, 40000), ...}
PAIR_CHECKS = [("fineL", "fineH"), ("minSpary", "maxSpary")]
```

## 适配点

字段表随业务定义；别名表用于兼容旧前端参数名。

## 来源

Aotomizer4ESP32S3（RF 重构）。
