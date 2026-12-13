---
id: PAT-0012
type: pattern
title: 稳定固件 + 文件系统 Python 应用的架构，双 OTA 槽共享 VFS
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [architecture, ota, deployment, lvgl]
updated: 2026-11-16
source: CustomMicropython:project_memory.md
similar: PAT-0001
---

## 做法

把「固件」与「应用」分层：

- 固件只负责：解释器、LVGL 绑定、中文字体、驱动冻结、分区与 OTA 能力；
- 应用（`main.py`、`device/`、`ui/`、`static/`）全部放文件系统；
- 双 OTA 槽共享同一个 `vfs` 分区，切换固件不丢应用文件。

常规改动的更新路径是「上传 Python 文件 + 重启」，只有加字体、加控件、改 `lv_conf.h`、升级 LVGL 才重编固件。

## 原因

- 固件构建成本高（IDF 工具链、补丁、30 分钟以上），且每次重刷都伴随变砖风险；
- 业务迭代频率远高于底层能力变更；
- 共享 VFS 避免了「切槽即丢应用」的双份维护。

## 适配点

- 固件升级后必须验证文件系统仍可挂载（分区偏移是否变化）。
- 应用文件更新需要原子替换与失败回滚（下载到临时目录、校验后再 rename）。
- 固件与应用的版本契约要显式：应用可检测固件版本，不满足时降级运行或提示。

## 来源

`CustomMicropython:project_memory.md`；`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 9 节。
