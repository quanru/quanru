# How to open the right Obsidian note when two files have the same name

## Obsidian 有两篇同名笔记，怎样让 AI 读对文件？

A printer checklist and a camera checklist can both be called Kit.md. A wrong guess here puts a lens on the shopping list. Keep the names and make the path part of the answer.

打印清单和摄影清单都叫 Kit.md。要查归还镜头的期限，先让助手列出候选路径，避免它凭标题挑一篇。下面故意不写期限，顺便检查助手会不会编出日期。

### Reproduce · 复现

Use a **new empty folder** for this guide. Run each block in that same folder. The commands create or change practice files. Tested on Linux with Bash, Node.js 24.11.0 and LifeOS CLI 0.1.22.

本篇请在**新建的空文件夹**中逐段运行。命令会写入练习文件。确认当前路径后再执行，避免覆盖同名笔记。用 `lifeos --version` 核对版本。如需安装，可运行 `npm install -g @life-os/cli@0.1.22`。

```bash
mkdir Print Photo
printf '# Kit\n- [ ] Order paper\n' > Print/Kit.md
printf '# Kit\n- [ ] Return lens\n' > Photo/Kit.md
lifeos search query=Kit vault=. --json
lifeos read file=Kit vault=.
```

The last command should fail with “ambiguous” and list both paths. That is the useful part of the test. If a tool silently picks one, ask for the two paths explicitly.

最后一条命令会提示重名并列出两个路径。人确认要找的是摄影清单后，把路径连同文件夹一起传入。

### Check the result · 核对结果

```bash
lifeos read path=Photo/Kit.md vault=.
```

A good answer is “Return the lens, Photo/Kit.md line 2. No due date is recorded.” If you move the note later, repeat the search. A saved path may be stale.

验收时要同时看到“归还镜头”、来源 Photo/Kit.md 第 2 行和“未写期限”。文件移动后重新搜索。改名可以改善阅读体验，但本例无需重命名，也无需改动原有双链。

[All guides · 全部练习](README.md) · [Open-source LifeOS Skill](https://github.com/quanru/lifeos-skill) · [Obsidian LifeOS 模板](https://github.com/quanru/obsidian-example-lifeos)
