# How to keep an AI agent from checking off the wrong Markdown task

## AI 勾选待办前，怎样防止行号变化导致误操作？

An assistant reads “Order paper” on line 2. Before it acts, a colleague inserts another task above it. Reproduce the race with two versions of one note. The second printf simulates the colleague's edit.

第一次读取时，第 2 行是订纸。等人确认时，同事已经在上面插入了联系供应商的任务。下面连续写入两个版本来模拟这个变化。

### Reproduce · 复现

Use a **new empty folder** for this guide. Run each block in that same folder. The commands create or change practice files. Tested on Linux with Bash, Node.js 24.11.0 and LifeOS CLI 0.1.22.

本篇请在**新建的空文件夹**中逐段运行。命令会写入练习文件。确认当前路径后再执行，避免覆盖同名笔记。用 `lifeos --version` 核对版本。如需安装，可运行 `npm install -g @life-os/cli@0.1.22`。

```bash
printf '# Print\n- [ ] Order paper\n' > Print.md
lifeos tasks todo vault=. --json
printf '# Print\n- [ ] Call supplier\n- [ ] Order paper\n' > Print.md
lifeos task done ref=Print.md:2 'expected=- [ ] Order paper' vault=.
```

Expect exit code 1 and task_line_changed. Inspect the file before doing anything else. Both boxes should still be empty. Reconfirm the new location with the person who requested the change before running the following example.

预期最后一条命令退出码为 1，提示 task_line_changed。打开 Print.md 检查两个方框都没被勾上。重新确认要完成的是订纸，再执行下一段。

### Check the result · 核对结果

```bash
lifeos tasks todo vault=. --json
lifeos task done ref=Print.md:3 'expected=- [ ] Order paper' vault=.
cat Print.md
```

Only line 3 should be checked. Pass the exact Markdown line including the checkbox. Two identical lines can still match the same expected text, so keep the note path and surrounding heading in the review.

只有第 3 行变成已完成。expected 里保留完整的 Markdown 原文。如果上下两行恰好一模一样，仅比对文字无法区分任务，还要核对路径和所在小节。

[All guides · 全部练习](README.md) · [Open-source LifeOS Skill](https://github.com/quanru/lifeos-skill) · [Obsidian LifeOS 模板](https://github.com/quanru/obsidian-example-lifeos)
