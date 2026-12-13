---
id: PIT-0040
type: pitfall
title: 自写 raw 上传脚本会静默截断文件，部署后必须校验大小与 CRC，优先用 mpremote
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-11-21
projects: [SmartAquariumController]
tags: [deploy, upload, mpremote, crc, verification]
updated: 2026-11-25
source: SmartAquariumController:Doc/DESIGN.md
similar: PIT-0008, PIT-0005
---

## 症状

板上的 Python 文件被截断（例如 17355 字节只写入 11520 字节），导入时报语法错误；或上传脚本 chunk 重试三次仍失败，失败后板子停在 raw REPL 或残留脏代码，污染后续上传环境。最危险的是**不一定报错**。

## 根因

自写的 raw REPL 分块上传在大文件上会因串口丢字符、分块过大、CRC/重试不足而部分写入；失败路径不清场，留下半截文件或脏 REPL 状态。

## 解法

- 优先用 `mpremote`，自带稳定传输与校验：

```powershell
mpremote connect COM39 cp <local> :<remote>
mpremote connect COM39 soft-reset
```

- 若保留自写脚本：降低单块大小、加 CRC 校验与重试、失败时显式清场（回到干净 REPL）。
- **部署后必须校验**：逐个对比本地与板上的文件大小和 CRC，全部匹配才算成功。可用 `_board_backup/verify_deploy.py` 之类的脚本。
- 上传时确保用户程序未在运行（见 `PIT-0008`），且不要只看返回码判断成功（见 `PIT-0005`）。

## 验证

SmartAquariumController 部署脚本改为 `mpremote` + 大小/CRC 对比后，批量上传未再出现静默截断。

## 来源

`SmartAquariumController:Doc/DESIGN.md` 第 15.3 节。
