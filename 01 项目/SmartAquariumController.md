# SmartAquariumController

[[01 项目/项目索引|项目索引]] · [[02 领域/嵌入式开发|嵌入式开发]]

以下条目来自原库的项目关联记录。

## 工程模式（2）

- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0018-LVGL-多页界面刷新三原则-只刷可见页-值未变跳过-触摸期间暂停|PAT-0018 · LVGL 多页界面刷新三原则：只刷可见页、值未变跳过、触摸期间暂停]]
- [[03 资源/ESP32-MicroPython/entries/patterns/PAT-0019-自动手动模式控制权与参数组应用顺序-先应用上限再约束目标|PAT-0019 · 自动/手动模式控制权与参数组应用顺序：自动模式下用户操作先切手动，先应用上限再约束目标]] 〔仅代码推断〕

## 参考实现（1）

- [[03 资源/ESP32-MicroPython/entries/recipes/REC-0013-LVGL-9-3-MicroPython-绑定-API-差异清单|REC-0013 · LVGL 9.3 MicroPython 绑定 API 差异清单（写应用前先看）]]

## 踩坑与修复（6）

- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0035-LVGL-9-3-绑定必须显式启动-tick-定时器调用-lv-tick-inc-否则整屏黑屏触摸无响应|PIT-0035 · LVGL 9.3 绑定必须显式启动 tick 定时器调用 lv.tick_inc，否则整屏黑屏、触摸无响应]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0036-主循环禁止每轮-os-listdir-littlefs-遍历根目录约-110ms-把主循环压到-5Hz|PIT-0036 · 主循环禁止每轮 os.listdir，littlefs 遍历根目录约 110ms 会把主循环压到 5Hz]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0037-LVGL-控件必须显式指定内置中文字体-内置字体无-fallback-符号需替换|PIT-0037 · LVGL 控件必须显式指定内置中文字体，内置字体不支持 fallback，符号需替换为字体已有字符]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0038-MicroPython-ESP32-时间纪元-2000-01-01-NTP-秒需减-946684800-RTC-无效不伪造时间|PIT-0038 · MicroPython ESP32 时间纪元为 2000-01-01，NTP 秒需减 946684800；RTC 无效时不得伪造时间]] 〔仅代码推断〕
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0039-I2C-从设备拉低-SDA-锁死整条总线-软复位无效必须-DTR-硬复位|PIT-0039 · I2C 从设备拉低 SDA 会锁死整条总线，软复位无法解除，必须 DTR 硬复位]]
- [[03 资源/ESP32-MicroPython/entries/pitfalls/PIT-0040-自写-raw-上传脚本会静默截断文件-部署后必须校验大小与-CRC-优先用-mpremote|PIT-0040 · 自写 raw 上传脚本会静默截断文件，部署后必须校验大小与 CRC，优先用 mpremote]]
