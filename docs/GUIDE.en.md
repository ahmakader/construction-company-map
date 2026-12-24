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

## 5. Open the data page
Double-click `start-windows.bat` or `start-mac.command` (or run `python app.py`). Your browser opens a page. Keep the black window open while you use it. It runs only on your computer, and creates the `my-data` folder for you. The page is in Arabic.

![data page](img/data-page.jpg)

## 6. Add your data
1. **اسم الشركة**: your company name.
2. Pick a tab: المواقع (sites), العمال (workers), العربيات (trucks) first, then the rest. Attendance, progress and fuel must use the same names.
3. **+ صف جديد** adds a row. Or copy cells in Excel, paste them in **الصق من Excel**, and press **ضيف الصفوف دي**.
4. Press **حفظ** (save). Rows the agents cannot read are listed with the reason.

For a site location, copy the two numbers from Google Maps into the latitude box; they split on save. Start with only the sheets you have.

## 7. Run
Press **شغل الايجنتس** (run), then **افتح الداشبورد** (open dashboard). Do this every morning.

## 8. Other ways
- **Tell an AI:** in Claude Code or Codex, write what happened in plain words. It shows the rows and saves after your yes.
- **Excel:** open the `.csv` files in `my-data` and save as **CSV UTF-8**. Columns: [DATA.md](DATA.md).
- **Terminal:**
```bash
python run.py --add workers worker=Ali day_rate_egp=400 --data my-data
python run.py --check --data my-data
python run.py --data my-data --today --open
```
Each save keeps the previous file in `my-data/backup/`. Close the sheet in Excel before saving from the page.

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

Click any agent, warning or log line to see its details and drafts. **Copy** copies a draft; you send it yourself. **Replay run** plays the animation again. The dashboard does not update by itself: run step 7 again, then refresh the page.

## Problems
| You see | Do |
|---|---|
| `python is not recognized` | use `py`, or reinstall with "Add to PATH" |
| `No company.json` | run step 5 first |
| The data page does not load | keep the black window open; start the file again |
| `close ... in Excel` | close that sheet, press save again |
| Strange letters in Excel | save as **CSV UTF-8** |
| `rows skipped` | a name or value doesn't match; see the message |
| Mac blocks the start file | right-click → Open, or run `python3 run.py --open` |
