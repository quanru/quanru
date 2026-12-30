# Did my Markdown calendar copy a task? Did AI edit the wrong paragraph?

[中文](README.zh-CN.md) · [Download the practice folder](https://github.com/quanru/quanru/raw/refs/heads/main/examples/aino-markdown/aino-markdown.zip)

Two read-only checks for an Obsidian vault or plain Markdown folder. I build Aino. These fictional files illustrate possible outcomes, independent of any particular app. Unzip, open a terminal in the folder containing check.py and use Python 3.9 or newer. No packages, network access or AI account required.

## Move Thursday’s quote to Friday

One open task should survive. The file can change. The first command keeps the task in Thursday’s note, the second moves it to Friday’s, and the third leaves a copy behind.

```sh
python3 check.py calendar calendar/before calendar/updated
python3 check.py calendar calendar/before calendar/moved
python3 check.py calendar calendar/before calendar/duplicate
```

Expect **same file**, **different file**, then **multiple open matches**. Look at the filenames and line numbers. Q4170 is a different task and should never count.

To try this in [Aino’s task calendar](https://aino.md/aino-7-day-capture-schedule-review), open a copy of the before folder and schedule Q417 using the app. Save a baseline outside that folder. Move the task, save and compare the two folders. Check Friday’s date separately in the note. Thu and Fri here are plain labels.

The script counts unchecked Markdown list items with the exact whitespace-delimited word Q417 in UTF-8 .md files. Change the word with `--token`. It doesn't parse calendar dates, code fences or plugin databases. Zero open matches could mean completion, deletion or a changed marker. [See the line-by-line diff tutorial](https://dev.to/_7e6aad2e724239c05ce6f/did-my-markdown-calendar-move-a-task-or-copy-it-a-python-diff-for-obsidian-vaults-2jm4).

## Reject an AI edit, then check the accepted version

The first paragraph sets a budget of EUR 750. Ask for a shorter second paragraph. Reject the suggestion and save a copy. Repeat and accept the edit in a separate copy. [Check the model endpoint before using a real note](https://aino.md/local-markdown-ai-sovereignty).

```sh
python3 check.py reject edit/before.md edit/rejected.md
python3 check.py accept edit/before.md edit/accepted.md
python3 check.py accept edit/before.md edit/overreach.md
```

Rejection should leave identical bytes. Acceptance should change only the second paragraph. The third file changes the budget to 570. The check catches it even though the new sentence looks fine.

Use exactly two paragraphs separated by a blank line. Line endings matter. Read the revised text for accuracy yourself. Each block deliberately ends with a failed check. Exit codes are 0 for a match, 1 for an unexpected result and 2 for input errors.
