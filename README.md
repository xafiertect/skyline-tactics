# Skyline Tactics

> **VALORANT Pre-Match Tactical Intelligence & Counter-Strat Platform**
> Mengubah data mentah pertandingan **GRID Esports** menjadi *behavioral tendencies*, analisis *utility* & *Operator*, serta rekomendasi *counter-play* siap pakai dalam hitungan detik sebelum match dimulai.

[![PRD](https://img.shields.io/badge/Docs-PRD.md-00E5FF?style=flat-square)](./PRD.md)
[![Backend](https://img.shields.io/badge/Backend-Python%203.11%2B%20%7C%20FastAPI-10B981?style=flat-square)](#tech-stack--rationale)
[![Frontend](https://img.shields.io/badge/Frontend-TypeScript%20%7C%20React%20%7C%20Vite-FF4655?style=flat-square)](#tech-stack--rationale)
[![JetBrains](https://img.shields.io/badge/Ecosystem-PyCharm%20%7C%20DataGrip%20%7C%20WebStorm%20%7C%20Junie-F59E0B?style=flat-square)](#jetbrains-ecosystem-workflow)

---

## Core Modules

1. **Module A — Utility Placement & Ability Analysis Engine**
   - **Interactive 2D Map Heatmap** & spatial clustering (`DBSCAN` / `K-Means`) per agent, map, side, round phase, dan buy type.
   - **Utility Timing & Sequencing**: distribusi waktu pemakaian utility (`0–100s`) dan deteksi kombinasi execute (`≤ 5s`).
   - **Utility Efficiency / Impact Score**: konversi flash ke kill/assist, *sentinel hold rate*, dan *zone denial impact*.
   - **Gap & Rotation Vulnerability Detector**: deteksi otomatis setup berulang (`≥ 65%` pada buy rounds) lengkap dengan jalur flank dan timing *counter-play*.

2. **Module B — Operator Tendency & Sniper Profiler**
   - **OP Economy Trigger**: analisis ronde & ambang batas ekonomi pembelian Operator, termasuk deteksi **Glass Cannon**.
   - **First-Contact & Sightline Heatmap (0–20s)**: pemetaan sudut *opening duel* beserta rasio `FK/FD`.
   - **Post-Shot Repositioning & Counter-Strat**: pelacakan vektor *fallback* (`3–10s` pasca tembakan) dan rekomendasi counter-utility.
   - **Predictive OP Alert (ML)**: model klasifikasi probabilitas Operator (`0–100%`) dengan simulator ekonomi interaktif & *top feature drivers*.

3. **Module C — AI Coaching Layer ("Auto Pre-Match Brief")**
   - Sintesis *counter-strat* ter-grounding dari JSON agregasi backend (tanpa halusinasi + fallback deterministik).
   - *Citation badges* yang terhubung langsung ke minimap 2D + **One-Click PDF Export**.

> Baca spesifikasi lengkap produk, metrik, ERD, dan storyboard demo 3 menit di **[PRD.md](./PRD.md)**.

---

## Tech Stack & Rationale

| Layer | Teknologi | Alasan Teknis |
| :--- | :--- | :--- |
| **Backend & ETL** | **Python 3.11+**, **FastAPI**, **Pydantic v2**, `uv` | Cepat untuk parsing JSON GRID bersarang, validasi skema ketat, dan auto-OpenAPI docs (`/docs`). |
| **Analytics & ML** | **Pandas**, **NumPy**, **Scikit-learn**, `joblib` | Clustering spasial (`DBSCAN`/`KMeans`) & model *Predictive OP Alert* dengan latency inference `< 50ms`. |
| **Database** | **SQLite** (dev/demo) + **SQLAlchemy 2.0** (siap **PostgreSQL**) | Zero-setup & stabil untuk live demo, tetap menggunakan SQL terindeks dan kompatibel penuh dengan **DataGrip**. |
| **Frontend HUD** | **TypeScript**, **React 18**, **Vite**, **Tailwind CSS** | Type-safety penuh untuk kontrak koordinat/filter + estetika *dark-mode esports broadcast HUD*. |
| **2D Minimap** | **Hybrid HTML5 Canvas + SVG Overlay** | **Canvas** untuk *density heatmap* halus; **SVG** untuk klaster, *OP sightlines*, panah *fallback*, dan interaksi klik. |
| **State & Chart** | **TanStack Query**, **Zustand**, **Recharts** | Caching filter instan (`< 200ms`), state highlight minimap ringan, dan chart timeline *dark-mode*. |

---

## Technical Architecture & Folder Structure

```text
skyline-tactics/
├── .junie/
│   └── guidelines.md               # Standar arsitektur untuk JetBrains Junie / Air
├── PRD.md                          # Product Requirements Document lengkap
├── README.md
├── data/
│   ├── calibration/maps.json       # Kalibrasi koordinat dunia GRID -> UV [0.0, 1.0] & callouts
│   └── raw/                        # Folder input JSON/JSONL GRID (gitignored)
├── sql/
│   ├── schema.sql                  # DDL relasional terindeks (SQLite & PostgreSQL)
│   └── queries.sql                 # Referensi query analitik untuk DataGrip
├── backend/                        # Workspace PyCharm (Python + FastAPI)
│   ├── pyproject.toml
│   ├── .env.example
│   ├── app/
│   │   ├── main.py                 # FastAPI entrypoint, CORS, /health
│   │   ├── core/                   # Settings (config.py) & SQLAlchemy setup (database.py)
│   │   ├── schemas/                # Pydantic v2 DTOs (tactical.py)
│   │   ├── api/v1/                 # Thin REST routers (/meta, /utility, /operator, /brief)
│   │   ├── services/               # Business logic (utility, operator, brief_service.py)
│   │   └── ml/                     # Predictive OP Alert inference & training (predictor.py)
│   ├── pipelines/
│   │   └── map_coords.py           # MapCalibrationRegistry: world (X,Y) -> normalized UV + callout
│   ├── http/
│   │   └── endpoints.http          # API verification suite untuk PyCharm HTTP Client
│   └── tests/
│       └── test_map_coords.py      # Unit tests kalibrasi koordinat & callout
└── frontend/                       # Workspace WebStorm (React + TypeScript + Vite)
    ├── package.json
    ├── tailwind.config.ts          # Dark Tactical HUD design tokens
    ├── vite.config.ts              # Dev proxy /api -> http://localhost:8000
    └── src/
        ├── types/tactical.ts       # TypeScript contracts (mirror backend schemas)
        └── pages/DashboardPage.tsx # Dark Tactical HUD shell
```

### 4 Prinsip Desain Teknis Utama
1. **Offline ETL vs. Online API**: Parsing raw JSON GRID dilakukan offline (`backend/pipelines/`) lalu diindeks ke SQLite/PostgreSQL agar endpoint dashboard merespons `< 200ms`.
2. **Pre-trained ML Artifacts**: Model *Predictive OP Alert* dilatih secara offline (`joblib`) dan dimuat sekali saat startup FastAPI sehingga slider simulasi berjalan real-time.
3. **Single Normalized Coordinate Contract (`0.0 – 1.0`)**: Seluruh koordinat API selalu dinormalisasi menggunakan `data/calibration/maps.json`; frontend cukup mengalikannya dengan dimensi kontainer minimap aktif.
4. **Zero-Failure Demo Safety**: Database lokal terindeks + *deterministic fallback* pada *Auto Pre-Match Brief* menjamin aplikasi tetap stabil tanpa ketergantungan API eksternal saat demo.

---

## Quick Start

### 1. Backend (PyCharm / Terminal)
```bash
cd backend
cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# Jalankan FastAPI dev server (http://localhost:8000/docs)
uvicorn app.main:app --reload --port 8000
```

### 2. Verifikasi Unit Test & API
```bash
# Dari folder backend/
python3 -m unittest discover -s tests
```
Atau jalankan request langsung dari `backend/http/endpoints.http` menggunakan **PyCharm HTTP Client**.

### 3. Database (DataGrip)
1. Buat SQLite database di `data/skyline.db` (atau arahkan ke instance PostgreSQL).
2. Eksekusi `sql/schema.sql` untuk membentuk seluruh tabel & index.
3. Gunakan `sql/queries.sql` untuk verifikasi pola *Sentinel Gap* dan *OP Economy*.

### 4. Frontend Tactical HUD (WebStorm / Terminal)
```bash
cd frontend
npm install
npm run dev
```
Buka `http://localhost:5173` — proxy Vite otomatis meneruskan `/api/*` ke backend FastAPI (`http://localhost:8000`).

---

## JetBrains Ecosystem Workflow
- **PyCharm**: Backend FastAPI, ML pipeline, Python debugger, dan `backend/http/endpoints.http`.
- **DataGrip**: Inspeksi skema `sql/schema.sql`, pembuatan ER Diagram, dan tuning query di `sql/queries.sql`.
- **WebStorm**: Pengembangan Tactical HUD React/TypeScript + Tailwind IntelliSense.
- **Junie / Air**: Mengikuti aturan arsitektur proyek di [`.junie/guidelines.md`](./.junie/guidelines.md) untuk parsing GRID, pembuatan unit test, dan refactoring.
