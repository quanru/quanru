# How to tell whether a search hit is still an open task in Obsidian

## 在 Obsidian 搜到关键词后，怎样判断事情还没做完？

A colleague asks whether anyone still needs to check the ink. Searching filenames alone misses the answer. Searching every mention finds a completed task too. Compare three queries on one file.

同事问还需不需要检查墨水。搜标题会漏掉正文，搜正文又会找到已经打勾的记录。用同一个词做一次对照。

### Reproduce · 复现

Use a **new empty folder** for this guide. Run each block in that same folder. The commands create or change practice files. Tested on Linux with Bash, Node.js 24.11.0 and LifeOS CLI 0.1.22.

本篇请在**新建的空文件夹**中逐段运行。命令会写入练习文件。确认当前路径后再执行，避免覆盖同名笔记。用 `lifeos --version` 核对版本。如需安装，可运行 `npm install -g @life-os/cli@0.1.22`。

```bash
printf '# Kit\n- [ ] Order paper #print\n- [x] Check ink #print\n' > Kit.md
lifeos search query=ink vault=. --json
lifeos search type=content query=ink vault=. --json
```

The first result has count 0. The second finds Kit.md line 3. Read the checkbox before turning that hit into an action item.

第一次返回 0 条，第二次找到 Kit.md 第 3 行。把搜索结果放进待办清单前，核对它的状态。

### Check the result · 核对结果

```bash
lifeos tasks todo keyword=ink vault=. --json
lifeos tasks done keyword=ink vault=. --json
lifeos tasks todo keyword=paper vault=. --json
```

The counts should be 0, 1 and 1. The ink check is complete. Ordering paper remains open. A checkmark alone doesn't say when the work happened. Avoid putting it in this week's accomplishments without a date.

这三次查询的结果数量应为 0、1、1。检查墨水已经完成，订纸仍待处理。勾选标记没有标明时间，因此仅凭这篇笔记无法断定检查发生在本周。

[All guides · 全部练习](README.md) · [Open-source LifeOS Skill](https://github.com/quanru/lifeos-skill) · [Obsidian LifeOS 模板](https://github.com/quanru/obsidian-example-lifeos)
