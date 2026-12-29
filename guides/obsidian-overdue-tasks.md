# Which overdue Obsidian tasks still need action?

## Obsidian 里的过期待办，哪些还要处理？

An invoice was archived years ago. Its original deadline is still on the line. Should it go into a reminder email? Compare the same note with and without a completion filter.

发票已经归档，但那一行仍留着过去的截止日期。今天发催办清单时，怎样排除已经做完的事？以下练习使用相距很远的日期，适用于 2001 年 1 月 1 日之后、2099 年 12 月 31 日之前。

### Run the example · 动手试试

Use a new empty directory. The first command writes a sample note and replaces any existing file with that name. Tested with Bash, Node.js 24, Python 3 and LifeOS CLI 0.1.22 on Linux.

在新建的空目录中运行，首条命令会覆盖同名文件。使用 `lifeos --version` 核对版本。如需安装，可运行 `npm install -g @life-os/cli@0.1.22`。练习使用虚构笔记，无需连接 AI 服务。

```bash
printf '%s\n' '- [ ] Renew permit 📅 2001-01-01' '- [ ] Review contract 📅 2099-12-31' '- [x] Archive invoice 📅 2001-01-01' '- [ ] Pick a date' > Work.md
lifeos tasks all due=overdue vault=. --json
lifeos tasks todo due=overdue vault=. --json
lifeos tasks todo vault=. --json
```

### Check your result · 对照结果

Read the counts in order. The first query finds two past deadlines, including the archived invoice. The second returns only Renew permit. The last shows three open items, including an undated one. The example assumes a date between January 2001 and December 2099.

按顺序检查三组结果。第一组有两条，其中包括已归档发票。第二组只剩续许可证。第三组有三条，包含没有填写日期的任务。

For a reminder, give an assistant the second result and ask for the source file, line and deadline. Verify Work.md line 1. Keep “Pick a date” on a separate planning list. Missing dates do not tell you how late something is.

让助手从第二组提取来源、行号与截止日期，检查是否指向 Work.md 第 1 行。没有日期的“Pick a date”可以单独安排时间。逾期结果为空也不能证明所有待办都做完了。

[Obsidian LifeOS guides](README.md) · [LifeOS Skill](https://github.com/quanru/lifeos-skill) · [开源示例库](https://github.com/quanru/obsidian-example-lifeos)
