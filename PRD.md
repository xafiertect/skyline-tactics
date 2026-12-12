# Product Requirements Document (PRD): Skyline Tactics

> **VALORANT Pre-Match Tactical Intelligence & Counter-Strat Engine**
> Mengubah data mentah pertandingan GRID menjadi *behavioral tendencies*, analisis *utility* & *Operator*, serta rekomendasi *counter-play* siap pakai dalam hitungan detik sebelum pertandingan dimulai.

---

## 1. Document Control

| Field | Detail |
| :--- | :--- |
| **Product Name** | **Skyline Tactics** |
| **Document Version** | `1.0.0` |
| **Status** | Approved for Implementation (Hackathon & MVP Baseline) |
| **Repository** | `https://github.com/xafiertect/skyline-tactics` |
| **Target Game & Data Source** | VALORANT — GRID Esports Official Data (Series State & Event Feeds) |
| **Core Ecosystem** | JetBrains (PyCharm, DataGrip, WebStorm, Junie / Air) |

---

## 2. Executive Summary & Problem Statement

### 2.1 Masalah Nyata (*The Pain Point*)
Dalam ekosistem esports VALORANT kompetitif, *Head Coach*, *Assistant Coach*, dan *Data Analyst* menghabiskan **belasan jam setiap minggu** hanya untuk menonton ulang VOD (*Video on Demand*) dan mencatat pola permainan lawan secara manual di spreadsheet—mulai dari titik lemparan smoke default, kebiasaan setup Sentinel, hingga kapan dan di sudut mana pemain primary *Operator (OP)* lawan mengambil *opening duel*.

Platform statistik publik seperti **VLR.gg** atau **Rib.gg** sangat baik untuk statistik agregat pasif (*K/D, ACS, ADR, KAST, Win Rate*), tetapi **tidak menjawab pertanyaan taktis paling krusial sebelum match**:
- *"Di titik mana Cypher lawan memasang tripwire pada 80% ronde buy, dan celah rotasi apa yang terbuka?"*
- *"Kapan tim lawan mulai mengeksekusi kombinasi utility site-hit, dan seberapa sering flash mereka benar-benar menghasilkan kill?"*
- *"Di kondisi ekonomi dan ronde ke berapa primary AWPer lawan paling mungkin membeli Operator (termasuk glass cannon), di sudut mana ia pertama kali peek, dan ke mana ia fallback setelah menembak?"*

### 2.2 Solusi (*Product Vision*)
**Skyline Tactics** adalah platform *Pre-Match Tactical Intelligence* berbasis data GRID yang menyatukan dua mesin analisis inti ke dalam satu antarmuka *esports broadcast / tactical HUD* gelap (*dark mode*):

1. **Module A — Utility Placement & Ability Analysis Engine**: Pemetaan koordinat 2D minimap, *sequencing & timing* utility, skor efektivitas (*impact score*), dan deteksi otomatis celah rotasi (*Gap & Rotation Vulnerability Detector*).
2. **Module B — Operator Tendency & Sniper Profiler**: Analisis pemicu ekonomi pembelian *Operator* (termasuk *glass cannon*), heatmap *first-contact & sightline* 20 detik pertama, jalur *post-shot repositioning*, serta **Predictive OP Alert** berbasis *Machine Learning*.
3. **Module C — AI Coaching Layer ("Auto Pre-Match Brief")**: Sintesis otomatis seluruh insight berbasis data terverifikasi menjadi bullet points *counter-strat* yang bisa diekspor langsung ke **PDF** dalam satu klik.

### 2.3 Nilai Pembeda (*Potential Impact & Quality of Idea*)

| Dimensi | Platform Statistik Standar (VLR.gg / Rib.gg) | Skyline Tactics |
| :--- | :--- | :--- |
| **Fokus Utama** | Statistik historis agregat (K/D, ACS, Win Rate) | Pola perilaku spasial-temporal (*tendencies*) & *counter-play* |
| **Analisis Utility** | Tidak ada / sangat terbatas | Interactive 2D Heatmap, Timing Sequencing, Impact Score & Gap Detector |
| **Analisis Operator** | Total kill dengan Operator | Economy Trigger, Glass Cannon Detection, Sightlines, Fallback Flow & ML OP Alert |
| **Output untuk Coach** | Tabel angka mentah | Tactical HUD interaktif + Auto Pre-Match Brief (PDF) dengan sitasi data |
| **Waktu Persiapan** | 6–15 jam review VOD manual | **< 10 detik** untuk menghasilkan paket scouting pre-match per map |

---

## 3. Target Users & Personas

### 3.1 Head Coach / Strategic Coach
- **Kebutuhan**: Membutuhkan ringkasan cepat 30–60 menit sebelum map veto dan pertandingan dimulai untuk menyusun *anti-strat* tanpa harus menggali tabel data mentah.
- **Fitur Kunci**: *Auto Pre-Match Brief* (PDF export), *Gap & Rotation Vulnerability Alerts*, *Counter-Utility Recommendations*.

### 3.2 Esports Data Analyst
- **Kebutuhan**: Membutuhkan eksplorasi mendalam dengan filter multi-dimensi (tim, map, side, agent, fase ronde, tipe ekonomi) dan transparansi ukuran sampel (`N rounds`) agar insight dapat dipertanggungjawabkan secara statistik.
- **Fitur Kunci**: *Interactive 2D Minimap Heatmap*, *K-Means/DBSCAN Cluster Inspector*, *Utility Sequencing Timeline*, *OP Economy & Sightline Breakdown*.

### 3.3 In-Game Leader (IGL)
- **Kebutuhan**: Membutuhkan *visual cues* cepat dan jelas mengenai ancaman paling mematikan di ronde tertentu—khususnya kapan harus mewaspadai *Operator* lawan dan utility apa yang harus disiapkan untuk *clear angle* atau *deny fallback*.
- **Fitur Kunci**: *Predictive OP Alert Simulator*, *First-Contact Sightline Overlay*, *Post-Shot Fallback Vectors*.

---

## 4. Product Scope & Prioritization (MoSCoW)

Untuk menjamin kualitas eksekusi tinggi sekaligus memenangkan kriteria juri (Implementasi Teknis, Dampak, Kualitas Ide, Desain, Presentasi), ruang lingkup dibagi ke dalam prioritas ketat:

| Priority | Scope / Deliverable |
| :--- | :--- |
| **P0 (Must-Have / Core MVP)** | • ETL pipeline pemrosesan data GRID (JSON/Series State -> SQLite/PostgreSQL)<br>• Global Tactical Filter Bar (Team, Map, Side, Agent/Player, Round Phase, Buy Type)<br>• **Blueprint A**: 2D Minimap Utility Heatmap, Timing Distribution, Utility Impact Score, dan Rule-based Gap/Vulnerability Detector<br>• **Blueprint B**: Primary OP Economy Trigger (termasuk Glass Cannon), 0–20s First-Contact & Sightline Heatmap, Post-Shot Repositioning Vectors, dan ML **Predictive OP Alert**<br>• Dark-mode Tactical HUD UI (React + Vite + Tailwind + Canvas/SVG/Konva)<br>• Bukti mendalam ekosistem JetBrains (`.idea/`, `.junie/` atau `.air/`) |
| **P1 (Should-Have / High-Impact Differentiator)** | • **Module C**: AI Coaching Layer (*Auto Pre-Match Brief*) ter-grounding pada JSON agregasi backend<br>• One-click **Export to PDF** untuk Pre-Match Brief lengkap dengan snapshot taktis<br>• Evidence Click-to-Highlight (klik kartu counter-strat -> sorot cluster terkait di minimap) |
| **P2 (Could-Have / Post-Hackathon)** | • Perbandingan multi-tim (*Head-to-Head Map Veto Matrix*)<br>• Live scrim VOD timestamp deep-linking<br>• Integrasi Discord Webhook untuk push Pre-Match Brief otomatis |
| **Won't-Have (Out of Scope v1)** | • Video streaming/VOD player bawaan<br>• Real-time in-match overlay (melanggar aturan integritas turnamen kompetitif)<br>• Multi-game expansion (CS2/LoL) di luar VALORANT pada rilis v1 |

---

## 5. Detailed Functional Requirements

### 5.1 Global Tactical Context & Filter Bar (`FR-G`)

- **FR-G1 — Multi-Dimensional Filtering**: Pengguna dapat memfilter seluruh visualisasi dan metrik secara sinkron berdasarkan:
  - `Opponent Team` (wajib)
  - `Map` (misal: Ascent, Bind, Haven, Lotus, Split, Sunset, Pearl, Abyss)
  - `Side`: `All` | `Attack` | `Defense`
  - `Agent / Player`: Single atau multi-select
  - `Round Phase`: `Early (0–20s)` | `Mid (20–60s)` | `Late / Execute (60s+)` | `Post-Plant`
  - `Buy Type`: `Pistol` | `Eco` | `Half-Buy` | `Full Buy` | `Bonus`
- **FR-G2 — Sample Size & Confidence Indicator**: Setiap panel analitik wajib menampilkan jumlah ronde yang dianalisis (misal: `n = 24 rounds across 3 matches`) serta lencana tingkat kepercayaan (`High ≥ 15`, `Medium 7–14`, `Low < 7`) untuk mencegah kesimpulan bias dari sampel kecil.

---

### 5.2 Module A: Utility Placement & Ability Analysis Engine (`FR-A`)

#### FR-A1: Interactive 2D Map Heatmap & Spatial Clustering
- Merender minimap VALORANT beresolusi tinggi dengan konversi koordinat dunia GRID `(game_x, game_y)` ke koordinat kanvas `(canvas_x, canvas_y)` secara akurat per map.
- Mendukung kategori ability: **Smoke / Vision Blocker**, **Flash / Blind**, **Recon / Info**, **Molly / Area Denial**, dan **Sentinel Setup (Tripwire, Turret, Alarmbot, Cypher Cam)**.
- Menyediakan 3 mode visualisasi layer yang dapat di-toggle:
  1. **Density Heatmap** (KDE / Gaussian blur overlay) untuk melihat konsentrasi zona utility.
  2. **Cluster Centroids** (hasil `K-Means` / `DBSCAN`) dengan label persentase frekuensi per zona/callout (misal: `A-Main · 78%`).
  3. **Cast-to-Impact Vectors** (garis berarah dari posisi agent melempar menuju titik jatuh/efek, jika koordinat target tersedia pada event GRID).

#### FR-A2: Utility Timing & Sequencing Analyzer
- Menampilkan kurva distribusi waktu (*round clock* 0–100 detik) untuk setiap ability agar coach tahu kapan musuh memakai utility:
  - *Early Default* (0–20s), *Mid-Round Reclear/Info* (20–55s), *Site Execute*, atau *Post-Plant Stall*.
- **Sequence Detection**: Mendeteksi rangkaian 2–3 ability yang dilempar berdekatan dalam jendela waktu `≤ 5 detik` pada zona yang sama (contoh: `Sova Recon Bolt (t=14s) → Omen Paranoia (t=16s) → Jett Cloudburst (t=18s)`), lalu menampilkannya sebagai *"Signature Execute Combo"*.

#### FR-A3: Utility Efficiency / Impact Score
Menghitung skor dampak terukur (skala `0–100`) per jenis utility dan per agent:
- **Flash Conversion Rate**: `%` lemparan flash yang diikuti oleh *kill* atau *assist* tim dalam jendela waktu `≤ 4 detik` di radius/zona terkait.
- **Sentinel Hold Rate**: `%` ronde di mana site/lane yang dijaga setup Sentinel (Cypher/Killjoy/Vyse/Deadlock) gagal ditembus musuh atau memaksa *delay* penetrasi `≥ 25 detik`.
- **Zone/Smoke Denial Efficiency**: Persentase ronde di mana smoke/molly berhasil menghambat plant, memaksa rotasi, atau bertepatan dengan eliminasi lawan di area efek.

#### FR-A4: Gap & Rotation Vulnerability Detector *(Signature Insight)*
- Mesin deteksi pola otomatis yang menganalisis konsistensi penempatan utility pada ronde standar (`Buy Type = Full Buy / Half-Buy`):
  - **Trigger Rule**: Jika suatu setup/utility tertentu (misal Sentinel trap atau default smoke) ditempatkan pada klaster/callout yang sama pada **`≥ 65%` ronde** dengan minimal **`N ≥ 5` ronde**, sistem secara otomatis mengidentifikasi:
    1. **Predictable Habit** (kebiasaan yang dapat dieksploitasi).
    2. **Uncovered Zone / Rotation Gap** (jalur flank atau site yang secara konsisten ditinggalkan tanpa utility coverage pada jendela waktu tertentu).
    3. **Actionable Counter-Play Recommendation** (contoh: *"Cypher memasang Tripwire di A-Main pada 82% ronde Full Buy (14/17 ronde). Mid-Link tidak memiliki info utility hingga detik ke-35 → Rekomendasi: Kirim Lurker lewat Mid pada t=15–25s atau hancurkan trip A-Main dengan Sova Shock Dart / Raze Paint Shells di detik ke-12"*).

---

### 5.3 Module B: Operator Tendency & Sniper Profiler (`FR-B`)

#### FR-B1: Primary Sniper Identification & OP Economy Trigger
- Mendeteksi secara otomatis pemain dengan frekuensi pembelian & kill *Operator* tertinggi pada tim lawan (serta mendukung pemilihan manual pemain lain).
- Memvisualisasikan **OP Economy Trigger Profile**:
  - Distribusi nomor ronde pertama kali *Operator* dibeli per half (`Attack` vs `Defense`).
  - Ambang batas kredit individu & rata-rata ekonomi tim saat pembelian terjadi.
  - **Glass Cannon Detector**: Mengidentifikasi persentase & kondisi di mana pemain nekat membeli *Operator* (4,700 credits) **tanpa Armor (`0 shield`)** atau hanya dengan Light Shield / utility minimal—memberi sinyal kuat bagi lawan untuk *chip-damage spam* atau *fast-trade*.

#### FR-B2: First-Contact & Sightline Heatmap (0–20s Opening Window)
- Memetakan koordinat posisi pemain *Operator* saat terjadi *first contact / opening duel* dalam 20 detik pertama ronde.
- Menggambar **Sightline Cone / Vector** dari posisi sniper menuju posisi lawan yang ditembak/dibunuh untuk menampilkan sudut *holding angle* favorit.
- Menampilkan metrik per sudut/klaster:
  - Frekuensi kemunculan (`% of OP rounds`)
  - *Opening Kill Rate* (`FK / (FK + FD)`)
  - *Risk Rating* (`Extreme`, `High`, `Moderate`)

#### FR-B3: Post-Shot Repositioning & Counter-Strat Engine
- Melacak perubahan koordinat posisi pemain *Operator* dalam rentang **`3–10 detik` setelah tembakan pertama / kill / engagement**:
  - Memisahkan pola setelah **Hit/Kill** vs setelah **Miss/Untraded Contact**.
  - Mengelompokkan jalur *fallback* favorit (misal: *A-Main → A-Tree/Generator* atau *Mid-Top → Market*) dengan panah alur (*flow arrows*) pada minimap 2D.
- Menghasilkan **Counter-Strat Card** spesifik untuk setiap sudut OP favorit:
  - Utility rekomendatif (*Smoke* untuk memutus sightline, *Flash/Stun* untuk memaksa *dash/dismiss*, *Molly* di titik *fallback* untuk mengamankan *trade kill*).

#### FR-B4: Predictive OP Alert (Machine Learning Model) *(Signature Insight)*
- Model klasifikasi supervised (`scikit-learn`: **Logistic Regression** terkalibrasi atau **Random Forest / Gradient Boosting**, dipilih berdasarkan skor validasi terbaik) yang memprediksi **`P(Opponent_Has_Operator)`** (`0% – 100%`) untuk ronde target.
- **Input Features**:
  - `player_credits` (kredit pemain primary sniper saat *buy phase*)
  - `team_avg_credits` (rata-rata kredit tim)
  - `loss_bonus_tier` (tingkat *loss bonus* saat ini)
  - `round_number` & `half_index`
  - `score_diff` (selisih skor tim lawan)
  - `side` (`Attack` / `Defense`) & `map_id`
  - `survived_with_op_prev_round` (boolean *carry-over* OP dari ronde sebelumnya)
  - `player_historical_op_rate_on_map` (kecenderungan historis pemain pada map tersebut)
- **Interactive Coach Simulator**: Coach/IGL dapat menggeser slider ekonomi, skor, dan nomor ronde secara langsung di UI untuk melihat probabilitas OP berubah secara *real-time*, lengkap dengan **Alert Level** (`LOW < 35%`, `MODERATE 35–65%`, `HIGH > 65%`, `CRITICAL ≥ 85%`) serta **Top 3 Feature Drivers** (mengapa model memprediksi angka tersebut).

---

### 5.4 Module C: AI Coaching Layer — "Auto Pre-Match Brief" (`FR-C`)

- **FR-C1 — Grounded Tactical Synthesis**: Endpoint LLM mengambil *strict structured JSON summary* hasil agregasi backend (top utility clusters, detected gaps, utility efficiency, OP economy trigger, top OP sightlines, dan fallback vectors) untuk menyusun ringkasan taktis berformat *executive coaching sheet*:
  1. **Matchup Snapshot** (Identitas gaya main tim lawan di map terpilih)
  2. **Top 3 Exploitable Utility Patterns & Gaps**
  3. **Anti-Operator Protocol** (Kapan harus waspada OP, sudut mana yang di-smoke/flash, di mana titik *fallback* yang di-punish)
  4. **Recommended Round-by-Round Counter Calls** (Pistol, First Gun Round, Bonus/Eco Watch)
- **FR-C2 — Zero-Hallucination & Citation Badges**: Setiap rekomendasi wajib menyertakan tag bukti terukur (contoh: `[Ascent · Def · 14/17 Buy Rounds · 82%]`). Jika pengguna mengklik badge tersebut di UI, minimap 2D otomatis menyorot klaster dan filter terkait.
- **FR-C3 — One-Click PDF Export**: Pengguna dapat mengekspor *Auto Pre-Match Brief* menjadi dokumen PDF siap cetak/bagikan (menyertakan header matchup, metrik utama, visual snapshot heatmap/sightline, dan checklist *counter-play*) dalam `< 3 detik`.
- **FR-C4 — Deterministic Fallback**: Jika API key LLM tidak tersedia atau mengalami *rate-limit* saat demo, sistem otomatis menggunakan *rule-based template synthesizer* terstruktur sehingga fitur tetap 100% berfungsi tanpa *error*.

---

## 6. Data Architecture & GRID Ingestion Pipeline

### 6.1 Sumber Data GRID
Skyline Tactics mengonsumsi data pertandingan resmi VALORANT dari **GRID Esports API / Event Downloads** (Series State & JSONL Event Streams).

| GRID Event / Entity | Fields Kunci yang Diekstrak | Kegunaan Analitik |
| :--- | :--- | :--- |
| **Series / Game Metadata** | `series_id`, `map_name`, `teams`, `players`, `agents`, `patch_version` | Konteks filter global & kalibrasi koordinat map |
| **Round State** | `round_number`, `winning_side`, `team_economy`, `buy_type`, `score_before` | Klasifikasi fase ekonomi, *OP Economy Trigger*, fitur ML |
| **Loadout / Purchase Events** | `player_id`, `weapon_id` (`Operator`), `armor_level`, `credits_spent`, `credits_remaining` | Deteksi *Operator*, *Glass Cannon*, dan *carry-over* senjata |
| **Ability / Utility Events** | `timestamp_ms`, `round_clock_s`, `player_id`, `agent`, `ability_name`, `cast_x`, `cast_y`, `target_x`, `target_y` | 2D Heatmap, *Timing & Sequencing*, *Gap Detector* |
| **Combat / Kill Events** | `timestamp_ms`, `killer_id`, `victim_id`, `weapon`, `killer_x/y`, `victim_x/y`, `assists`, `is_first_blood` | *First-Contact Sightlines*, *Flash Conversion*, *FK/FD Ratio* |
| **Position Snapshots / Ticks** | `timestamp_ms`, `player_id`, `x`, `y`, `alive` | Pelacakan *Post-Shot Repositioning* (`t + 3s` hingga `t + 10s`) |

### 6.2 Map Coordinate Normalization Pipeline
Koordinat dunia (*world coordinates*) in-game VALORANT berbeda skala dan rotasinya untuk setiap map. Backend menyediakan modul `MapCalibrationRegistry` dengan konstanta transformasi per map:

```text
u = (game_y * x_multiplier) + x_scalar_to_add
v = (game_x * y_multiplier) + y_scalar_to_add
canvas_x = clamp(u, 0.0, 1.0) * CANVAS_WIDTH
canvas_y = clamp(v, 0.0, 1.0) * CANVAS_HEIGHT
```

Setiap map dilengkapi dengan poligon/zona *Map Callouts* (misal: `A-Main`, `A-Site`, `A-Tree`, `Mid-Market`, `B-Main`, `B-Site`) untuk mengonversi koordinat klaster `(u, v)` menjadi nama lokasi taktis yang dipahami coach dan IGL secara instan.

### 6.3 Relational Database Schema (PostgreSQL / SQLite via DataGrip)

```mermaid
erDiagram
    TEAMS ||--o{ PLAYERS : has
    MATCHES ||--o{ ROUNDS : contains
    ROUNDS ||--o{ ABILITY_EVENTS : records
    ROUNDS ||--o{ LOADOUT_SNAPSHOTS : records
    ROUNDS ||--o{ COMBAT_EVENTS : records
    ROUNDS ||--o{ POSITION_SAMPLES : tracks
    TEAMS ||--o{ TACTICAL_CLUSTERS : precomputes

    TEAMS {
        string team_id PK
        string name
        string tag
        string region
    }
    PLAYERS {
        string player_id PK
        string team_id FK
        string ign
        string primary_role
    }
    MATCHES {
        string match_id PK
        string map_name
        string team_a_id FK
        string team_b_id FK
        datetime played_at
    }
    ROUNDS {
        string round_id PK
        string match_id FK
        int round_number
        string attack_team_id
        string defense_team_id
        string attack_buy_type
        string defense_buy_type
        int score_attack
        int score_defense
    }
    ABILITY_EVENTS {
        int event_id PK
        string round_id FK
        string player_id FK
        string agent
        string ability_name
        string ability_category
        float round_clock_s
        float norm_x
        float norm_y
        string callout_zone
    }
    LOADOUT_SNAPSHOTS {
        int snapshot_id PK
        string round_id FK
        string player_id FK
        string primary_weapon
        int armor_value
        int credits_start
        boolean is_glass_cannon
        boolean carried_op
    }
    COMBAT_EVENTS {
        int combat_id PK
        string round_id FK
        string killer_id FK
        string victim_id FK
        string weapon
        float round_clock_s
        float killer_norm_x
        float killer_norm_y
        float victim_norm_x
        float victim_norm_y
        boolean is_opening_duel
    }
    POSITION_SAMPLES {
        int sample_id PK
        string round_id FK
        string player_id FK
        float round_clock_s
        float norm_x
        float norm_y
    }
    TACTICAL_CLUSTERS {
        int cluster_id PK
        string team_id FK
        string map_name
        string side
        string module_type
        string label
        float centroid_x
        float centroid_y
        float frequency_pct
        int sample_rounds
    }
```

### 6.4 Strategi Kebersihan Data & Demo Fallback
- **Missing Target Coordinates**: Apabila event GRID tertentu hanya mencatat posisi *caster* tanpa koordinat mendaratnya proyektil, pipeline menggunakan *caster position* dengan penanda tipe `cast_origin` dan mencocokkannya dengan zona/callout terdekat.
- **Curated Dataset + Seeded Cache**: Seluruh data hasil parsing GRID di-cache ke SQLite/PostgreSQL lokal beserta hasil *pre-computed clustering* agar performa demo tetap instan (`< 500ms`) dan tidak bergantung pada latency API eksternal saat presentasi juri.

---

## 7. System Architecture & Tech Stack

### 7.1 High-Level Architecture

```mermaid
flowchart LR
    GRID["GRID Esports Data
    (JSONL / Series State API)"] --> ETL["Python ETL & Normalizer
    (Pandas + Map Calibration)"]
    ETL --> DB[("PostgreSQL / SQLite
    Managed via DataGrip")]
    DB --> ENGINE["FastAPI Analytics & ML Engine
    (PyCharm: Clustering, Gap Rules, OP ML)"]
    ENGINE --> API["REST API v1
    (OpenAPI / Pydantic v2)"]
    ENGINE --> LLM["AI Coaching Layer
    (Structured JSON -> LLM / Fallback)"]
    API --> UI["Tactical HUD Frontend
    (WebStorm: React + Vite + Tailwind + Konva/SVG)"]
    LLM --> UI
    UI --> PDF["Pre-Match Brief
    (One-Click PDF Export)"]
```

### 7.2 Technology Stack

| Layer | Teknologi | Peran Spesifik |
| :--- | :--- | :--- |
| **Backend & Analytics** | Python 3.11+, FastAPI, Pydantic v2, SQLAlchemy | REST API cepat, validasi skema ketat, ORM/SQL query |
| **Data & ML Engine** | Pandas, NumPy, Scikit-learn (`KMeans`, `DBSCAN`, `LogisticRegression`/`RandomForestClassifier`) | Clustering zona utility & posisi OP, model *Predictive OP Alert* |
| **Database** | SQLite (dev/portable hackathon demo) / PostgreSQL (production-ready) | Penyimpanan terindeks untuk agregasi multi-match super cepat |
| **Frontend UI** | React 18+, TypeScript, Vite, Tailwind CSS | Dark-mode Tactical HUD responsif & modular |
| **2D Map Visualization** | HTML5 Canvas / `react-konva` atau Layered SVG | Minimap interaktif, KDE heatmap, sightline vectors, fallback arrows |
| **Charts & Timelines** | Recharts / Apache ECharts | Kurva *Utility Timing*, *OP Economy Curve*, *Feature Importance* |
| **AI & Export** | OpenAI / Gemini API (structured prompt) + `@react-pdf/renderer` / Print CSS | *Auto Pre-Match Brief* dengan sitasi data & ekspor PDF rapi |

### 7.3 Core API Contract (v1)

| Method | Endpoint | Deskripsi |
| :--- | :--- | :--- |
| `GET` | `/api/v1/meta/filters` | Daftar tim, map, agent, dan rentang match yang tersedia di DB |
| `GET` | `/api/v1/utility/heatmap` | Titik koordinat, density grid, dan cluster centroids utility berdasarkan filter |
| `GET` | `/api/v1/utility/timeline` | Distribusi waktu pemakaian ability (0–100s) & deteksi *Execute Sequences* |
| `GET` | `/api/v1/utility/insights` | *Utility Impact Scores* + daftar otomatis *Gap & Rotation Vulnerabilities* |
| `GET` | `/api/v1/operator/profile` | Profil primary sniper: *Economy Triggers*, *Glass Cannon %*, *FK/FD per angle* |
| `GET` | `/api/v1/operator/spatial` | *0–20s First-Contact Sightlines* dan vektor *Post-Shot Fallback Repositioning* |
| `POST` | `/api/v1/operator/predict` | Prediksi probabilitas *Operator* (`0–100%`) + *Top Feature Drivers* dari skenario ekonomi/skor |
| `POST` | `/api/v1/brief/generate` | Menghasilkan *Auto Pre-Match Brief* terstruktur (JSON + Markdown) dengan badge bukti |

---

## 8. JetBrains Ecosystem Integration Plan (Judging & Bonus Prize Strategy)

Kriteria **Technological Implementation** dan **Bonus Prize ($1,000)** menuntut penggunaan ekosistem JetBrains secara mendalam, autentik, dan terdokumentasi:

1. **PyCharm Professional** (Backend & ML Pipeline):
   - Mengembangkan layanan FastAPI, script ETL GRID, serta training/evaluasi model *Predictive OP Alert*.
   - Memanfaatkan *Run/Debug Configurations* (tersimpan di `.idea/runConfigurations/`), Python Profiler untuk optimasi clustering, serta *HTTP Client* (`.http` files) untuk menguji seluruh endpoint API langsung di IDE.
2. **DataGrip** (atau Database Tool Window di PyCharm):
   - Mendesain skema relasional data GRID, menghasilkan diagram ER, dan mengoptimalkan *SQL indexing* (`EXPLAIN QUERY PLAN`) agar query filter multi-dimensi selesai `< 100ms`.
   - Menyimpan file query analitik terdokumentasi di `sql/queries/`.
3. **WebStorm** (Frontend Tactical HUD):
   - Membangun aplikasi React + TypeScript + Vite + Tailwind CSS dengan *strict type-checking*, ESLint/Prettier integration, serta debugging interaktif untuk kanvas minimap 2D.
4. **JetBrains Junie / Air** (AI-Assisted Engineering — Target Bonus Prize $1,000):
   - Digunakan secara aktif pada tugas-tugas bernilai tinggi:
     - Membangun parser & Pydantic schemas untuk payload JSON GRID yang kompleks dan bersarang.
     - Menulis unit test (`pytest` untuk logika *Gap Detector* & kalibrasi koordinat map, `vitest` untuk komponen filter frontend).
     - Refactoring modul clustering dan debugging edge-case *coordinate projection* pada minimap.
   - **Bukti Wajib di Repository & Video**:
     - Commit konfigurasi terkurasi pada `.idea/` (tanpa secret/workspace pribadi), `.junie/` (termasuk `.junie/guidelines.md` untuk standar arsitektur proyek), dan/atau `.air/`.
     - Rekam 2–3 klip layar pendek (*screen capture*) yang memperlihatkan Junie/Air menyelesaikan parsing data GRID atau debugging secara nyata untuk dimasukkan ke video demo (segmen 2:15–3:00) dan dokumentasi submission.

---

## 9. UI/UX Design & Tactical HUD Specification

### 9.1 Design Direction
Tampilan **tidak boleh** terlihat seperti Jupyter Notebook, dashboard admin standar, atau spreadsheet mentah. Skyline Tactics dirancang dengan estetika **Esports Broadcast / Tactical Command HUD**:
- **Color Palette**:
  - Background Canvas: `#0A0E17` (*Obsidian Slate*)
  - Elevated HUD Panel: `#111827` dengan border tipis `#1F2937`
  - Threat / Operator Alert Accent: `#FF4655` (*VALORANT Tactical Crimson*)
  - Utility / Recon Accent: `#00E5FF` (*Tactical Cyan*)
  - Counter-Play / Opportunity Accent: `#10B981` (*Emerald Signal*)
  - Warning / Glass Cannon / Medium Risk: `#F59E0B` (*Amber*)
- **Typography**: Font sans-serif geometris tajam untuk heading/angka (`Rajdhani` / `Space Grotesk` / `Inter`) dipadukan dengan `JetBrains Mono` untuk koordinat, timer ronde (`00:18`), skor kredit (`4,700 CR`), dan *citation badges*.

### 9.2 Main Dashboard Layout (Wireframe)

```text
+---------------------------------------------------------------------------------------------------+
| [SKYLINE TACTICS] | Team: [Cloud9 v] | Map: [Ascent v] | Side: [DEF|ATK] | Buy: [Full Buy v]      |
|                   | Phase: [All|0-20s|20-60s|60s+] | Sample: 17 Rounds (High) | [Export PDF Brief]|
+---------------------------------------------------------------------------------------------------+
|                                                          |                                        |
|   INTERACTIVE 2D TACTICAL MINIMAP (60% Width)            |   TACTICAL INSPECTOR (40% Width)       |
|   [Layers: Heatmap | Clusters | Sightlines | Fallback]   |   [Utility Engine] [OP Profiler] [AI]  |
|   [Ability Filter: Smoke | Flash | Recon | Sentinel]     |                                        |
|                                                          |   +----------------------------------+ |
|         +------------------------------------+           |   | ! EXPLOITABLE GAP DETECTED       | |
|         |   (  A-MAIN  )  [82% Cypher Trip]  |           |   | Cypher Trip A-Main: 82% (14/17)  | |
|         |        \                           |           |   | Gap: Mid-Link open until 00:35   | |
|         |         v  (OP Sightline 0-15s)    |           |   | Counter: Early Mid Lurk / Shock  | |
|         |     [Jett OP] ---> [Fallback Tree] |           |   +----------------------------------+ |
|         |                                    |           |                                        |
|         +------------------------------------+           |   +----------------------------------+ |
|                                                          |   | PREDICTIVE OP ALERT: 78% (HIGH)  | |
|   Interactive Zoom / Pan / Hover Callout Tooltip         |   | Credits: [====o--] 5,200 CR        | |
|                                                          |   | Glass Cannon Risk: 31% on Eco/Half | |
+----------------------------------------------------------+---+------------------------------------+
| ROUND CLOCK TIMELINE (0s ---- 20s [First Contact] ---- 55s [Mid] ---- 80s [Execute] ---- 100s)    |
| [Utility Cast Density Histogram + Signature Execute Sequence Markers]                             |
+---------------------------------------------------------------------------------------------------+
```

### 9.3 User Flow Utama (End-to-End)
1. Coach memilih **Tim Lawan** dan **Map** di *Top Command Bar*.
2. Minimap 2D langsung menampilkan *Utility Heatmap* & klaster paling konsisten (`< 500ms`).
3. Coach melihat kartu **Exploitable Gap** di panel kanan, mengklik kartu tersebut → minimap otomatis menyorot klaster terkait dan menampilkan rekomendasi *counter-play*.
4. Coach beralih ke tab **OP Profiler** → melihat *0–20s First-Contact Sightlines*, jalur *fallback* setelah tembakan, lalu menggeser slider ekonomi pada **Predictive OP Alert** untuk simulasi ronde krusial.
5. Coach mengklik **Generate Pre-Match Brief** → meninjau ringkasan taktis berbasis bukti → klik **Export PDF**.

---

## 10. Non-Functional Requirements (NFRs)

| Kategori | Requirement & Target Terukur |
| :--- | :--- |
| **Performance** | • Waktu respon perubahan filter & render heatmap: **`< 500 ms`** (p95)<br>• Initial load dashboard: **`< 2.0 detik`**<br>• Prediksi ML *Predictive OP Alert*: **`< 100 ms`**<br>• Generasi *Auto Pre-Match Brief*: **`< 6 detik`** (dengan streaming / loading skeleton) |
| **Accuracy & Explainability** | • Setiap persentase dan klaster wajib menyertakan pembilang & penyebut (`14/17 rounds`)<br>• Model ML *Predictive OP Alert* menargetkan **`ROC-AUC ≥ 0.78`** atau **`Accuracy ≥ 75%`** pada split validasi historis, serta menampilkan *feature importance* |
| **Reliability** | • Zero-crash demo mode: tersedia dataset lokal terindeks + deterministic fallback untuk AI brief bila koneksi eksternal terputus |
| **Security & Hygiene** | • Tidak ada API key (GRID / LLM) yang di-hardcode atau di-commit ke Git (wajib menggunakan `.env` & `.env.example`)<br>• Validasi parameter query ketat via Pydantic v2 & parameterized SQL queries via SQLAlchemy |

---

## 11. Judging Alignment & 3-Minute Presentation Blueprint

### 11.1 Mapping Kriteria Penilaian Juri
- **Technological Implementation**: Arsitektur full-stack bersih (FastAPI + Scikit-learn + SQLite/PostgreSQL + React/TS/Konva), normalisasi koordinat map akurat, serta pemanfaatan penuh **PyCharm, DataGrip, WebStorm, dan Junie/Air** (terbukti via `.idea/`, `.junie/`).
- **Potential Impact**: Langsung memangkas waktu scouting coach dari belasan jam VOD menjadi hitungan detik dengan insight *counter-play* yang tidak dimiliki VLR.gg atau Rib.gg.
- **Quality of Idea**: Menggabungkan dua sudut pandang taktis bernilai tinggi—**Rotation Gap Detector** (Blueprint A) dan **Predictive OP Alert + Fallback Counter-Strat** (Blueprint B).
- **Design**: Antarmuka *dark-mode Tactical HUD* bergaya broadcast esports profesional.

### 11.2 Storyboard Video Demo (Maksimal 3 Menit)

| Segmen | Durasi | Konten & Aksi di Layar |
| :--- | :--- | :--- |
| **1. Hook & Problem** | `0:00 – 0:30` | Visualisasi masalah nyata coach/analyst: tumpukan VOD berjam-jam & spreadsheet manual vs kebutuhan *counter-strat* instan sebelum match. Perkenalkan **Skyline Tactics**. |
| **2. Live End-to-End Demo** | `0:30 – 2:15` | • Pilih Tim Lawan + Map (`Ascent`, `Defense`, `Full Buy`).<br>• Tunjukkan **Utility Heatmap & Timing Sequencing** -> klik satu **Gap Alert** (misal Cypher Trip 82%) -> tampilkan *counter-play*.<br>• Pindah ke **OP Profiler**: lihat *Glass Cannon trigger*, *0–20s Sightline*, dan panah *Fallback Repositioning*.<br>• Uji **Predictive OP Alert** (geser slider ekonomi -> probabilitas melonjak ke 84% HIGH).<br>• Klik **Auto Pre-Match Brief** -> tampilkan hasil ringkas & klik **Export PDF**. |
| **3. Tech & JetBrains Showcase** | `2:15 – 3:00` | Sekilas diagram arsitektur (GRID -> FastAPI/Scikit-learn -> SQLite/DataGrip -> React HUD) + klip cepat penggunaan **PyCharm, DataGrip, WebStorm, dan Junie/Air** dalam mempercepat parsing GRID & debugging. |

---

## 12. Implementation Roadmap & Milestones

### Phase 1: Foundation, Repo & GRID Data Ingestion
- Setup monorepo (`backend/`, `frontend/`, `data/`, `sql/`, `.idea/`, `.junie/`).
- Eksplorasi skema JSON GRID, bangun script ETL & `MapCalibrationRegistry` untuk minimal 3–5 map aktif VALORANT.
- Desain skema SQLite/PostgreSQL di **DataGrip** dan muat dataset pertandingan yang sudah dibersihkan.

### Phase 2: Core Analytics & ML Engine (Backend — PyCharm)
- Implementasi clustering spasial (`DBSCAN` / `K-Means`) untuk zona utility dan posisi *first-contact* Operator.
- Implementasi perhitungan *Utility Impact Score*, *Sequence Detector*, dan *Gap & Rotation Vulnerability Rules*.
- Implementasi *OP Economy Trigger*, *Glass Cannon Detector*, *Post-Shot Fallback Vectors*, serta training & serialisasi model **Predictive OP Alert** (`joblib`).
- Ekspos seluruh endpoint REST API v1 dengan OpenAPI docs dan test coverage (`pytest`).

### Phase 3: Tactical HUD & 2D Minimap (Frontend — WebStorm)
- Bangun layout *Dark Tactical HUD* dengan *Global Filter Bar* responsif.
- Implementasi *Interactive 2D Minimap* (Heatmap, Cluster Markers, Sightlines, Fallback Vectors, Callout Hover).
- Bangun *Utility Engine Tab*, *OP Profiler Tab*, *Interactive OP Alert Simulator*, dan *Round Clock Timeline*.

### Phase 4: AI Coaching Layer, Polish & Submission Pack
- Integrasi *Auto Pre-Match Brief* (LLM + deterministic fallback) dengan *clickable evidence badges* dan **PDF Export**.
- End-to-end QA, verifikasi performa `< 500ms`, polesan mikro-interaksi UI.
- Finalisasi `.idea/`, `.junie/` guidelines, dokumentasi README, dan rekaman video demo 3 menit.

---

## 13. Risks, Assumptions & Mitigations

| Risiko | Dampak | Strategi Mitigasi |
| :--- | :--- | :--- |
| **Granularitas event utility GRID bervariasi per turnamen** (misal koordinat mendarat tidak selalu tercatat) | Akurasi heatmap lemparan berkurang | Gunakan koordinat posisi *caster* + arah/zona callout sebagai fallback eksplisit dengan label transparansi di UI. |
| **Ukuran sampel kecil per tim/map** (misal hanya 1–2 match pada map tertentu) | Klaster mudah *overfit* dan menyesatkan coach | Terapkan ambang batas minimum (`N ≥ 5` ronde) untuk *Gap Alerts* dan tampilkan *Confidence Badge* di setiap kartu. |
| **Latensi atau kegagalan API LLM saat live demo** | Fitur *Auto Pre-Match Brief* gagal tampil | Sediakan *deterministic rule-based brief generator* sebagai fallback instan serta *response caching* untuk matchup demo utama. |
| **Ketidakcocokan koordinat minimap antar patch/map** | Titik utility bergeser dari dinding/site di gambar minimap | Buat script verifikasi kalibrasi menggunakan titik *spawn* & *spike plant* yang pasti posisinya di setiap map sebelum membangun heatmap. |
