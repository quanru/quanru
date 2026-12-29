# How to find a parent tag and its children without matching similar names

## Obsidian 怎样筛选父标签和子标签，又避开相似词？

For a print queue, include #print and #print/book, but keep #printer out. A task with two tags should appear once. Use the parsed tag list to make that rule explicit.

给印刷店的清单需要包含 #print 和 #print/book，维修打印机的 #printer 留给设备管理员。同一行有两个标签也只计一次。下面先读取待办，再检查每条任务的 tags 数组。

### Run the example · 动手试试

Use a new empty directory. The first command writes a sample note and replaces any existing file with that name. Tested with Bash, Node.js 24, Python 3 and LifeOS CLI 0.1.22 on Linux.

在新建的空目录中运行，首条命令会覆盖同名文件。使用 `lifeos --version` 核对版本。如需安装，可运行 `npm install -g @life-os/cli@0.1.22`。练习使用虚构笔记，无需连接 AI 服务。

```bash
printf '%s\n' '- [ ] Order paper #print' '- [ ] Return lens #photo' '- [ ] Bind #print/book' '- [ ] Fix #printer' '- [ ] Pack' '- [ ] Call #print #photo' > Studio.md
lifeos tasks todo vault=. limit=100 --json | python3 -c '
import json, sys
data = json.load(sys.stdin)
if data["totalCount"] != len(data["items"]):
    sys.exit("Incomplete result. Check the query limit.")
for row in data["items"]:
    tags = row.get("tags") or []
    if any(t == "print" or t.startswith("print/") for t in tags):
        print(row["file"], row["line"], row["text"])
'
```

### Check your result · 对照结果

The matching lines are 1, 3 and 6. For the parent alone, replace the condition with `if "print" in tags:`. That leaves lines 1 and 6.

结果是第 1、3、6 行。只要父标签时，把条件换成 `if "print" in tags:`，就只剩第 1 和第 6 行。这里按原始大小写比较。

Why check the array? In this exact six-line fixture, `lifeos tasks todo tag=print vault=. --json` on CLI 0.1.22 returned Return lens and Pack. An absent tag returned the full set in a separate test. Recheck on your installed version before relying on that flag.

本例中，CLI 0.1.22 直接用 tag=print 查到的是归还镜头和打包两条。上面的脚本绕开这个选项，并在结果不完整时停止。换版本后，可用这六行先核对一次。

[Obsidian LifeOS guides](README.md) · [LifeOS Skill](https://github.com/quanru/lifeos-skill) · [开源示例库](https://github.com/quanru/obsidian-example-lifeos)
