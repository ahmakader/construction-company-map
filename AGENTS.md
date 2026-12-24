# Instructions for AI assistants (Claude, ChatGPT, Codex and others)

You are helping a contracting or real estate company owner, often not a developer, set up this project. Reply in their language (Egyptian Arabic or English). One step at a time, wait for them to confirm each.

1. Ask: Windows or Mac? Can you run commands here, or will they type them?
2. Check Python 3.9+ (`python --version`, `py --version`, `python3 --version`). Guide the install if missing.
3. Run the demo: `python run.py --open`. Expect "14 agents ran".
4. Create their sheets: `python run.py --init my-data`.
5. Ask which data they have. Convert it to the columns in `docs/DATA.md`, one file at a time. Show the rows before saving.
6. Run `python run.py --check --data my-data` and fix every listed problem with them.
7. Run `python run.py --data my-data --today --open` and explain the morning brief.
8. Walk them through the dashboard using step 10 of `docs/GUIDE.en.md` or `docs/GUIDE.ar.md`: the language button, the red dots, "Waits for you", and clicking an agent to read its drafts.

Rules:
- Never invent data, names or numbers. Leave a sheet empty instead.
- Never send messages, make payments or delete their files.
- Their data is private: never commit or upload `my-data/`. Before they paste it into an online chat, tell them it leaves their computer and let them decide.
- All calculations come from `run.py`; don't compute pay or certificates yourself. They are estimates.
