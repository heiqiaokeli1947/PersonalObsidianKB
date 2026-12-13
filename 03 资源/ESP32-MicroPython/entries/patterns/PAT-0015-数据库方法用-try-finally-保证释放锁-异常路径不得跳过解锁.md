---
id: PAT-0015
type: pattern
title: 数据库方法用 try/finally 保证释放锁，异常路径不得跳过解锁
platform: ESP32-S3
firmware: MicroPython v1.28.0
verified: hardware
verified_at: 2026-09-22
projects: [Aotomizer4ESP32S3]
tags: [btree, lock, exception, thread]
updated: 2026-11-16
source: project_memory.md @Aotomizer4ESP32S3
---

## 做法

所有 btree 读写方法的结构固定为：

```python
def setValue(self, key, value):
    dbLock.acquire()
    try:
        self.db[key] = value
        self.db.flush()
        return True
    except Exception as e:
        log("db set failed", e)
        return False
    finally:
        dbLock.release()
```

## 原因

解锁若写在 `try` 末尾，任何异常都会跳过它，锁永久占用，后续所有读写（含 Web 线程）全部阻塞，表现为设备“卡死但还在跑”。

## 适配点

- 只允许一个入口获取锁，不要在方法内部嵌套获取；
- 异常要返回明确失败值，由调用方决定是否重试。

## 来源

`project_memory.md @Aotomizer4ESP32S3`。
