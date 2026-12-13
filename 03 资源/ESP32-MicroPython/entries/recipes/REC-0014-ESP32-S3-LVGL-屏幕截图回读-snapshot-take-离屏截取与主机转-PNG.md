---
id: REC-0014
type: recipe
title: ESP32-S3 LVGL 屏幕截图回读：snapshot_take 离屏截取与主机转 PNG
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-26
projects: [Cockpit]
reused_by: 
tags: [lvgl, debug, deploy, mpremote]
updated: 2026-12-03
source: Cockpit:_shot.py
similar: REC-0013, TOOL-0004, PIT-0041
---

## 用途

把开发板上 LVGL 应用**实际渲染的画面**截取并传回电脑存为 PNG，用于远程 UI 调试（布局/重叠/配色/美感验证），无需拍照。`lv.snapshot_take()` 是离屏重绘对象树（非读显存），保真度 = 应用渲染结果；`LV_USE_SNAPSHOT=1` 本固件已开启。

## 来源

Cockpit 项目 2026-11-26；设备侧 `core/app.py::_maybe_shot`，主机侧 `_shot.py`。

## 依赖

- 固件：`LV_USE_SNAPSHOT=1`；绑定签名与返回类型见 REC-0013（**2 参 `snapshot_take(obj, cf)`，返回 `lv_draw_buf_t`**）。
- 主机：pyserial + mpremote；PNG 转换为纯 Python（zlib），无 Pillow 依赖。

## API 契约

- `dsc = lv.snapshot_take(screen, lv.COLOR_FORMAT.RGB565)` → 读 `dsc.header.w/h/cf`、`dsc.data_size`、`dsc.data`（ptr 时 `__dereference__(size)`）。
- 释放：`lv.draw_buf_destroy(dsc)`（**不是** `snapshot_free`）。
- 保存原始像素 `/shot.rgb565`，串口打印 `#SHOT saved ... WxH cf=.. sw=..` 供主机解析。
- 触发用 `_shot` 标记文件（内容 `0/1/2` 可指定页），主循环每 400ms `os.stat` 检查（PIT-0036：stat 便宜、listdir 昂贵），截图后删除标记。

## 移植步骤

1. 设备：主循环挂 `_maybe_shot`（节流 stat），检测到标记后 `set_page` → `update` + 两次 `task_handler` → snapshot → 写盘 → 打印元信息。建议启动后延迟约 4s 再截，避开启动期 FPS 统计伪影。
2. 主机 `python _shot.py [页号] [out.png]`：上传标记 → 硬复位 → 串口等 `#SHOT saved` → `fs cp :/shot.rgb565 shot.rgb565` 拉回 → RGB565 转 PNG。
3. **为什么必须冷启动触发**：任何 mpremote 操作都会 Ctrl-C 打断 app 主循环；且 raw-REPL 下执行 LVGL 会污染堆（PIT-0041）。预置标记 + 硬复位 + app 冷启动自动截图是唯一干净路径。
4. **本机 mpremote 无 `fs get`**（静默忽略 exit=0），下载必须 `fs cp :remote local`（TOOL-0004）。

## 适配点

- 截图瞬间的 FPS 显示值偏低是正常现象（离屏重绘 + 写 307KB 阻塞统计窗口），判读稳态帧率要看启动后数秒的常规显示。
- 480×320 RGB565 = 307200 字节，snapshot 分配在 PSRAM；一次性调试用途，释放失败可容忍（硬复位即清理）。
- 需要抓 SPI 传输层花屏时本方法不够（那是显存内容，不是渲染结果），需硬件 RAMRD 读屏（未实现）。

## 验证状态

hardware：PFD / ND / SYS 三页各截出 480×320 PNG，颜色无偏差、布局与重叠修复可直接在图上确认。


## COM35 后续实测

RTS 未接 EN 时，旧版主机脚本的 RTS 脉冲不能作为重启手段。打开串口前将 DTR、RTS 置低，进入 raw REPL 写入标记，再调用 `machine.reset()`。收到 `#SHOT` 后可经 raw REPL 按块读取文件，以 Base64 传回。下载后核对 `宽 × 高 × 2` 及字节序，再转换 PNG，并重启确认 `#STAT` 恢复。

已用 BNO 和 SIM 两种数据源验证。此链路取的是 LVGL 软件渲染像素，面板显示反相还需实机对照，见 PIT-0046。截屏和下载会暂停应用，正常帧率应另行采样，见 PAT-0020。后续实现见 `Cockpit@d570bce`。
