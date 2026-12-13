---
id: TOOL-0001
type: tool
title: Siglent SDS2204X HD 示波器远程测量技能
platform: Siglent SDS2204X HD
firmware: 仪器固件以设备实际为准
verified: hardware
verified_at: 2026-11-15
projects: [ReadingLampController4ESP32S3]
tags: [scope, scpi, pwm, vnc, measurement]
updated: 2026-11-15
source: ReadingLampController4ESP32S3:.trae/skills/siglent-scope-control/SKILL.md
similar:
---

## 用途

通过 SCPI 远程控制示波器，测量并验证 PWM 频率、占空比、边沿与异常脉冲；支持自动发现设备、无人值守等待与截图。技能全文与脚本已收录在本库 `assets/skills/siglent-scope-control/`，可直接复制到新项目 `.trae/skills/` 使用。

## 连接与前置条件

- 设备 IP 示例 `192.168.30.105`，实际地址用 `scope_discover.py` 获取，不要写死。
- SCPI 用 **TCP 5024**（带 `>>` 提示符）；5025 可用但一次读超时后会挂死，必须关闭重连。
- 也支持 VXI-11：`TCPIP0::<ip>::inst0::INSTR`；HTTP 备用通道为 `POST http://<ip>/device_read_write.php`。
- 仪器需开机且未被截图弹窗阻塞。

## 使用方法

1. 发现设备：`python scripts\scope_discover.py`（mDNS/SSDP），或 `--subnet 192.168.30.0/24` 扫描 5024。
2. 基础连通性：`python scripts\scope_lab.py idn`（`*IDN?`、`TRIG:STAT?`、`ACQ:SRAT?`）。
3. 测 PWM：`python scripts\scope_lab.py pwm`，自动对比 DUT `/status` 与 C1–C4 实测 FREQ/DUTY。
4. 参数能力矩阵：`scope_lab.py params`；整套回归：`scope_lab.py runall`。
5. 等待恢复：`scope_wait.py` 每 10 秒探测 5024，恢复后自动跑 idn + pwm，可长期挂后台。
6. 截图：默认禁用，只有设置 `SCOPE_ALLOW_SCREENSHOT=1` 且 **有人在仪器旁** 时才允许 `scope_lab.py single`。

## 常用命令

```powershell
python scripts\scope_lab.py idn
python scripts\scope_lab.py pwm
python scripts\scope_lab.py params
python scripts\scope_lab.py runall
python scripts\scope_wait.py
```

常用 SCPI：`*IDN?`、`:CHAN1:SCAL 2`（3.3V 信号 2V/格）、`:CHAN1:PROB`、`:TRIG:STAT?`、`:MEAS:FREQ? C1`、`:MEAS:DUTY? C1`、`:MEAS:PKPK? C1`。

## 已知陷阱

- **截图会卡死仪器**：`PRIN?` 弹出保存对话框会阻塞仪器进程，5024/5025/5900 全部失效，无远程手段可恢复，只能到触摸屏按 Enter/Save 或断电重启。因此默认禁用截图。
- 查询响应前可能带 `0x00` 空字节，解析前要剥离。
- 触发上限约为 `1.1 × VDIV`，设置前按当前档位计算。
- 测量关键字用 `PKPK` 而不是 `VPP`；部分命令必须写完整形式（如 `:CHANn:PROB`）。
- 未启用的 PWM 通道（风扇、水泵）会因相邻通道串扰测到非零占空比，不代表真实输出。
- 3.3V 硬件信号把通道档位设为 **2V/格**。

## 来源

- 技能与脚本：`assets/skills/siglent-scope-control/`（源：`ReadingLampController4ESP32S3:.trae/skills/siglent-scope-control/`）
- 完整操作手册：`assets/docs/示波器操作指南.md`
- 截图样例：`assets/scope/`
- 编程手册与用户手册 PDF 体积较大，未纳入本库，保留在 `ReadingLampController4ESP32S3:Doc/`。
