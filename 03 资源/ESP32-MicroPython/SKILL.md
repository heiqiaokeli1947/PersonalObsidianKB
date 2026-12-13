---
name: "cross-project-kb"
description: "跨项目通用知识库的检索与回写规程。ESP32/MicroPython 项目开始设计、复用模块、排障，或功能通过硬件验证后，按本规程查库与回写。"
---

# 跨项目知识库使用规程

知识库根目录：`d:\develop\ESP32\_KB`

本知识库的作用：把已经在硬件上验证过的约束、工程模式和参考实现固化下来，供后续项目直接复用，并在新项目中继续补充。

## 何时必须使用

1. 新项目或新功能开始设计前 —— 先查是否已有结论，避免重复踩坑。
2. 需要复用模块时（Web/数据库/WiFi/传感器/FSM/前端）。
3. 遇到硬件、驱动、时序类异常需要排障时。
4. 一个功能完成并通过硬件验证后 —— 必须回写。
5. 用户明确说「更新知识库」。

## 一、检索流程

1. 读 `00-INDEX.md`，按类型浏览：
   - `CON` 硬约束：平台/硬件层面不可违反的规则
   - `PAT` 工程模式：架构与通用写法
   - `REC` 参考实现：可直接移植的模块与 API 契约
   - `PIT` 踩坑与修复：症状 → 根因 → 解法
   - `TOOL` 工具与设备：示波器等仪器的用法、脚本与已知陷阱；开发板硬件资料
2. 关键词检索：`python tools/kb.py search <关键词>`（也可直接 grep `entries/`）。
3. 打开命中的条目，重点看 `verified`、`platform`、`firmware`、`适配点`。
4. 查不到时，到源项目（见条目 `source`）读代码确认，不要凭印象实现。

## 二、复用流程

1. `verified: hardware` 的结论可直接作为设计前提。
2. `verified: code-only` 的条目只能作为参考，落地后必须硬件验证，验证通过后将 `verified` 改为 `hardware` 并补 `verified_at`。
3. `REC` 条目只给源文件路径、API 契约和适配点，**不要整份拷贝后长期分叉**：
   - 从 `source` 指定的项目复制文件；
   - 逐条核对「适配点」（引脚、PWM 通道、数据库字段、WiFi 参数、线程模型）；
   - 新项目里修改后，若属于通用改进，回写更新 `REC` 条目，而不是让知识库里的描述过期。
4. 平台或固件版本不匹配时，先确认差异，再决定是否复用。
5. 复用完成后记录：`python tools\kb.py reuse <条目ID> --project <项目名>`，供 `audit` 判断条目是否仍在被使用。

## 三、回写流程（核心）

### 触发点

- 新功能通过硬件验证；
- 解决了一个此前未记录的坑；
- 发现了跨项目硬约束；
- 项目收尾/提交前。

### 步骤

1. **判类型**：约束 `CON` / 模式 `PAT` / 参考实现 `REC` / 踩坑 `PIT`。
2. **查重**：`python tools/kb.py search <关键词>`，或 `lint` 的疑似重复提示。已有条目则更新而不是新建。
3. **成稿**：
   - 新条目：`python tools/kb.py new --type pit --title "..." --tags a,b --verified hardware --source 项目@commit`
   - 从项目记忆批量抽取：`python tools/kb.py extract <project_memory.md> --project <项目名>`，产出到 `inbox/`，人工确认后 `promote`。
4. **必填字段**（缺一项就不算完成）：
   - `verified`：`hardware` 或 `code-only`，不得虚标
   - `verified_at`：该项结论实际完成硬件验证的日期；没有可追溯记录就留空，禁止填录入日期
   - `source`：项目名 + 文件/模块 + commit 或日期
   - `platform` / `firmware`：实际验证环境
   - `tags`：便于检索，2~5 个
5. **校验**：`python tools/kb.py index` 然后 `python tools/kb.py lint`，必须 0 error。
6. **汇报**：列出新增/修改的条目 ID 与标题；未经用户确认不要改动已有条目的结论。

### 条目写法要求

- `PIT` 必须写清「症状 → 根因 → 解法 → 验证」，症状要写成可观察的现象。
- `CON` 必须写清「原因 → 违反后果」，否则后人会当作可选建议。
- `PAT` 的「关键代码」只放能说明模式的最小片段，完整实现指向 `source`。
- 不写「大概」「可能」这类无结论的句子；不确定就标 `code-only` 并注明待验证。

## 四、新项目接入

1. 在项目 `project_memory.md` 顶部加一行：`通用知识库：d:\develop\ESP32\_KB（先读 00-INDEX.md）`。
2. 可选：复制 `d:\develop\ESP32\_KB\.trae\skills\cross-project-kb\` 到新项目 `.trae/skills/`，让该项目的会话自动发现本规程。
3. 开发完成后按第三节回写，形成「复用 → 验证 → 回写」闭环。

## 五、定期巡检

每天 05:00 由定时任务自动执行：

- `audit`：过期复验、孤儿来源、inbox 积压、冷门条目；
- `digest`：扫描项目文档与核心代码的修改时间，生成 `reports/pending-digest-YYYYMMDD.md`，提示哪些文件可能有新知识；
- `extract`：三个项目的 `project_memory.md` 抽取候选到 `inbox/`；
- `index` + `lint`，结果写入 `reports/audit-YYYYMMDD.log`。

每周整理一次（或由每周定时任务生成草稿）：

1. `python tools\kb.py draft` 生成 `inbox/DRAFT-YYYYMMDD.md`，集中审阅候选；
2. 确认后逐条 `promote`，重复的删除；
3. `python tools\kb.py index && python tools\kb.py lint && python tools\kb.py audit`；
4. `git commit`。

阈值可调：`audit --max-age-days 180 --inbox-days 7 --cold-days 365`。

## 六、禁止事项

- 不把未验证的推断写成 `verified: hardware`。
- 不复制整份业务代码进知识库；知识库只存结论、契约、最小片段。
- 不修改源项目代码来完成「知识库整理」。
- 不在条目里堆放与结论无关的日志原文。
