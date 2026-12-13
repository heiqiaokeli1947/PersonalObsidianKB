---
id: CON-0020
type: constraint
title: 密码类参数写日志前必须脱敏（pwd / devicepwd / APPwd）
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at: 2026-09-22
projects: [Aotomizer4ESP32S3]
tags: [security, logging, wifi, config]
updated: 2026-11-16
source: project_memory.md @Aotomizer4ESP32S3
---

## 约束

任何日志、异常输出、调试接口都不得出现明文密码。统一在日志入口做脱敏，覆盖 `pwd`、`devicepwd`、`APPwd`。

```python
SECRET_KEYS = ("pwd", "devicepwd", "APPwd")
def mask(args):
    return {k: ("******" if k in SECRET_KEYS else v) for k, v in args.items()}
```

## 原因

- 串口日志常被截图或粘贴到工单，明文密码等同于泄漏；
- AP 密码与设备管理密码复用度高，泄漏影响面大。

## 适配点

- 新增参数时同步维护 `SECRET_KEYS`；
- 前端回显配置时同样返回掩码值，不返回明文。

## 来源

`project_memory.md @Aotomizer4ESP32S3`。
