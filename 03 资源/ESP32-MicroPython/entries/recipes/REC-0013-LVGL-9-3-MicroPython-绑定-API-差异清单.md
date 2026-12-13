---
id: REC-0013
type: recipe
title: LVGL 9.3 MicroPython 绑定 API 差异清单（写应用前先看）
platform: ESP32-S3
firmware: MicroPython v1.29.0 / LVGL 9.3.0
verified: hardware
verified_at: 2026-11-21
projects: [SmartAquariumController, Cockpit]
tags: [lvgl, binding, api, ui, all]
updated: 2026-11-26
source: SmartAquariumController:Doc/DESIGN.md
similar: REC-0011, PIT-0037, PIT-0041
---

## 用途

用 `lv_binding_micropython`（LVGL 9.3.0）写 Python 应用时，直接套用 LVGL C 文档或网上 LVGL 8 的示例会报参数错误或属性缺失。本清单记录实测可用/不可用的写法，写页面前先对照。

固件与绑定版本见 `CON-0016`；绑定的 tick 推进见 `PIT-0035`。

## 差异清单

| 场景 | LVGL C / 旧版写法 | 本绑定实际写法 |
|---|---|---|
| 活动屏幕 | `lv_scr_act()` / `lv.scr_act()` | `lv.screen_active()` |
| 显示 / 隐藏对象 | `lv_obj_clear_flag(o, LV_OBJ_FLAG_HIDDEN)` / `clear_flag` | `add_flag(lv.obj.FLAG.HIDDEN)` / `remove_flag(...)`，**没有 `clear_flag`** |
| 设置样式 | `lv_obj_set_style_xxx(o, v, 0)` | `set_style_xxx(v, selector)`，selector 必填：`0` / `lv.PART.MAIN` / `lv.PART.INDICATOR` |
| 进度条赋值 | `lv_bar_set_value(o, v, LV_ANIM_OFF)` | `bar.set_value(v, 0)`，第二个参数是动画标志，**不能省** |
| 圆弧赋值 | `lv_arc_set_value(o, v)` | `arc.set_value(v)`，**只接受 1 个参数** |
| 遍历子对象 | `lv_obj_get_child_cnt/o` | `get_child_count()` / `get_child(i)` |
| 隐藏滚动条 | 设 `scrollbar_mode` | `set_scrollbar_mode(lv.SCROLLBAR_MODE.OFF)`；**不要**用 `remove_flag(SCROLLABLE)`，那会同时禁止滚动，dropdown / keyboard 无法操作 |
| 百分比 / 内容尺寸 | `LV_PCT(x)` / `LV_SIZE_CONTENT` | `lv.pct(x)` / `lv.SIZE_CONTENT` |
| 透明度 | `LV_OPA_COVER` 等 | `lv.OPA.COVER` / `lv.OPA.TRANSP` |
| 可用控件 | LVGL8 旧名 `lv.img` / `meter` | **2026-11-26 Cockpit 实测更正**：`lv.image`、`lv.canvas`、`lv.line`、`lv.buttonmatrix`、`lv.scale` 均可用（`lv_conf.h` 对应开关=1）；旧名 `lv.img` 不存在——**勿用旧名探测，会误判未编入**。`meter` 是 LVGL9 官方删除的控件，用 `scale` 替代 |
| 对象身份比较 | `disp_a is disp_b` | **用 `==`**：绑定每次调用返回新 wrapper，`is` 永假 |
| display 创建后取活动屏 | `lv.screen_active()` / `lv.display_get_default()` | 堆增长后可能返回垃圾甚至崩溃；用捕获实例 `disp.get_screen_active()`，且 LVGL 代码须冷启动运行（PIT-0041） |
| 内置字体 | montserrat 全字号 | 仅 `font_montserrat_14/16/24` + `font_song_16/20/24`，**无 montserrat_20**，引用即 AttributeError |
| 屏幕截图 | `lv.snapshot_take(obj)` 返回 image_dsc | 本绑定为 **2 参** `snapshot_take(obj, cf)`；返回 **`lv_draw_buf_t`**（读 `header.w/h/cf`、`data`、`data_size`，data 必要时 `__dereference__(size)`）；释放用 `lv.draw_buf_destroy(dsc)`，`snapshot_free` 报 `Can't convert lv_draw_buf_t to lv_image_dsc_t`（Cockpit 2026-11-26 实测 480×320 RGB565 cf=18 截图成功） |

## 使用约定

- `set_style_*` 必须带 selector：给主部件设样式传 `0` 或 `lv.PART.MAIN`；进度条/圆弧的填充色传 `lv.PART.INDICATOR`：

```python
bar.set_style_bg_color(track, lv.PART.MAIN)
bar.set_style_bg_color(color, lv.PART.INDICATOR)
```

- 隐藏滚动条要**递归**设置：容器、子容器、以及运行时创建的 modal（dropdown、keyboard）都要覆盖，否则内部容器仍会冒出滚动条。
- 字体不属于 API 差异，但同样易错：所有含中文的控件都要显式指定内置字体，见 `PIT-0037`。
- 需要在运行时创建的控件（modal、keyboard）同样适用上表，不要只在构建期设一次。

## 验证状态

hardware：SmartAquariumController 六页界面（卡片、指标、进度条、圆弧、滑块、下拉、键盘）按上表写法上板渲染与交互正常。

## 来源

`SmartAquariumController:Doc/DESIGN.md` 第 15.3 节；`ui/lvgl_app.py`（L146-L149、L222-L228、L234-L243、L486、L535-L537、L655-L659）。
