# Markdown 日历改期后有两条待办？AI 改写时动了预算数字？

[English](README.md) · [下载练习包](https://github.com/quanru/quanru/raw/refs/heads/main/examples/aino-markdown/aino-markdown.zip)

我是 Aino 的开发者。这里用虚构笔记演示两种检查方法，样例没有取自真实用户或应用运行记录。解压后，在 check.py 所在目录打开终端。需要 Python 3.9 或更新版本，无需安装依赖、联网或配置 AI。脚本只读文件。

## 把报价单从周四挪到周五

改期以后，原地改日期和移到另一篇笔记都可能合理。先检查同一件事还剩几条未完成的记录。

```sh
python3 check.py calendar calendar/before calendar/updated
python3 check.py calendar calendar/before calendar/moved
python3 check.py calendar calendar/before calendar/duplicate
```

第一组显示 same file，日期改了，待办还在 Thu.md。第二组显示 different file，待办到了 Fri.md。第三组显示 multiple open matches，周四和周五各留一条。按输出的文件名和行号打开检查。另一个编号 Q4170 不会被计入。

想在 [Aino 任务日历](https://aino.md/zh/aino-7-day-capture-schedule-review)里试，复制 before 文件夹，用应用给 Q417 安排日期。保存后在文件夹外留一份副本，再改期、保存，把命令中的两个目录换成改期前后的路径。回到笔记单独确认日期。样例里的 Thu 和 Fri 只是文字标记。

脚本只数 UTF-8 的 .md 文件里带独立编号 Q417 的未勾选列表项，编号两边用空白分隔。可用 `--token` 指定别的编号。脚本不解析日期、代码围栏或插件数据库。找不到待办时，先排查是否已勾选、删除或改过编号。

## 只让 AI 缩短第二段，第一段的预算还对吗？

用两段虚构文字试一次。第一段写预算上限 750 欧元，第二段写发送报价的计划。第一次拒绝改写，另存一份。第二次接受改写，再留一份。用真实笔记前，先[核对模型会收到哪些内容](https://aino.md/zh/local-markdown-ai-sovereignty)。

```sh
python3 check.py reject edit/before.md edit/rejected.md
python3 check.py accept edit/before.md edit/accepted.md
python3 check.py accept edit/before.md edit/overreach.md
```

第一份应逐字节一致。第二份应只改动第二段。最后一份把 750 改成了 570，脚本会提示第一段或分隔符发生变化。

样例要求恰好两段，中间有空行。换行符变化也会影响判断。改写后的意思是否准确还需人工核对。每组最后一条命令都故意展示异常。退出码 0 表示符合预期，1 表示检查未通过，2 表示输入错误。
