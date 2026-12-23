@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul && (set PY=py) || (set PY=python)
if exist my-data\company.json (%PY% run.py --data my-data --today --open) else (%PY% run.py --open)
pause
