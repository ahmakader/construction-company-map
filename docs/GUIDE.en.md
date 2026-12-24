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
Double-click `start-windows.bat` or `start-mac.command` (or run `python app.py`). Your browser opens a page. Keep the black window open while you use it. It runs only on your computer and creates the `my-data` folder. The page is in Arabic.

1. **اسم الشركة**: type your company name.
2. The tabs are your sheets: المواقع (sites), العمال (workers), الحضور (attendance), العربيات (trucks), البنزين (fuel), العملاء الجداد (leads), يومية الموقع (site log), المقايسة (BOQ), المستخلصات اللي فاتت (past certificates), الاقساط (installments), المخزن (stock).

![empty data page](img/step-1-open.jpg)

## 6. Add your data
Start with sites and workers. Attendance must use the same names.

### 6.1 Add a site and its location (GPS)
1. Get the location from Google Maps:
   - **Computer:** right-click the site on the map, then click the two numbers at the top of the menu to copy them.
   - **Phone:** press and hold on the site until a pin drops, then copy the two numbers (in the search box or the pin details).
2. Press **+ صف جديد** (new row). Paste into **خط العرض (lat)**. Both numbers or a full Google Maps link work. Leave **lon** empty.
3. Press **حفظ** (save).

![paste the location](img/step-2-location.jpg)

The page splits it into the two boxes:

![location split](img/step-3-saved.jpg)

A short `maps.app.goo.gl` link holds no numbers: open it first and copy the numbers.

### 6.2 Paste many rows from Excel
Copy the cells in Excel, in the column order written above the box. Paste into **الصق من Excel**, then press **ضيف الصفوف دي** (add these rows).

![paste from Excel](img/step-4-paste.jpg)

Check the rows and press **حفظ**. Rows the agents cannot read are listed with the reason.

![saved workers](img/step-5-workers.jpg)

### 6.3 Daily attendance with GPS
1. The worker stands on the site and sends his **current location** on WhatsApp.
2. Open it in Google Maps and copy the two numbers or the link.
3. In **الحضور** add a row: date, worker, site, paste the location, hours. Press **حفظ**.

![attendance with location](img/step-6-attendance.jpg)

The GPS agent flags anyone farther than 200 m from the site (change `gps_radius_m` in `my-data/company.json`). With no location the hours still count for pay and are flagged for you to check. A sent location helps you check, but it is not proof.

## 7. Run
1. Press **شغل الايجنتس** (run the agents).
2. Press **افتح الداشبورد** (open the dashboard). Do this every morning.

![run](img/step-7-run.jpg)

![your dashboard](img/step-8-dashboard.jpg)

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

### Other ways to add data
Tell Claude Code or Codex what happened in plain words (it saves after your yes), edit the `.csv` files in Excel and save as **CSV UTF-8** ([DATA.md](DATA.md)), or use the terminal: `python run.py --add workers worker=Ali day_rate_egp=400 --data my-data`. Each save keeps the old file in `my-data/backup/`.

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
