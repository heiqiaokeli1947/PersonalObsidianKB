---
id: CON-0021
type: constraint
title: 错误响应必须携带可读 msg，errCode=-1 不能只有错误码
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at: 2026-09-22
projects: [Aotomizer4ESP32S3]
tags: [api, http, contract, frontend]
updated: 2026-11-16
source: project_memory.md @Aotomizer4ESP32S3
---

## 约束

所有 HTTP 接口返回统一结构：

```json
{"errCode": "0", "msg": "ok", "data": {...}}
{"errCode": "-1", "msg": "reminderDelaySec out of range"}
```

`errCode` 非 0 时，`msg` 必须说明具体原因（哪个参数、什么范围、缺什么字段），禁止只返回 "error"。

## 原因

- 前端只做统一展示，不针对每个接口写错误文案；
- 现场排障时，一行可读 msg 比翻代码快得多。

## 适配点

- 参数校验失败要带上字段名与合法范围；
- 内部异常返回通用文案，详细堆栈只进日志，不回传前端。

## 来源

`project_memory.md @Aotomizer4ESP32S3`。
