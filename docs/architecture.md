# Architecture

1. Approved airline/aggregator APIs or authorised feeds provide observations.
2. Source adapters in `scraper/` retrieve data within source terms.
3. `data_processing/` validates, normalises and deduplicates observations.
4. `database/` persists observations and metadata.
5. `index_calculation/` applies the approved statistical methodology.
6. `backend/` exposes results through API endpoints.
7. `frontend/` visualises route and index trends.

Do not bypass CAPTCHAs, access controls, rate limits or anti-bot protections.
