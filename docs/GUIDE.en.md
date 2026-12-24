# Step-by-step guide

[العربية](GUIDE.ar.md) · [Home](../README.md)

## 1. Install Python (once)
Download from [python.org](https://www.python.org/downloads/). On Windows tick **Add python.exe to PATH** on the first screen.

## 2. Get the project
**Code → Download ZIP** on GitHub, then unzip it somewhere private, for example `Documents`.

## 3. Open a terminal in the folder
- Windows: open the folder, type `cmd` in the address bar, press Enter. Use `py` instead of `python` if needed.
- Mac: right-click the folder → New Terminal at Folder. Use `python3`.

## 4. Run the demo
```bash
python run.py --open
```
You should see `14 agents ran` and the dashboard opens in your browser.

## 5. Create your sheets
```bash
python run.py --init my-data
```

## 6. Fill them
1. Edit `my-data/company.json` (open with Notepad / TextEdit): your company name.
2. Open each `.csv` in Excel and add your rows under the headings. Don't rename the headings.
3. Fill in this order: `sites`, `workers`, `trucks`, then the rest. Attendance, progress and fuel must use the same names.
4. Save with **File → Save As → CSV UTF-8**.

Columns and examples: [DATA.md](DATA.md). Start with only the sheets you have; empty ones give zero results.

## 7. Check
```bash
python run.py --check --data my-data
```
Fix any line it lists (file and row number), then check again.

## 8. Run every morning
```bash
python run.py --data my-data --today --open
```
Or double-click the start file: once `my-data` exists it uses your data and today's date.

## 9. Use the results
| File | What it is |
|---|---|
| `my-data/out/dashboard.html` | dashboard and company graph |
| `my-data/out/outbox/morning-brief.md` | today's alerts |
| `my-data/out/outbox/reply-drafter.md` | replies to review, then send yourself |
| `my-data/out/graph.cypher` | optional Neo4j import (not tested yet) |

## 10. Read the dashboard
It opens in Arabic. The top button switches to English and the browser remembers it.

![dashboard](img/dashboard.jpg)

| Part | What you see |
|---|---|
| Inputs | each sheet it read and its row count. A zero means that sheet is empty |
| Department cards | the 14 agents and their numbers. Green dot: done. Red dot: needs you |
| Agent map | each agent and the records it reads. Red points are warnings |
| Data network | sites, people, trucks and files and how they connect |
| Last run | the main numbers |
| Waits for you | warnings that need your decision |
| Agent log | one line per agent |

Click any agent, warning or log line to see its details and drafts. **Copy** copies a draft; you send it yourself. **Replay run** plays the animation again. The dashboard does not update by itself: run step 8 again, then refresh the page.

## Problems
| You see | Do |
|---|---|
| `python is not recognized` | use `py`, or reinstall with "Add to PATH" |
| `No company.json` | run step 5 first |
| Strange letters in Excel | save as **CSV UTF-8** |
| `rows skipped` | a name or value doesn't match; see the message |
| Mac blocks the start file | right-click → Open, or run `python3 run.py --open` |
