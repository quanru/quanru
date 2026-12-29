# How to spot a truncated Obsidian task list before sharing it

## AI 只列了两条待办，怎么判断是否还有遗漏？

An editor needs the full checklist before sending a proof. A short result can mean that a limit was applied. This example makes the problem visible with only five lines.

给编辑交接校样时，五件事完成了一件。第一次查询刻意只取两条，第二次扩大上限。先比较接口报告的匹配总数，再决定能不能把列表称为完整清单。

### Run the example · 动手试试

Use a new empty directory. The first command writes a sample note and replaces any existing file with that name. Tested with Bash, Node.js 24, Python 3 and LifeOS CLI 0.1.22 on Linux.

在新建的空目录中运行，首条命令会覆盖同名文件。使用 `lifeos --version` 核对版本。如需安装，可运行 `npm install -g @life-os/cli@0.1.22`。练习使用虚构笔记，无需连接 AI 服务。

```bash
printf '%s\n' '- [ ] Read draft' '- [ ] Check chart' '- [ ] Add credits' '- [ ] Send proof' '- [x] Pick title' > Issue.md
for n in 2 10; do
  lifeos tasks todo limit="$n" vault=. --json | python3 -c '
import sys, json
d = json.load(sys.stdin)
print("shown", len(d["items"]), "matched", d["totalCount"])
if len(d["items"]) != d["totalCount"]:
    print("Partial results. Do not publish a complete list.")
else:
    for row in d["items"]:
        print(row["file"], row["line"], row["text"])
'
done
```

### Check your result · 对照结果

The first pass prints “shown 2 matched 4” and withholds the list. The second prints “shown 4 matched 4” and gives the source line for each task. Pick title is already checked.

第一轮只展示 2 条，但匹配 4 条，因此脚本拒绝输出完整清单。第二轮显示 4 条并给出原文位置。第 5 行选标题已经完成。

Matching totals only establish completeness for that query. They cannot reveal an omitted folder, an unrecognized checkbox or the wrong vault. Verify the scope and a known item before handing the result to an agent.

核对数量只能发现这次查询有没有截断。它无法识别选错笔记库、目录没读到或任务语法没被识别。交接前再选一条已知任务核对路径，例如 Issue.md 第 4 行的 Send proof。

[Obsidian LifeOS guides](README.md) · [LifeOS Skill](https://github.com/quanru/lifeos-skill) · [开源示例库](https://github.com/quanru/obsidian-example-lifeos)
