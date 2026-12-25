# 内核 CVE 研读库

每两天读一例。先弄清正常情况下内核必须保证什么，再看修复如何保证这一点。按这个节奏，一年约 180 篇。单人维护时，优先把时间留给读代码和复盘。

[选题与订阅](SOURCES.md) · [库结构和实验环境](DESIGN.md) · [分析模板](templates/case/notes.md) · [元数据模板](templates/case/meta.toml)

## 第一轮 · 14 天

下列七条已核对上游公告，供选题用。点击编号进入本地卡片，点击组件进入一手资料。前两条已有示例笔记，其余保留为问题。没有任何一条标为实测。

| 天 | 案例 | 组件 | 合上补丁后，试着回答 |
|---|---|---|---|
| 1–2 | [CVE-2026-127749](cases/2026/CVE-2026-127749/notes.md) | [FreeBSD tmpfs](https://www.freebsd.org/security/advisories/FreeBSD-SA-26:94.tmpfs.asc) | 继承目录的组和保留文件的 setgid 位，分别由什么规则决定？ |
| 3–4 | [CVE-2026-43066](cases/2026/CVE-2026-43066/notes.md) | [Linux ext4](https://kernel.googlesource.com/pub/scm/linux/security/vulns/+/master/cve/published/2026/CVE-2026-43066.mbox) | 拿到引用后，哪些退出路径负有释放责任？ |
| 5–6 | [CVE-2026-98224](cases/2026/CVE-2026-98224/notes.md) | [Linux VMA](https://kernel.googlesource.com/pub/scm/linux/security/vulns/+/master/cve/published/2026/CVE-2026-98224.mbox) | 失败回滚为什么要看记账阶段？与上一题有何共同点？ |
| 7–8 | [CVE-2026-46158](cases/2026/CVE-2026-46158/notes.md) | [Linux MPTCP](https://kernel.googlesource.com/pub/scm/linux/security/vulns/+/master/cve/published/2026/CVE-2026-46158.mbox) | 异步任务结束时，谁归还 socket 引用？ |
| 9–10 | [CVE-2026-127762](cases/2026/CVE-2026-127762/notes.md) | [FreeBSD socket](https://www.freebsd.org/security/advisories/FreeBSD-SA-26:102.socket.asc) | 哪些状态允许内核改变同一块存储的用途？ |
| 11–12 | [CVE-2026-46147](cases/2026/CVE-2026-46147/notes.md) | [Linux arm64 KVM](https://kernel.googlesource.com/pub/scm/linux/security/vulns/+/master/cve/published/2026/CVE-2026-46147.mbox) | 如何分别论证资源归还和对象初始化的可见性？ |
| 13–14 | [CVE-2026-101319](cases/2026/CVE-2026-101319/notes.md) | [FreeBSD amd64 vmm](https://www.freebsd.org/security/advisories/FreeBSD-SA-26:84.vmm.asc) | 虚拟 CPU 的状态写入物理 CPU 前，哪一层负责校验？ |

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

新增时将 `templates/case/` 复制为 `cases/<编号年份>/<CVE-ID>/`，填好 `meta.toml` 和 `notes.md` 后再运行一次工具。只要有问题和公告就能开始，无需先配环境。上面的两周表是固定阅读建议，全部条目以目录为准。

## 每次手动交给 Codex 的问题

> 阅读本条目的公告、上游修复与对应测试，先解释正常行为，再对照我的笔记。请用提交、路径、函数名支持关键结论，区分公告事实、代码推断和实际测得的结果。核对指定分支，指出缺证据的地方，最后问我三个能检验理解的问题。只读分析，不执行外部样本或更改研究状态。

每七篇做一次闭卷复盘。任选两篇不同子系统的案例，用同一条规则解释它们，再说出这条规则在哪里失效。把答案写回相应笔记，方便以后按机制检索。
