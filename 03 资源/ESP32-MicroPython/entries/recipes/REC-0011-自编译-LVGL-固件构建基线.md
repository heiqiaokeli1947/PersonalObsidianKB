---
id: REC-0011
type: recipe
title: 自编译 LVGL 固件构建基线
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0 / ESP-IDF 5.5.6
verified: hardware
verified_at: 2026-11-15
projects: [CustomMicropython]
tags: [lvgl, build, idf, firmware, ota, manifest]
updated: 2026-11-15
source: CustomMicropython:DEVELOPMENT_GUIDE.md
similar:
---

## 用途

复现「MicroPython v1.29.0 + LVGL 9.3.0 + 冻结驱动 + 16 MiB 双槽 OTA」的完整固件。

## 来源

`CustomMicropython:DEVELOPMENT_GUIDE.md` 第 4–9 节。

## 依赖

- ESP-IDF 5.5.6 + 其自带 Python 3.11 环境；
- Git（需其 Unix 工具目录在 PATH 中，供 awk/sed 使用）；
- LVGL 绑定固定提交 `032dda4`，LVGL `c033a98`；
- 主机 Python 3.14 只能跑 `mpremote`，不能用于构建。

## API 契约 / 关键文件

| 文件 | 作用 |
|---|---|
| `boards/ESP32_GENERIC_S3/mpconfigvariant_SPIRAM_OCT_LVGL.cmake` | 独立 LVGL 变体，不覆盖 `SPIRAM_OCT` 基线 |
| `sdkconfig.lvgl` | 16 MB Flash + 自定义分区表 |
| `boards/ESP32_GENERIC_S3/partitions-16MiB.csv` | 双 5 MiB OTA 槽 + VFS |
| `modules/lvgl_manifest.py` | 冻结 `st77xx.py`、`ft6x36.py`、`lvgl_demo.py` |
| `modules/lv_binding_micropython/lv_conf.h` | RGB565、16 位色、MicroPython 分配器 |

## 移植步骤

1. 按指南 4.5 设置 `IDF_PYTHON_ENV_PATH` 与 Python 3.11 PATH，再执行 `export.ps1`。
2. 显式设置目标 `esp32s3`，不要复用其他 target 的构建目录。
3. 构建时使用 `-DMICROPY_BOARD=ESP32_GENERIC_S3 -DMICROPY_BOARD_VARIANT=SPIRAM_OCT_LVGL`。
4. 校验日志三项：`BOARD_DIR`、variant 名、冻结清单与自定义分区表路径；构建目录名不算证据。
5. 改了 QSTR 规则或冻结清单后，删除旧的 `frozen_content.c` 等生成文件再重建。
6. 烧录时 `--flash_size 16MB`，首次从旧分区迁移先备份文件系统。

## 适配点

- 新增控件、字号、图标库才需要重编固件；页面与业务逻辑放文件系统，走应用级更新；
- `MICROPY_DIR` 必须是四级 `../../../..`，少一级会出现 `ports/ports/esp32/esp32_common.cmake` 不存在；
- 每次只升级一个维度（MicroPython 或 LVGL），避免同时漂移导致无法定位失败原因。

## 验证状态

hardware：固件约 3.59 MiB，`import lvgl as lv`、页面创建、双槽 OTA 切换均通过。
