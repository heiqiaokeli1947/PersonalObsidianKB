---
id: REC-0009
type: recipe
title: 前端骨架：jQuery + Spectre + Chart.js + SweetAlert
platform: ESP32-S3
firmware: MicroPython v1.28.0 / v1.29.0
verified: hardware
verified_at: 2026-11-11
projects: [Aotomizer4ESP32S3, ReadingLampController4ESP32S3, PM5350PMonitor4ESP32S3]
tags: [frontend, static]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:static/
---

## 用途

单页控制台骨架，含参数设置、实时曲线、弹窗确认，静态资源预压缩。

## 组成

`index.html`、`jquery.min.js`、`spectre.min.css`、`chart.umd.js`、`sweetalert.min.js`，每个文件配套 `.gz`。

## 移植步骤

1. 复制 `static/`（含 `.gz`）。
2. 替换接口地址与字段名，保留 `handleResponse` 统一错误处理。
3. 参数保存用 `$.get(url, params)` 让 jQuery 自动编码。

## 适配点

移动端 ≤768px 用两列栅格；请求失败展示后端 `msg`。

## 验证状态

三个项目硬件运行。
