# 跨项目知识库

存放 ESP32 / MicroPython 多项目之间可复用的硬约束、工程模式、参考实现和踩坑结论。
目标是：新项目开工时直接查库，功能验证后回写，避免同一问题反复排查。

## 目录结构

```
_KB/
├── 00-INDEX.md        自动生成的索引（勿手工编辑）
├── 01-DATASHEETS.md   数据手册索引（按型号查接口/地址/参数）
├── SKILL.md           给 AI 的执行规程：检索 → 复用 → 回写
├── CHANGELOG.md       条目变更记录（脚本自动追加）
├── entries/
│   ├── constraints/   CON 硬约束
│   ├── patterns/      PAT 工程模式
│   ├── recipes/       REC 参考实现（源文件路径 + API 契约 + 适配点）
│   ├── pitfalls/      PIT 踩坑与修复
│   └── tooling/       TOOL 工具与设备（示波器、开发板资料）
├── assets/
│   ├── boards/        开发板引脚图与引脚分配表
│   ├── scope/         示波器截图样例
│   ├── datasheets/    传感器与芯片数据手册 PDF 及清单
│   ├── docs/          操作指南全文
│   └── skills/        可复制的项目技能（siglent-scope-control）
├── inbox/             从项目记忆抽取的候选条目，待人工确认
└── tools/kb.py        维护工具（仅标准库）
```

## 条目字段

```yaml
id: PIT-0003                 # 类型前缀 + 序号，自动分配
type: pitfall                # constraint | pattern | recipe | pitfall
title: 主循环阻塞导致渐变突变
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware           # hardware（硬件已验证）| code-only（仅代码推断）
verified_at: 2026-11-12
projects: [ReadingLampController4ESP32S3]
tags: [pwm, ramp, watchdog]
updated: 2026-11-15
source: ReadingLampController4ESP32S3@main.py#L120
```

## 常用命令

```powershell
cd d:\develop\ESP32\_KB

python tools\kb.py new --type pit --title "标题" --tags pwm,ramp --verified hardware
python tools\kb.py search 渐变
python tools\kb.py index
python tools\kb.py lint
python tools\kb.py extract c:\Users\Administrator\.trae-cn\memory\projects\<项目>\project_memory.md --project 项目名
python tools\kb.py promote inbox\20261115-pit-01.md --verified code-only --tags i2c
python tools\kb.py audit
python tools\kb.py digest
python tools\kb.py draft
python tools\kb.py reuse CON-0002 --project DoorBell4ESP32S3
python tools\kb.py stats
```

## 日常更新方式

1. **开发前**：读 `00-INDEX.md`，搜关键词，确认是否已有结论或可复用模块。
2. **开发中**：遇到新坑，先修好并硬件验证，再记录。
3. **功能验证通过后**：新建 `PIT`/`CON`/`PAT` 条目；若是通用模块，再更新 `REC` 条目。
4. **提交前**：跑 `index` + `lint` + `audit`，确保 0 error。

`audit` 每周跑一次，检查四类问题：超过 180 天未复验的硬件结论、`source` 已失效的孤儿条目、`inbox/` 积压超过 7 天的候选、索引未同步。阈值可调：`audit --max-age-days 180 --inbox-days 7 --cold-days 365`。

`digest` 对比上次扫描时间，列出各项目有改动的文档与核心代码，输出到 `reports/pending-digest-YYYYMMDD.md`，用于发现「可能有新知识但还没入库」的地方。`draft` 把 `inbox/` 候选汇总成一份草稿，便于集中审阅。`reuse` 记录条目被哪个项目复用，`audit` 会据此提示长期无人使用的冷门条目。

AI 会话内由 `SKILL.md` 规定何时查库、何时回写；工具只负责 ID 分配、索引生成和一致性校验。

## 质量约定

- `verified` 不允许虚标；`code-only` 的条目在新项目使用后必须硬件验证并升级。
- 一条只讲一个结论，标题即结论，便于检索。
- `REC` 条目引用源文件而不是复制整份代码，避免版本分叉。
- 结论冲突时不覆盖，标注适用平台/版本，各自保留。

## 可选：纳入 git

```powershell
cd d:\develop\ESP32\_KB
git init
git add .
git commit -m "init: cross-project knowledge base"
```

建议把 `_KB` 作为一个独立仓库，便于跨项目共享与回溯。
