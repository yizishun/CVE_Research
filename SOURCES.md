# 选题与订阅

核对日期为 2026-12-25。建议只看两条公告流，每周挑 3–4 篇。遇到值得读的历史案例也可以直接入选，无需追赶公告进度。

## 只保留两个日常入口

| 项目 | 日常入口 | 查历史与补证 |
|---|---|---|
| Linux | [linux-cve-announce](https://lore.kernel.org/linux-cve-announce/) · [邮件列表](https://subspace.kernel.org/vger.kernel.org.html) · [摘要订阅说明](https://subspace.kernel.org/subscribing.html) | [内核安全团队 vulns 仓库镜像](https://kernel.googlesource.com/pub/scm/linux/security/vulns/) 中的 [published](https://kernel.googlesource.com/pub/scm/linux/security/vulns/+/master/cve/published/) 按年份保存公告。按编号找同名 .mbox，读标题、文件路径、分支和提交。 |
| FreeBSD | [官方 RSS](https://www.freebsd.org/security/feed.xml) · [安全通知邮件](https://lists.freebsd.org/subscription/freebsd-security-notifications) | [历年 SA](https://www.freebsd.org/security/advisories/) → 公告的 Module、Affects、Corrected 和修订表 → [源码历史](https://cgit.freebsd.org/src/)。[EN](https://www.freebsd.org/security/notices/) 单独备查。 |

Linux 若偏好邮件，可向 `linux-cve-announce+subscribe-digest@vger.kernel.org` 发空邮件，按回信确认。FreeBSD 选 RSS 或邮件其中一种即可。[订阅文件](feeds.opml) 可导入阅读器，含 Linux Atom 与 FreeBSD RSS。本次网络访问 lore 页面及 Atom 返回 403，无法确认阅读器是否能直连。Linux 镜像的四份样本已读取。FreeBSD RSS 已解析，含 SA 和 EN，按标题前缀 `FreeBSD-SA-` 筛选，漏读时以完整列表为准。未代发邮件或开通订阅。

[Linux 官方说明](https://docs.kernel.org/process/cve.html)解释了为什么编号很多，也提醒适用性依赖具体配置。部分修复涉及多个提交。[FreeBSD 安全团队](https://www.freebsd.org/security/)区分基本系统、Ports、SA 和 EN。基本系统也有用户态组件，初期先看内核、文件系统和虚拟化。

## 你的四组筛选词

以下是给阅读器或邮件搜索用的关键词。点击方向可以尝试 lore 标题搜索，语法见 [kernel.org 的检索说明](https://people.kernel.org/monsieuricon/lore-lei-part-1-getting-started)。标题命中后，再核对具体文件。FreeBSD 可以在 SA 总表按模块名查找。

| 每轮建议 | Linux 标题 | Linux 路径 | FreeBSD 公告关键词 |
|---|---|---|---|
| [文件系统，2 篇](https://lore.kernel.org/linux-cve-announce/?q=s%3Aext4+OR+s%3Abtrfs+OR+s%3Avfs+OR+s%3Axfs) | ext4、btrfs、vfs、xfs | fs/ | tmpfs、ufs、vfs、zfs、nfs |
| [虚拟化，2 篇](https://lore.kernel.org/linux-cve-announce/?q=s%3AKVM+OR+s%3Avhost+OR+s%3Avirtio) | KVM、vhost、virtio | virt/kvm/、arch/*/kvm/、drivers/vhost/ | vmm、bhyve、virtio |
| [内存，1 篇](https://lore.kernel.org/linux-cve-announce/?q=s%3Amm+OR+s%3Avma+OR+s%3Ahugetlb) | mm、vma、hugetlb | mm/ | vm、pmap、mmap |
| [网络与进程，2 篇](https://lore.kernel.org/linux-cve-announce/?q=s%3Asocket+OR+s%3Atcp+OR+s%3Amptcp+OR+s%3Asched) | socket、tcp、mptcp、sched | net/、kernel/sched/ | socket、tcp、proc、jail、ptrace |

方向是轮换建议。第一轮中 4 篇 Linux、3 篇 FreeBSD；当周没有合适的新公告，直接从历史记录补。虚拟化要分清宿主、客户机和设备模型，尤其要区分 FreeBSD 内核 vmm 与用户态 bhyve。

## 从十条候选里选三条

每条满足一项得一分。优先 3 分以上，平分时选能与旧笔记对照的案例。

- 能找到官方公告与对应分支的代码修复。
- 可以用一句话说清想学的机制，如“异步任务何时归还引用”。
- 有维护者解释、回归测试或设计文档，可以独立检查理解。
- 两天内能读完核心改动，或者能明确限定为一个子问题。

## 按需打开的参考资料

- [CVE 官方数据仓库](https://github.com/CVEProject/cvelistV5)核对编号、记录状态与修改时间。例如 [ext4 的 JSON](https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/43xxx/CVE-2026-43066.json)。若记录变更或撤销，保留旧笔记并记录日期。查不到时写 unknown，不据此推断已撤销。
- [Linux 子系统维护信息](https://github.com/torvalds/linux/blob/master/MAINTAINERS)可把文件路径对应到维护列表，再用修复标题查 [lore](https://lore.kernel.org/all/) 的设计讨论。[Ubuntu CVE](https://ubuntu.com/security/cves) 用于核对具体发行版包，不把上游版本号直接套到发行版。
- [Linux kselftest](https://docs.kernel.org/dev-tools/kselftest.html) 与 [FreeBSD 测试手册](https://docs.freebsd.org/en/books/developers-handbook/testing/)用于寻找测试依据。上游包含测试和自己运行通过要分开记录。

本轮 Linux 四条在 CVE 服务可查到 PUBLISHED。FreeBSD 三条的编号与版本来自官方 SA，并核对了 releng/15.1 源码提交。此次 CVE 服务对这三条返回 404，中央记录状态保留为 unknown。
