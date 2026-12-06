# India Airfare Price Index

A modular starter scaffold for collecting permitted airfare observations, validating and analysing them, and exposing an API for a dashboard.

## Current status
This repository is a **project scaffold**, not a completed airfare-data system. No live airline/aggregator scraping is enabled. Use official APIs, authorised feeds, or sources whose terms explicitly permit automated collection.

## Planned architecture
- `backend/`: FastAPI application and API routes
- `scraper/`: source adapters and collection orchestration
- `data_processing/`: validation, normalisation and deduplication
- `index_calculation/`: airfare index methodology and calculations
- `database/`: SQL schema and database access
- `frontend/`: React + Vite dashboard placeholder
- `tests/`: automated tests
- `docs/`: architecture and methodology notes

## Backend setup (Windows PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn backend.app.main:app --reload
```
Open `http://127.0.0.1:8000/` and `http://127.0.0.1:8000/docs`.

## Important methodology note
An airfare index needs a documented basket of routes, fare definitions, observation rules, route weights, base period and index formula. Do not present a simple average of a few fares as an official national index. Confirm the required methodology with your college/project supervisor and relevant official documentation.

## Git
```bash
git init
git add .
git commit -m "chore: initialize airfare index project scaffold"
```
