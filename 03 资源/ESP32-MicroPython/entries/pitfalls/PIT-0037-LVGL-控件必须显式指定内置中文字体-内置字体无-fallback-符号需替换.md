---
id: PIT-0037
type: pitfall
title: LVGL 控件必须显式指定内置中文字体，内置字体不支持 fallback，符号需替换为字体已有字符
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-21
projects: [SmartAquariumController]
tags: [lvgl, font, chinese, ui]
updated: 2026-11-25
source: SmartAquariumController:Doc/DESIGN.md
similar: REC-0011
---

## 症状

中文显示成缺字占位方框；或下拉箭头、WiFi 等符号图标显示成方框。

## 根因

LVGL 主题默认使用拉丁字体（如 `montserrat_*`），不含中文字形。控件不显式设置字体就继承主题字体，中文必然缺字。

## 解法

- 所有可能含中文的控件显式 `set_style_text_font(lv.font_song_16, 0)`（或 `song_20` / `song_24`）；数字/单位才用 `montserrat_14`。
- 封装统一入口，默认就带中文字体，只有需要等宽数字时才覆盖，避免漏设：

```python
label.set_style_text_font(font if font is not None else lv.font_song_16, 0)
```

- 下拉列表要同时设置按钮本身与 `dropdown.get_list()` 的字体。
- **内置中文字体不支持 fallback**：`SYMBOL.DOWN` 等符号不在 song 字库中，会渲染成方框。需直接用字体里已有的字符替换，例如用 `\u2228`（下尖号）代替默认箭头。

## 适配点

- 编译进固件的字体是有限字符集（本项目为 GB2312 全字符集），字库外字符一律显示方框；不要指望主题字体兜底。
- 新增符号前先在字库里确认存在，或改用纯文本。

## 验证

SmartAquariumController 六页界面上板后中文、图标显示正常，无方框。

## 来源

`SmartAquariumController:Doc/DESIGN.md` 第 10.4 节；`ui/lvgl_app.py` L147-L149、L361-L364。
