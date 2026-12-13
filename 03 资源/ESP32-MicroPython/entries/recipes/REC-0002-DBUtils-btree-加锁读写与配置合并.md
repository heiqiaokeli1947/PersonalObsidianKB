---
id: REC-0002
type: recipe
title: DBUtils：btree 加锁读写与配置合并
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-08
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3]
tags: [btree, db, config]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:domain/DBUtils.py
---

## 用途

封装 btree 数据库的打开、读写、删除与配置默认值合并。

## 依赖

`btree`、`dbLock`（线程锁，由调用方注入或模块级创建）。

## API 契约

- `get(key)` / `set(key, value)` / `delete(key)`
- 值统一字符串化；读取方负责类型转换
- try/finally 保证解锁与关闭

## 移植步骤

1. 复制 `domain/DBUtils.py`。
2. 在 `defaults.py` 或 bsp 中定义默认配置。
3. 启动时「存储值 + 默认值」合并，容忍缺失字段。

## 适配点

数据库文件名、字段集合；多线程访问必须走同一把锁。

## 验证状态

两个项目硬件运行；ReadingLamp 直接复用 Aotomizer 版本。
