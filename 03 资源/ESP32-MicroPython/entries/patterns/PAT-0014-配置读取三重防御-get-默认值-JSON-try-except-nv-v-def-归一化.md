---
id: PAT-0014
type: pattern
title: 配置读取三重防御：.get 默认值 + JSON try/except + nv(v,def) 归一化
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at: 2026-09-22
projects: [Aotomizer4ESP32S3]
tags: [config, json, defensive, btree]
updated: 2026-11-16
source: project_memory.md @Aotomizer4ESP32S3
---

## 做法

读取持久化配置时三层防护：

```python
def nv(v, default):
    try:
        return int(v)
    except (TypeError, ValueError):
        return default

raw = db.get("cfg") or "{}"
try:
    cfg = json.loads(raw)
except (ValueError, OSError):
    log("config corrupt, fallback to defaults")
    cfg = {}

delay = nv(cfg.get("delay"), 30)
```

1. `.get()` 带默认值，字段缺失不报错；
2. `json.loads` 包 try，配置文件损坏时回落默认；
3. `nv()` 统一类型归一化，字符串 `"30"`、`None`、`""` 都能落到默认值。

## 原因

btree 存的是字符串，升级后新增字段、旧固件写入的脏数据、断电截断都可能出现；直接 `int(cfg["x"])` 会在启动阶段抛异常，表现为反复重启。

## 适配点

- 默认值集中定义，校验与读取共用同一张表；
- 损坏配置要记日志，避免静默使用默认值。

## 来源

`project_memory.md @Aotomizer4ESP32S3`。
