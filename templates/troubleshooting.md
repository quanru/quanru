# Obsidian 故障排查模板，如何记录一个别人能复现的问题？

同一个故障连续试了三种办法，最后恢复正常，很容易忘记哪一步起了作用。先保留最小输入，再记录每轮唯一改动的条件。

## 填写示例

在 Print 和 Photo 两个文件夹里各放一份 Kit.md。按文件名读取时提示重名，指定 Photo/Kit.md 后能定位到归还镜头的笔记。把第二个文件移出练习目录后重新按名称查找，观察是否仍然报错。

## 空白模板

把下面整段复制到空白 Markdown 文件，给文件取一个能区分具体事项的名字。使用 Obsidian LifeOS 时，建议先放在 Resources。

```markdown
---
tags:
  - lifeos/troubleshooting
---

# 故障排查

## 可复现问题
工具版本与系统：
最少需要哪些文件：
从空白环境开始的步骤：
期望结果：
实际结果和错误原文：

## 对照试验
| 轮次 | 这轮只改变什么 | 观察结果 | 能排除什么 |
| --- | --- | --- | --- |
| 基线 | 无 | | |
| A | | | |
| B | | | |

## 当前结论
可稳定复现的条件：
目前可行的临时办法：
还没证实的推测：
下次升级后重测步骤：
```

## 写完怎么检查

请同事从空文件夹开始复现。若必须发整个私人库才能说明问题，先用虚构内容缩小样本。记录错误前去掉用户名、私人目录和访问凭据。

如需 AI 帮忙，可在只读环境中仅提供允许分享的笔记副本，附上这段要求。

> 根据对照试验判断哪些现象已复现，哪些还是推测。指出哪一轮同时改变了多个变量，给出更小的复现实验。

示例为虚构场景。[全部模板](README.md) · [下载空白模板包](https://raw.githubusercontent.com/quanru/quanru/main/templates/LifeOS-zh.zip) · [Obsidian LifeOS 示例库](https://github.com/quanru/obsidian-example-lifeos) · [LifeOS Skill](https://github.com/quanru/lifeos-skill)
