# Road Trip Stop Planner (Python 3.10+ Edition)
### Project #60: LocalImpact Challenge | Domain: Travel & Transport

A modular, zero-dependency **Python 3.10+ terminal & optional Tkinter application** for planning, arranging, validating, analyzing, and exporting multi-stop road trip itineraries with reliable local JSON/CSV persistence.

---

## 1. Quick Start (Terminal)

```bash
# 1. Navigate to the project directory
cd road_trip_stop_planner

# 2. (Optional) Create & activate a virtual environment
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

# 3. Launch the Interactive Terminal Application
python main.py

# 4. Run Automated Non-Interactive Demo
python main.py --demo

# 5. Launch Optional Tkinter GUI
python main.py --gui

# 6. Run Unit & Integration Tests
python -m unittest discover -s tests -v
```

---

## 2. Core & Stretch Features Implemented

### Core Features (Must-Have)
- **Interactive Terminal Interface (`planner/ui_cli.py`)**: Branded ANSI console, guided numbered menu, fixed-width tables with column separators, and pagination breaks (`[N]ext / [P]rev / [Q]uit`).
- **Defensive Input Validation (`planner/validation.py`)**: Centralized prompt wrappers (`prompt_validated`, `prompt_int_in_range`, `prompt_choice`), regex & range checks, control-character sanitization, and live pace warnings.
- **Core Business Logic Engine (`planner/engine.py`)**: Add/edit/delete stops, move to position, swap stops, reverse route, multi-field sorting, greedy progressive route optimization, and cumulative distance/time calculation.
- **Local Data Persistence (`planner/storage.py`)**: Atomic JSON persistence (`data/stops.json`) and CSV sync (`data/stops.csv`) with automatic `FileNotFoundError` and `JSONDecodeError` recovery (backs up corrupt files and restores a clean template).
- **Record Query & Search (`planner/engine.py`)**: Filter by keyword (name/notes), category, operational status, and min/max distance.
- **Executive Summary & Analytics (`planner/engine.py`, `planner/ui_cli.py`)**: Totals, averages, longest/shortest leg, fuel & CO2 estimates, ASCII bar charts, and optional Matplotlib chart export.

### Stretch Features (Good-to-Have)
- **Multi-Format Summary Export (`planner/exporter.py`)**: Exports GitHub-flavored Markdown (`.md`), plain-text audit logs (`.txt`), formula-injection-safe CSV (`.csv`), and JSON backups (`.json`).
- **Threshold Warning Indicators (`planner/engine.py`)**: Flags overdue deadlines (`planned_date < today` and not `Completed`), driver fatigue (`> 4.5 h`), speed anomalies (`> 115 km/h` or `< 15 km/h`), and long-haul endurance legs (`> 800 km`).
- **Bulk Dataset Import (`planner/storage.py`)**: Ingests legacy CSV/JSON files with schema validation and a **row-by-row PASS/REJECTED audit log** (testable immediately with `data/legacy_import_test.csv`).
- **Optional Tkinter GUI (`planner/ui_gui.py`)**: Lightweight desktop interface backed by the same `RoadTripEngine` and JSON persistence.

---

## 3. Project Structure
```
road_trip_stop_planner/
├── main.py                     # CLI / --demo / --gui entry point
├── README.md                   # Documentation & demo guide
├── requirements.txt            # Zero mandatory external dependencies
├── .gitignore                  # Python ignore rules
├── data/
│   ├── sample_data.csv         # 36 realistic entries (normal, boundary, overdue, anomaly)
│   ├── sample_data.json        # 36 realistic entries in JSON format
│   └── legacy_import_test.csv  # Mixed valid/invalid CSV for bulk import audit demo
├── exports/                    # Generated reports (.md, .txt, .csv, .json)
├── planner/
│   ├── __init__.py
│   ├── models.py               # Dataclasses: StopRecord, ThresholdWarning, TripSummary
│   ├── validation.py           # Defensive validators & looping prompt wrappers
│   ├── storage.py              # JSON/CSV persistence, corruption recovery, bulk import
│   ├── engine.py               # Sequencing, optimization, search, warnings, analytics
│   ├── exporter.py             # Markdown, Audit Log, CSV, JSON exporters
│   ├── ui_cli.py               # ANSI terminal menu & paginated fixed-width tables
│   └── ui_gui.py               # Optional Tkinter GUI
└── tests/
    ├── __init__.py
    └── test_planner.py         # Unittest suite for validation, recovery, engine, exports
```

---

## 4. 3-Minute Hackathon Demo Script
1. **Launch**: Run `python main.py` from the terminal — show the branded banner and automatic 36-stop sample initialization.
2. **Defensive Validation**: Choose `2` (Add a New Stop), enter a blank name or `-50` distance to show the validation loop catching errors, then enter a valid stop.
3. **Arrange & Optimize**: Choose `3` (Arrange / Reorder Stops), run option `5` (Auto-Optimize Progressive Route), then view the paginated table (`1`).
4. **Analytics & Warnings**: Run `6` (Executive Summary & ASCII Charts) and `7` (Threshold Warning Inspector) to show overdue, fatigue, speed, and endurance flags.
5. **Bulk Import Audit**: Run `8` and select `2` (`legacy_import_test.csv`) to display the row-by-row PASS/REJECTED audit log.
6. **Persistence Proof**: Exit (`0`), relaunch `python main.py`, and show your added stop and reordered sequence survived restart.
7. **Export**: Run `9` -> `1` to generate `.md`, `.txt`, `.csv`, and `.json` reports in `exports/`.
