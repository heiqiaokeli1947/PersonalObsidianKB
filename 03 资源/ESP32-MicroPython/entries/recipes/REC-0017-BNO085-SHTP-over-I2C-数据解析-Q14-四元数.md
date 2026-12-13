---
id: REC-0017
type: recipe
title: BNO085 SHTP over I2C 数据解析：分包、通道、Q14 四元数与欧拉角
platform: ESP32-S3
firmware: MicroPython v1.29.0
verified: hardware
verified_at: 2026-12-02
projects: [Cockpit]
reused_by: 
tags: [bno085, shtp, i2c, quaternion, sensor, driver]
updated: 2026-12-03
source: Cockpit:drivers/bno_i2c.py
similar: PIT-0043, REC-0005
---

## 用途

在没有现成 BNO085 MicroPython 库的情况下，用 SHTP over I2C 读取旋转矢量（报告 `0x05`），得到四元数并转换为姿态角。底层必须使用 SoftI2C 和限流，原因见 PIT-0043。

## 一次读包

```text
writeto(addr, b"\x00")       # 以 STOP 结束
readfrom(addr, 4)            # [len_lo, len_hi, ch, seq]
writeto(addr, b"\x00")
readfrom(addr, n)            # 整包，包体 = data[4:]
```

包头长度包含 4 字节包头；`len_hi` 的 bit7 是续传标志，计算长度必须 `& 0x7F`。只接受 `4 < n <= 1024`，非法长度直接丢弃。

## 通道与初始化

- 通道：0=SHTP 控制、1=executable、2=命令、3=报告。
- Set Feature `0xFD` 发通道 2；软复位 `0x01` 发通道 1；产品 ID 请求 `0xF9` 发通道 0。
- 序号按通道独立维护，不能跨通道共用一个计数器。
- 实测初始化顺序：在线探测 → 等广告 800ms → 通道 1 软复位 → 等广告 2.5s → 通道 0 产品 ID 请求 → 通道 2 开启 `0x05`、周期 50000us。
- 广告包是通道 0 且包体长度大于 100 的包；等不到时先查供电、模式和上拉。

## 报告解析

通道 3 是批量包，可能包含多条记录：

```text
[0xFB][5 字节时间戳] [id][len][payload] [id][len][payload] ...
```

不要把 `0xFB` 当报告 ID，也不要硬编码整条批量包中四元数的绝对偏移。当前驱动逐字节扫描 `0x05` 候选记录，再用四元数模长校验排除伪报告。

`0x05` 记录布局：报告 ID、序号、状态、精度/延迟之后，从记录起始 **+4** 读取 `i/j/k/w` 四个 int16 小端数，标度为 **Q14 = 1/16384**（不是 Q15）。

```python
q = i*i + j*j + k*k + w*w
valid = 0.64 < q < 1.44   # 模长 0.8~1.2
```

通道 0 周期性出现的短错误包也要读掉，否则后续包会错位；序号只用于丢包统计，不用于对齐。

## 四元数转欧拉角

```python
yaw   = atan2(2*(w*k + i*j), 1 - 2*(j*j + k*k))
pitch = asin(clamp(2*(w*j - k*i), -1, 1))
roll  = atan2(2*(w*i + j*k), 1 - 2*(i*i + j*j))
```

`asin` 输入必须钳制到 `[-1, 1]`，避免浮点误差偶发越界。优化应优先减少 I2C 事务和包大小，而不是优化几十条字节解析操作。

## 验证状态

hardware：GY-BNO08x + ESP32-S3，2026-12-02；3 分钟 7197 帧 0 错误，平放时 pitch/roll 约为 0。

## 来源

`Cockpit:drivers/bno_i2c.py`、`Cockpit:飞机仪表盘项目方案 .md` 第 5.3.2 节。
