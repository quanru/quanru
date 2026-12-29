# 用 AI 按 PARA 整理 Obsidian 笔记，移动前怎么查反向链接和同名文件？

[下载中英文练习包](https://raw.githubusercontent.com/quanru/quanru/main/examples/obsidian-para/LifeOS-PARA-Preview.zip) · [English](README.md) · [开源 LifeOS Skill](https://github.com/quanru/lifeos-skill)

场地资料 `Venue.md` 只有一句“场地容纳人数和设备说明”。它自己没有双链，为什么移动前会收到提醒？打开 `Launch.md` 就能看到“周五前订好场地。参考 [[Venue]]。”再看 `Community.md`，它又引用了 Launch。

## 先让 AI 解释分类依据

> 只读这个练习目录，列出 Inbox 里每篇笔记建议放入的 PARA 文件夹，摘录一句原文作为依据。逐篇列出谁引用它、目标位置是否已有同名文件、哪些目录你没有检查。等我确认再操作。

对照四篇笔记看答案。周五前订好场地有明确期限，属于项目。每月办活动是持续责任，属于领域。场地规格可反复查阅，属于资源。去年十一月已结束的活动可以归档。

## 三次预览，分开看双链和重名

在真实笔记库之外解压。先进入 `zh` 文件夹打开终端，保留隐藏的 `.lifeos` 目录。实测环境为 Node.js 24.11.0 和 LifeOS CLI 0.1.22，缺少 CLI 时可用 `npm install -g @life-os/cli@0.1.22` 安装。预览无需调用 AI。

```sh
lifeos onboard classify-plan file=.lifeos/classification-plans/demo.json vault=. --json
```

换到另外两个目录，分别执行同一条命令。

| 目录 | 预期检查结果 | ready 数量 |
|---|---|---|
| zh | Launch 和 Venue 各有一条 `unsafe-links` 提示 | 2 |
| zh-collision | 引用改成普通文字，目标已有 `3. Resources/Venue.md`，出现一条 `target-exists` | 3 |
| zh-plain | 引用为普通文字，目标无重名 | 4 |

**为什么有两篇 ready 也要先停下？** 它只表示这两篇通过了检查，整份计划还有冲突。链接提醒说明需要复核引用，不能据此断定移动后必然断链。后两组用普通文字是为了单独测试重名，自己的笔记请保留双链。

中英文六组预览前后，所有文件的内容都一致。练习计划已预填四个目标并标记确认，只测试文件检查，无法衡量 AI 分类准确率。不要把这份计划放进真实库。整理自己的笔记前，先备份，再用副本核对。

压缩包 SHA-256 `5aa0580bb7b39e87c91ba7ca09db2c349bb118699d8724e3bdc69f5d8d2838ef`
