---
id: PIT-0029
type: pitfall
title: 死代码引用不存在的 STATUS 属性，运行到即 AttributeError
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at: 2026-09-22
projects: [Aotomizer4ESP32S3]
tags: [deadcode, refactor, attribute, runtime]
updated: 2026-11-16
source: project_memory.md @Aotomizer4ESP32S3
---

## 现象

重构删除或改名 STATUS 类属性后，看似“没人调用”的死代码路径在特定分支被触发，抛 `AttributeError`，通常发生在异常处理或低频分支里，难以在常规测试中暴露。

## 根因

死代码并未真正删除，仍引用已不存在的属性；静态检查在 MicroPython 项目里几乎不可用，问题只在运行期暴露。

## 处理

- 重构时对“保留的死代码”逐个确认其引用对象仍存在，或直接删除；
- 低频分支（告警、恢复、清理）要单独跑一遍；
- 属性改名时全局搜索旧名称，包括注释掉的代码块。

## 来源

`project_memory.md @Aotomizer4ESP32S3`。
