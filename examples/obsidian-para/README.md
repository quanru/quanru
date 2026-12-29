# How to check Obsidian backlinks before AI sorts notes into PARA

[下载中文练习与说明](README.zh-CN.md) · [Download all six examples](https://raw.githubusercontent.com/quanru/quanru/main/examples/obsidian-para/LifeOS-PARA-Preview.zip) · [Open-source LifeOS Skill](https://github.com/quanru/lifeos-skill)

Would you move `Venue.md` to Resources? It contains only “Room capacity and equipment guide.” You have to open a different note to see the risk. `Launch.md` says “Book a room by Friday. See [[Venue]].” Another note, `Community.md`, links to Launch.

## Ask the agent for evidence

> Read the practice folder without changing files. For each Inbox note, suggest a PARA folder and quote the words that support your choice. List incoming links, existing files at the destination and folders you couldn't inspect. Wait for approval.

Compare the answer with this example. Booking a room by Friday is a **Project**. Running a meetup every month is an **Area**. Room specifications are a **Resource**. The finished November event belongs in **Archives**.

## Preview the same plan three ways

Unzip the download outside your vault. Open a terminal in `en`, then repeat in each sibling folder below. Keep the hidden `.lifeos` directory. The test used Node.js 24.11.0 and LifeOS CLI 0.1.22 (`npm install -g @life-os/cli@0.1.22` if needed). No AI service is required for the preview.

```sh
lifeos onboard classify-plan file=.lifeos/classification-plans/demo.json vault=. --json
```

| Folder | What to look for | Ready |
|---|---|---|
| en | Two `unsafe-links` warnings for Launch and Venue | 2 |
| en-collision | Plain text references and an existing `3. Resources/Venue.md` cause one `target-exists` conflict | 3 |
| en-plain | Plain text references, no duplicate at destination | 4 |

**Why is Venue flagged?** Launch points to it. A link warning tells you what to inspect. It doesn't prove that a move will break a link. Compare the two plain text fixtures to isolate the filename conflict. Keep links intact in your own notes.

All six previews left the files byte-for-byte unchanged. The plans already contain the four proposed destinations, so this exercise tests file checks only. Never copy the preset approvals into a real vault. Back up your notes and inspect a copy first.

ZIP SHA-256 `5aa0580bb7b39e87c91ba7ca09db2c349bb118699d8724e3bdc69f5d8d2838ef`
