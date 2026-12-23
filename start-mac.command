#!/bin/sh
cd "$(dirname "$0")"
if [ -f my-data/company.json ]; then python3 run.py --data my-data --today --open; else python3 run.py --open; fi
