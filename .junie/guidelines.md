# Skyline Tactics — JetBrains Junie / Air Engineering Guidelines

These guidelines govern all AI-assisted coding, refactoring, and test generation in the `skyline-tactics` monorepo.

## 1. Architecture Boundaries
- **Offline ETL (`backend/pipelines/`) vs. Online API (`backend/app/`)**: Never parse raw GRID JSON files inside FastAPI request handlers. All GRID telemetry must be parsed, coordinate-normalized, and indexed into SQLite/PostgreSQL offline via `backend/pipelines/ingest.py`.
- **Thin Routers, Fat Services**: Keep `backend/app/api/v1/` focused strictly on request validation and HTTP responses. Place clustering, gap detection, OP profiling, and counter-strat rules inside `backend/app/services/`.
- **Single Coordinate Contract (`0.0 – 1.0`)**: Every spatial coordinate exposed by the backend (`norm_x`, `norm_y`, `centroid_x`, `centroid_y`) must be normalized to `[0.0, 1.0]` using `data/calibration/maps.json`. The frontend multiplies normalized coordinates by the active minimap container dimensions.

## 2. Backend Conventions (Python 3.11+ / FastAPI)
- Use **Pydantic v2** schemas in `backend/app/schemas/` and **SQLAlchemy 2.0** typed models in `backend/app/models/`.
- Every tactical insight or cluster metric must include explicit sample size (`sample_rounds`) and confidence level (`High >= 15`, `Medium 7-14`, `Low < 7`).
- ML predictions (`backend/app/ml/predictor.py`) must return calibrated probability (`0.0-1.0`), alert tier (`LOW`, `MODERATE`, `HIGH`, `CRITICAL`), and top contributing feature drivers.
- AI Pre-Match Brief (`backend/app/services/brief_service.py`) must only synthesize from structured backend aggregates (never fabricate statistics) and provide a deterministic fallback if no LLM API key is configured.

## 3. Frontend Conventions (TypeScript / React / Vite / Tailwind)
- Maintain strict TypeScript interfaces in `frontend/src/types/` mirroring backend Pydantic schemas.
- Follow the **Dark Esports Broadcast / Tactical HUD** palette (`#0A0E17` canvas, `#111827` HUD panels, `#FF4655` OP/threat crimson, `#00E5FF` utility cyan, `#10B981` counter-play emerald, `#F59E0B` amber).
- Render minimap density via HTML5 Canvas and interactive overlays (clusters, sightlines, fallback arrows) via SVG.

## 4. Verification Before Finishing a Task
- Backend: run `pytest` inside `backend/` and verify endpoints via `backend/http/endpoints.http`.
- Frontend: run `npm run build` (TypeScript check + Vite bundle) inside `frontend/`.
- Never commit `.env` files, API keys, or raw private match dumps.
