---
id: REC-0001
type: recipe
title: microdot Web 框架与压缩静态资源服务
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-08
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3, PM5350PMonitor4ESP32S3]
tags: [web, microdot, static]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:lib/microdot.py
---

## 用途

在 MicroPython 上提供 HTTP 路由、JSON 接口与静态文件服务，是三个项目共用的 Web 底座。

## 依赖

`lib/microdot.py`（各项目有 46~47KB 副本，存在轻微版本差异）。

## API 契约

- `app = Microdot()`
- `@app.route('/path', methods=['GET'])`
- `request.args` / `request.headers` / `request.body`
- `send_file(path, compressed=True, file_extension='.gz')`

## 移植步骤

1. 从源项目复制 `lib/microdot.py`。
2. 路由层只做参数解析与校验，业务调用交给 domain。
3. 配置写入走 pending flag，不在 Web 线程改状态。

## 适配点

同一项目内只保留一份 microdot；升级时以最新副本为准并回归所有路由。

## 验证状态

三个项目均在硬件运行。
