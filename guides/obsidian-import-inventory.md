# How to preview a PARA folder structure before importing Markdown notes

## 导入 Markdown 前，如何先清点附件并预览 PARA 目录？

Suppose an export contains two notes and a receipt. Before copying it into a working vault, ask two questions. What did the inventory see? Which paths would a template create? The empty PDF below tests extension counting only.

假设导出目录里有两篇笔记和一张收据。先清点原件，再预览模板准备新增的路径。这里故意用空文件代替 PDF，看看清单能证明什么。

### Reproduce · 复现

Use a **new empty folder** for this guide. Run each block in that same folder. The commands create or change practice files. Tested on Linux with Bash, Node.js 24.11.0 and LifeOS CLI 0.1.22.

本篇请在**新建的空文件夹**中逐段运行。命令会写入练习文件。确认当前路径后再执行，避免覆盖同名笔记。用 `lifeos --version` 核对版本。如需安装，可运行 `npm install -g @life-os/cli@0.1.22`。

```bash
mkdir Export
printf '# Expenses\n' > Export/Costs.md
printf '# Travel\n' > Export/Trip.md
touch Export/receipt.pdf
lifeos onboard inspect vault=Export --json
```

Look for inventory.markdown.count = 2 and inventory.attachments.pdf = 1. A zero-byte receipt also gets counted. Open important attachments yourself before considering a migration complete.

应看到两篇 Markdown 和一份 PDF。即使是零字节的收据也会计入，因此要单独打开重要附件检查内容。

### Check the result · 核对结果

```bash
lifeos onboard plan profile=para vault=Export --json
ls -A Export
```

Find 1. Projects in plan.creates. Compare that proposed path with the actual directory listing. The listing should still contain only Costs.md, Trip.md and receipt.pdf. On your own copy, inspect conflicts and skips before deciding which structure to use.

在 plan.creates 中找 1. Projects，再看实际文件列表。预览后只有原来的三个文件。换成自己的导出副本时，先检查 conflicts 和 skips，再判断哪些目录可以沿用。

[All guides · 全部练习](README.md) · [Open-source LifeOS Skill](https://github.com/quanru/lifeos-skill) · [Obsidian LifeOS 模板](https://github.com/quanru/obsidian-example-lifeos)
