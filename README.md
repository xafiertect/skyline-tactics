# Skyline Tactics

**VALORANT Pre-Match Tactical Intelligence & Counter-Strat Platform** built on official **GRID Esports** match data and powered by the **JetBrains** developer ecosystem.

Skyline Tactics transforms raw VALORANT match telemetry into actionable behavioral tendencies and counter-play recommendations in seconds—replacing hours of manual VOD review and spreadsheet tracking for esports coaches, analysts, and IGLs.

## Core Modules

1. **Utility Placement & Ability Analysis Engine (Blueprint A)**
   - Interactive 2D Minimap Heatmap & spatial clustering (`K-Means` / `DBSCAN`) by agent, map, side, round phase, and buy type.
   - Utility timing distribution & multi-ability execute sequence detection.
   - Utility efficiency / impact scoring (flash conversion, sentinel hold rate, area denial).
   - **Gap & Rotation Vulnerability Detector**: automatically flags predictable setups (e.g., `≥ 65%` buy-round consistency) and surfaces flank/counter windows.

2. **Operator Tendency & Sniper Profiler (Blueprint B)**
   - Primary AWPer economy triggers, including **Glass Cannon** detection.
   - 0–20s **First-Contact & Sightline Heatmap** with opening duel (`FK/FD`) risk ratings.
   - **Post-Shot Repositioning** fallback vectors with angle-specific counter-utility recommendations.
   - **Predictive OP Alert**: `scikit-learn` probability model with interactive economy/score simulator.

3. **AI Coaching Layer — Auto Pre-Match Brief (Module C)**
   - Evidence-grounded tactical counter-strat synthesis from aggregated GRID analytics.
   - Clickable citation badges synced to the 2D minimap and one-click **PDF export**.

## Documentation

- Read the full Product Requirements Document: **[PRD.md](./PRD.md)**

## Planned Tech Stack & JetBrains Workflow

- **Backend & ML (PyCharm + DataGrip)**: Python, FastAPI, Pandas, Scikit-learn, SQLAlchemy (SQLite / PostgreSQL)
- **Frontend Tactical HUD (WebStorm)**: React, TypeScript, Vite, Tailwind CSS, HTML5 Canvas / Konva / SVG
- **AI-Assisted Engineering**: JetBrains Junie / Air
