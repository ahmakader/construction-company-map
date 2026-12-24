# Construction Company Map | خريطة شركة المقاولات

**English** | [العربية](README.ar.md)

![hero](docs/img/hero-en.jpg)

14 small agents for contracting and real estate companies. They read your sheets, calculate, prepare drafts, and give you a company graph and a morning brief.
Plain Python 3.9+. No packages, no API keys. Demo data is fictional.

![how it works](docs/img/how-en.jpg)

## Try it in 2 minutes
1. Install [Python](https://www.python.org/downloads/) (on Windows, tick **Add python.exe to PATH**).
2. On this page: **Code → Download ZIP**, then unzip.
3. Double-click `start-windows.bat` (Windows) or `start-mac.command` (Mac).

Or in a terminal:
```bash
git clone https://github.com/ahmakader/construction-company-map
cd construction-company-map
python run.py --open        # Mac/Linux: python3   Windows: py
```

![ways to start](docs/img/start-en.jpg)

## Use it for your company
Double-click the start file (or run `python app.py`). A page opens in your browser: type your data or paste it from Excel, press **حفظ**, then **شغل الايجنتس**. It runs only on your computer.

![data page](docs/img/data-page.jpg)

**GPS:** paste a Google Maps link or the two numbers into the location box. [Step by step with screenshots](docs/GUIDE.en.md#61-add-a-site-and-its-location-gps).

Using Claude Code or Codex? Just tell it what happened ("Ali and Mahmoud worked 8 hours in Maadi today"); it records the rows after your yes. See [SETUP_WITH_AI.md](SETUP_WITH_AI.md).

Terminal instead:
```bash
python run.py --init my-data            # creates empty sheets
python run.py --check --data my-data    # after filling them
python run.py --data my-data --today --open
```
Full steps: **[docs/GUIDE.en.md](docs/GUIDE.en.md)** · Columns: **[docs/DATA.md](docs/DATA.md)** · Let an AI help: **[SETUP_WITH_AI.md](SETUP_WITH_AI.md)**

## The agents
![departments](docs/img/departments-en.jpg)

| Department | Agent | What it does |
|---|---|---|
| Sales | `lead-scorer` | scores every lead 0-100 |
| | `reply-drafter` | drafts first replies |
| | `visit-booker` | proposes visit times, flags unit requests |
| | `followup-writer` | follows up quotes with no contact for 4+ days |
| Sites | `gps-attendance` | checks clock-in distance from the site |
| | `truck-checker` | truck checks and license dates |
| | `progress-logger` | daily site log |
| Accounts | `payroll-prep` | weekly pay from verified hours |
| | `mustakhlas-builder` | payment certificate from approved quantities |
| | `installment-reminder` | due and overdue installments |
| Control | `budget-watcher` | used quantity vs BOQ |
| | `fuel-watcher` | fuel use jumps |
| | `stock-watcher` | materials running out |
| | `morning-brief` | all alerts on one page |

## Dashboard
Agent map, department cards, waiting decisions, agent log and drafts. Click any agent. Switch between Arabic and English.

![dashboard](docs/img/dashboard.jpg)

How to read it: [step 10 of the guide](docs/GUIDE.en.md#10-read-the-dashboard).

## Good to know
- Nothing is sent or paid. Drafts are saved as files for you to review.
- Your data goes in `my-data/`, which git ignores. Never upload it to a public repo.
- The agents are rules written in Python, not AI. The optional Claude Code agents in `.claude/agents` explain results and polish drafts.
- No live WhatsApp or GPS connection: you provide the sheets.
- Pay and certificate figures are estimates (no tax, insurance or advances). Ask your accountant.
- The certificate handles one project: the first row of `previous_payments.csv`.
- Agent messages are in Egyptian Arabic.
- The Claude Code agents and the Neo4j import file have not been tested yet.

MIT license.
