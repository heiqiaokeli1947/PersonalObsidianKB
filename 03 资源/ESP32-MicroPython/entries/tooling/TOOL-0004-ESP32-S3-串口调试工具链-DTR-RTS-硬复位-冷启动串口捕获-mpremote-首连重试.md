---
id: TOOL-0004
type: tool
title: ESP32-S3 串口调试工具链：DTR/RTS 硬复位、冷启动串口捕获、mpremote 首连重试
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-26
projects: [Cockpit]
reused_by: 
tags: [mpremote, reset, deploy, recovery, lvgl]
updated: 2026-11-26
source: Cockpit:_bootcap.py
similar: PIT-0040, PIT-0008, PIT-0025, PIT-0041
---

## 用途

在 LVGL 固件上可重复地完成：硬复位 → 冷启动输出捕获 → 文件上传。LVGL 启动问题**只能**用冷启动 + 串口捕获验证（raw-REPL 会污染 lv，见 PIT-0041），本工具链是该验证闭环的标准件。

## 连接与前置条件

- 串口（本例 COM35，115200），pyserial + mpremote。
- 开发板自动复位电路：EN=RTS、BOOT=DTR。

## 使用方法

1. **硬复位**：`dtr=False`（BOOT 保持高，正常启动非下载模式），`rts=True` 保持 0.2s 再 `rts=False`（EN 拉低再放开）。
2. **冷启动捕获**：硬复位后不进入 REPL，直接 `read()` 串口约 12s 并原样打印，即可看到 boot.py / main.py 的全部启动输出与 traceback。
3. **mpremote 首连重试**：硬复位后第一次 `connect ... exec` 常报 `could not enter raw repl`，间隔约 1.1s 重试 2~5 次即可。
4. **上传带重试并检查 exit code**，全部成功后再复位测试。本轮教训：`fs cp` 静默失败（exit=1）未发现，冷启动测的是旧文件，报错指向已修复的代码，白排查一轮。
5. 应用自启用 `_autostart` 标记文件门控；失控时 RTS 复位 + 连发 Ctrl-C 抢回 REPL（PIT-0025）。

## 常用命令

```python
# _reset.py / _bootcap.py 核心（pyserial）
s = serial.Serial("COM35", 115200, dsrdtr=False)
s.dtr = False; s.rts = True; time.sleep(0.2); s.rts = False  # 硬复位
# _bootcap.py 随后：s.timeout=0.2，循环 s.read(4096) 约 12s 原样输出
```

```powershell
# 上传（远程路径一律正斜杠）；$LASTEXITCODE 必须检查，失败重试
mpremote connect COM35 fs cp local\file.py :ui/pages/file.py
```

## 已知陷阱

- **被动监听也会复位**：打开串口时的 DTR/RTS 电平跳变会触发自动复位电路，所谓"只读监听"实际让板子重新冷启动——可借此观察确定性启动，但不要误判为应用崩溃重启。
- mpremote 进入 raw-REPL 会 Ctrl-C 打断正在运行的主循环；上传/文件操作本身安全，但随后不要在同会话执行 LVGL 代码（PIT-0041）。
- **本机 mpremote 无 `fs get`/`put`**：该命令落入未匹配分支被静默忽略且 exit=0，本地不会生成文件。下载必须 `fs cp :/remote/file local`（`:` 前缀=设备，无冒号=本地）；调用后检查本地文件确实生成（大小/CRC 校验见 PIT-0040）。
- 远程路径用 `\` 会失败；文件大小/完整性校验见 PIT-0040、上传冲突见 PIT-0008。

## 来源

Cockpit 项目 2026-11-25~26 调试记录；`Cockpit:_reset.py`、`Cockpit:_bootcap.py`。
