# 内核 CVE 研读库

每两天读一例。先弄清正常情况下内核必须保证什么，再看修复如何保证这一点。按这个节奏，一年约 180 篇。单人维护时，优先把时间留给读代码和复盘。

[选题与订阅](SOURCES.md) · [库结构和实验环境](DESIGN.md) · [分析模板](templates/case/notes.md) · [元数据模板](templates/case/meta.toml)

## 收录原则

[案例库](cases/) 只收录本人已分析的 CVE。候选题目留在库外，完成分析后再手动归档。

**第一天**先读公告和子系统文档，画一张正常状态图，写下自己的预期，再读改动。**第二天**核对一个分支的修复记录和测试证据，写一个仍待确认的问题，关联一篇旧笔记。遇到硬件限制就写明，仍然可以完成阅读。

## 自写 PoC

每个案例都有 [PoC 记录模板](templates/case/poc/README.md)。在 `meta.toml` 里分别维护研读进度 `stage`、自写进度 `poc_status` 和验证结果 `verification`。写完但尚未运行时，可同时记录 `written` 与 `not_run`。

**公开仓库**仅跟踪 `poc/README.md` 中的摘要。该目录下其他文件、案例的 `lab.toml` 和本地索引都默认忽略，换服务器时需要单独迁移并备份。提交前检查笔记和 `runs/*.md` 是否已经脱敏。

## 本地使用

直接编辑文本即可。可选的 Python 3.11+ 小工具仅在手动执行时读取本地卡片，没有网络请求、定时任务或自动分析。索引包含笔记全文，按私有数据保管。

```sh
python3 catalog.py
python3 catalog.py linux rollback
python3 catalog.py 引用
python3 catalog.py in_progress
sqlite3 -header -column .local/catalog.sqlite "SELECT os, subsystem, count(*) AS n FROM cases GROUP BY os, subsystem;"
```

完成分析后，将 `templates/case/` 复制为 `cases/<编号年份>/<CVE-ID>/`，填写 `meta.toml` 和 `notes.md`，将 `stage` 设为 `reviewed`，再运行 `python3 catalog.py` 更新索引。

## 每次手动交给 Codex 的问题

> 阅读本条目的公告、上游修复与对应测试，先解释正常行为，再对照我的笔记。请用提交、路径、函数名支持关键结论，区分公告事实、代码推断和实际测得的结果。核对指定分支，指出缺证据的地方，最后问我三个能检验理解的问题。只读分析，不执行外部样本或更改研究状态。

每七篇做一次闭卷复盘。任选两篇不同子系统的案例，用同一条规则解释它们，再说出这条规则在哪里失效。把答案写回相应笔记，方便以后按机制检索。
