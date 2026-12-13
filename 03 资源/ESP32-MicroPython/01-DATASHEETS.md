# 数据手册索引

> 由 `python tools/kb.py datasheets` 根据 `assets/datasheets/manifest.json` 生成，请勿手工编辑。
> 用法：先在本表按型号或类别定位，拿到接口、地址与关键参数；需要寄存器细节时再打开对应 PDF。

| 型号 | 类别 | 接口 | 地址 | 供电 | 关键参数 | 文档 | 使用项目 |
|---|---|---|---|---|---|---|---|
| BH1750 | 光照 | I2C | 0x23（ADDR 拉高为 0x5C） | 3.3V | 1–65535 lx | [BH1750.pdf](assets/datasheets/BH1750.pdf) | PM5350PMonitor4ESP32S3 |
| BMP280 | 气压 / 温度 | I2C / SPI | 0x76 或 0x77 | 3.3V | 300–1100 hPa，温度补偿 | [BMP280.pdf](assets/datasheets/BMP280.pdf) | PM5350PMonitor4ESP32S3 |
| GXTH35 | 温湿度 | I2C | 以手册为准 | 3.3V | 温湿度，具体量程见手册 | [GXTH35.pdf](assets/datasheets/GXTH35.pdf) | PM5350PMonitor4ESP32S3 |
| HDC1080 | 温湿度 | I2C | 0x40 | 3.3V | 湿度 ±2%RH，温度 ±0.2°C | [HDC1080.pdf](assets/datasheets/HDC1080.pdf) | PM5350PMonitor4ESP32S3、CustomMicropython |
| HTU21D | 温湿度 | I2C | 0x40 | 3.3V | 湿度 ±2%RH，温度 ±0.3°C | [HTU21D.pdf](assets/datasheets/HTU21D.pdf) | ReadingLampController4ESP32S3 |
| LM75A | 温度 | I2C | 0x48–0x4F | 3.3V | ±2°C，-55–125°C | [LM75A.pdf](assets/datasheets/LM75A.pdf) | ReadingLampController4ESP32S3 |
| PM5350 | 电能计量 | Modbus RTU / TCP | 从站地址可配置 | 3.3V 逻辑 | 三相电压、电流、功率、电能 | [PM5350.pdf](assets/datasheets/PM5350.pdf) | PM5350PMonitor4ESP32S3 |
| PMS5003I | 颗粒物 | I2C / UART | I2C 模式需 SET 引脚接地 | 5V | PM1.0 / PM2.5 / PM10 | [PMS5003I.pdf](assets/datasheets/PMS5003I.pdf) | ReadingLampController4ESP32S3 |
| SHT20 | 温湿度 | I2C | 0x40 | 3.3V | 湿度 ±3%RH，温度 ±0.3°C | [SHT20.pdf](assets/datasheets/SHT20.pdf) | ReadingLampController4ESP32S3 |

## 缺失文档（0）

_无_

## 文档来源（4）

- HTU21D：https://cdn-shop.adafruit.com/datasheets/1899_HTU21D.pdf
- LM75A：https://www.ti.com/lit/ds/symlink/lm75a.pdf
- PM5350：https://download.schneider-electric.com/files?p_Doc_Ref=JPT40398&p_enDocType=User+guide&p_File_Name=JPT40398-02.pdf
- SHT20：https://sensirion.com/media/documents/CCDE1377/635000A2/Sensirion_Datasheet_Humidity_Sensor_SHT20.pdf

## 相关条目

- 传感器驱动与 API：`REC-0005`
- PMS5003I 接入约束：`CON-0010`
