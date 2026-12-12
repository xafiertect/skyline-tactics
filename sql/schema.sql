-- Skyline Tactics Relational Schema (SQLite & PostgreSQL compatible)
-- Inspect & generate ER Diagrams in JetBrains DataGrip.

CREATE TABLE IF NOT EXISTS teams (
    team_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    tag TEXT NOT NULL,
    region TEXT
);

CREATE TABLE IF NOT EXISTS players (
    player_id TEXT PRIMARY KEY,
    team_id TEXT NOT NULL,
    ign TEXT NOT NULL,
    primary_role TEXT,
    FOREIGN KEY (team_id) REFERENCES teams(team_id)
);

CREATE TABLE IF NOT EXISTS matches (
    match_id TEXT PRIMARY KEY,
    map_name TEXT NOT NULL,
    team_a_id TEXT NOT NULL,
    team_b_id TEXT NOT NULL,
    played_at TEXT NOT NULL,
    FOREIGN KEY (team_a_id) REFERENCES teams(team_id),
    FOREIGN KEY (team_b_id) REFERENCES teams(team_id)
);

CREATE TABLE IF NOT EXISTS rounds (
    round_id TEXT PRIMARY KEY,
    match_id TEXT NOT NULL,
    round_number INTEGER NOT NULL,
    attack_team_id TEXT NOT NULL,
    defense_team_id TEXT NOT NULL,
    attack_buy_type TEXT NOT NULL,
    defense_buy_type TEXT NOT NULL,
    score_attack INTEGER NOT NULL DEFAULT 0,
    score_defense INTEGER NOT NULL DEFAULT 0,
    winning_side TEXT,
    FOREIGN KEY (match_id) REFERENCES matches(match_id)
);

CREATE TABLE IF NOT EXISTS ability_events (
    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
    round_id TEXT NOT NULL,
    player_id TEXT NOT NULL,
    agent TEXT NOT NULL,
    ability_name TEXT NOT NULL,
    ability_category TEXT NOT NULL, -- smoke | flash | recon | molly | sentinel
    round_clock_s REAL NOT NULL,
    norm_x REAL NOT NULL,
    norm_y REAL NOT NULL,
    coord_source TEXT NOT NULL DEFAULT 'cast_origin', -- cast_origin | impact_point
    callout_zone TEXT,
    FOREIGN KEY (round_id) REFERENCES rounds(round_id),
    FOREIGN KEY (player_id) REFERENCES players(player_id)
);

CREATE TABLE IF NOT EXISTS loadout_snapshots (
    snapshot_id INTEGER PRIMARY KEY AUTOINCREMENT,
    round_id TEXT NOT NULL,
    player_id TEXT NOT NULL,
    primary_weapon TEXT,
    armor_value INTEGER NOT NULL DEFAULT 0,
    credits_start INTEGER NOT NULL DEFAULT 0,
    team_avg_credits INTEGER NOT NULL DEFAULT 0,
    loss_bonus_tier INTEGER NOT NULL DEFAULT 0,
    is_glass_cannon INTEGER NOT NULL DEFAULT 0,
    carried_op INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (round_id) REFERENCES rounds(round_id),
    FOREIGN KEY (player_id) REFERENCES players(player_id)
);

CREATE TABLE IF NOT EXISTS combat_events (
    combat_id INTEGER PRIMARY KEY AUTOINCREMENT,
    round_id TEXT NOT NULL,
    killer_id TEXT NOT NULL,
    victim_id TEXT NOT NULL,
    weapon TEXT NOT NULL,
    round_clock_s REAL NOT NULL,
    killer_norm_x REAL NOT NULL,
    killer_norm_y REAL NOT NULL,
    victim_norm_x REAL NOT NULL,
    victim_norm_y REAL NOT NULL,
    is_opening_duel INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (round_id) REFERENCES rounds(round_id),
    FOREIGN KEY (killer_id) REFERENCES players(player_id),
    FOREIGN KEY (victim_id) REFERENCES players(player_id)
);

CREATE TABLE IF NOT EXISTS position_samples (
    sample_id INTEGER PRIMARY KEY AUTOINCREMENT,
    round_id TEXT NOT NULL,
    player_id TEXT NOT NULL,
    round_clock_s REAL NOT NULL,
    norm_x REAL NOT NULL,
    norm_y REAL NOT NULL,
    FOREIGN KEY (round_id) REFERENCES rounds(round_id),
    FOREIGN KEY (player_id) REFERENCES players(player_id)
);

CREATE TABLE IF NOT EXISTS tactical_clusters (
    cluster_id INTEGER PRIMARY KEY AUTOINCREMENT,
    team_id TEXT NOT NULL,
    map_name TEXT NOT NULL,
    side TEXT NOT NULL,
    module_type TEXT NOT NULL, -- utility | op_sightline | op_fallback
    label TEXT NOT NULL,
    callout_zone TEXT,
    centroid_x REAL NOT NULL,
    centroid_y REAL NOT NULL,
    frequency_pct REAL NOT NULL,
    sample_rounds INTEGER NOT NULL,
    FOREIGN KEY (team_id) REFERENCES teams(team_id)
);

-- Indexes for sub-200ms tactical HUD filtering
CREATE INDEX IF NOT EXISTS idx_rounds_match_num ON rounds(match_id, round_number);
CREATE INDEX IF NOT EXISTS idx_ability_round_cat ON ability_events(round_id, ability_category);
CREATE INDEX IF NOT EXISTS idx_ability_agent_zone ON ability_events(agent, callout_zone);
CREATE INDEX IF NOT EXISTS idx_loadout_round_weapon ON loadout_snapshots(round_id, primary_weapon);
CREATE INDEX IF NOT EXISTS idx_combat_round_weapon ON combat_events(round_id, weapon, round_clock_s);
CREATE INDEX IF NOT EXISTS idx_pos_round_player_clock ON position_samples(round_id, player_id, round_clock_s);
CREATE INDEX IF NOT EXISTS idx_clusters_lookup ON tactical_clusters(team_id, map_name, side, module_type);
