# Obsidian 任务显示未阻塞，为什么还不能发播客？

一集播客要等剪辑完成才能发布。把剪辑勾掉，发布任务显示 `blocked: false`。如果有人把剪辑那行改成普通文字，发布任务也会显示同样的结果。前者有完成记录，后者丢了核对依据。

下面用 Obsidian LifeOS CLI 0.1.22 重现这个差别，再用一个[只读检查脚本](check_dependencies.py)区分两种情况。只需要空目录和虚构笔记。脚本用 Python 3.9 及以上版本的标准库，读取标准输入，不写文件，也不联网。

## 把剪辑记录改三次

在新的空目录里创建 `Episode.md`，写入下面三行。把本目录的 [check_dependencies.py](check_dependencies.py) 保存在同一文件夹。

```markdown
# Podcast
- [ ] Edit interview 🆔 cut01
- [ ] Publish episode ⛔ cut01
```

在这个目录里运行两条命令。第一条用来看发布任务的状态，第二条把全部任务交给脚本。只导出未完成任务会漏掉已经勾选的前置项。

```bash
lifeos tasks todo vault=. --json
lifeos tasks all vault=. --json | python3 check_dependencies.py
```

只改第 2 行，每次保存后重新跑上面的命令。

| 第 2 行 | 发布任务的 blocked | 脚本结果 | 接下来做什么 |
| --- | --- | --- | --- |
| `- [ ] Edit interview 🆔 cut01` | true | not-done | 先剪辑 |
| `- [x] Edit interview 🆔 cut01` | false | 空数组 | 已找到完成记录，再查发布前的其他条件 |
| `Edit interview` | false | missing | 找回原记录，向剪辑人确认 |

最后一种情况下，发布任务的 `dependsOn` 仍然包含 `cut01`。工具会给出下面这条线索，指向引用这个 ID 的文件和行号。

```json
[["missing", ["Episode.md", 3], "cut01"]]
```

## 再试三个容易混淆的状态

- 把第 2 行的状态写成 `[-]`，保留原 ID。在这份样例里，CLI 把它读作 CANCELLED。脚本只接受 DONE，所以会提醒你核对取消原因。
- 给两条不同任务写上相同的 `🆔 cut01`。duplicate 会列出这两处来源，ambiguous 会指出哪条任务引用了这个重复 ID。
- 让两个任务互相等待。把下面两行放在标题下面，替换原来的剪辑任务，保留发布任务。脚本会指出一个 cycle，方便你找当事人核实先后关系。

```markdown
- [ ] Edit interview 🆔 cut01 ⛔ cut02
- [ ] Approve transcript 🆔 cut02 ⛔ cut01
```

## 怎么判断结果可信？

脚本检查全部 ID 是否重复，并检查非 DONE 任务的直接依赖，最多展示一个环。它不推断没有写进笔记的依赖。退出码 0 表示本次输入中没发现上述问题，1 表示有待核对项，2 表示输入格式或数量异常。输出包含文件路径和 ID，分享前请先脱敏。

即使数量吻合，脚本也无法确定你选对了库，或发现上游过滤掉的记录。遇到 missing，先检查导出范围。不要让 AI 根据空结果自动发布、删除依赖或改动原文。

## How to audit Obsidian task dependencies

A completed prerequisite and a lost ID can both leave a task with `blocked: false`. Run the two commands above in a scratch folder. Compare the same publishing task after checking the edit and after removing its ID. Use an unfiltered export of **all** tasks to distinguish the cases. The script reports unresolved IDs, duplicate owners, non-DONE prerequisites and one example cycle if present. An empty report only covers the supplied records.

[Open-source Obsidian LifeOS sample vault](https://github.com/quanru/obsidian-example-lifeos) · [LifeOS Skill](https://github.com/quanru/lifeos-skill) · [More exercises](README.md)
