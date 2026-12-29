# How to save a literal backslash in an Obsidian code note

## 把代码片段追加到 Obsidian 时，怎样保留反斜杠？

A note about a regular expression should retain the two characters backslash and n. If those characters turn into a line break, the example changes. A shell can preserve the text and the receiving command can still interpret it.

记正则表达式时，反斜杠和字母 n 要原样出现。即使 shell 已经用单引号保留了这两个字符，接收参数的程序仍可能把它们解释成换行。

### Reproduce · 复现

Use a **new empty folder** for this guide. Run each block in that same folder. The commands create or change practice files. Tested on Linux with Bash, Node.js 24.11.0 and LifeOS CLI 0.1.22.

本篇请在**新建的空文件夹**中逐段运行。命令会写入练习文件。确认当前路径后再执行，避免覆盖同名笔记。用 `lifeos --version` 核对版本。如需安装，可运行 `npm install -g @life-os/cli@0.1.22`。

```bash
printf '# Default\n' > Default.md
printf '# Literal\n' > Literal.md
lifeos append path=Default.md 'content=pattern=a\nb' vault=.
cat -n Default.md
```

The default command places b on a new line. Keep the quoting identical in the second command so only one variable changes.

默认写入时，字母 b 跑到下一行。第二次保持引号和正文不变，只增加一个开关。

### Check the result · 核对结果

```bash
lifeos append path=Literal.md 'content=pattern=a\nb' --literal-content vault=.
cat -n Literal.md
```

The pattern now fits on line 2 with a visible backslash. Use literal mode for examples that must survive a round trip. If you intended to create separate paragraphs, check the rendered output before choosing the mode.

现在整条表达式都留在第 2 行，可以看见反斜杠。保存代码、路径或转义示例时，先把写入结果与原文对照。如果目的是分段，先用短样例检查换行效果。

[All guides · 全部练习](README.md) · [Open-source LifeOS Skill](https://github.com/quanru/lifeos-skill) · [Obsidian LifeOS 模板](https://github.com/quanru/obsidian-example-lifeos)
