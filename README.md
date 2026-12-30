# Smart Study & Expense Tracker (Task 1)

Task 1 kosam build chesina modular Python CLI app. Study sessions and expenses ni `data/logs.json` lo store chesi, basic validation and NumPy/Pandas summary istundi.

## Tech Stack & Why I Used It
- Python 3 (`argparse`, `dataclasses`, `pathlib`) for CLI and models
- OOP (`StudyLog`, `JsonStorage`, `TrackerService`) to separate logic into files
- Collections (`list`, `dict`, `set`, `tuple`) for logs and unique topics
- JSON (`data/logs.json`) for saving entries
- NumPy & Pandas for totals, averages, and table-based summary
- `try/except` & `ValueError` for bad inputs and corrupt JSON
- Git & GitHub for tracking changes

## Resources I Referred To
- Python docs (`argparse`, `dataclasses`, `json`)
- NumPy & Pandas docs for basic aggregations
- Voidmain Technologies Task 1 guidelines

## Folder Layout
```text
ai-study-tracker/
├── main.py
├── requirements.txt
├── README.md
├── data/logs.json
├── output/output.txt
└── tracker/
    ├── __init__.py
    ├── models.py
    ├── storage.py
    ├── analytics.py
    └── service.py
    
```

## Task-1 Commands:
```bash
python main.py add --topic "Python OOP" --hours 1.5 --cost 0
python main.py list
python main.py summary 
```
