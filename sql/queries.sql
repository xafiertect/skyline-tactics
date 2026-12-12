-- Skyline Tactics Analytical Queries (DataGrip Reference Suite)

-- 1. Predictable Sentinel Setup Detection (>= 65% consistency on Buy Rounds)
SELECT
    m.map_name,
    ae.agent,
    ae.ability_name,
    ae.callout_zone,
    COUNT(DISTINCT ae.round_id) AS rounds_with_setup,
    ROUND(
        100.0 * COUNT(DISTINCT ae.round_id) /
        NULLIF((SELECT COUNT(*) FROM rounds r2 WHERE r2.match_id = m.match_id AND r2.defense_buy_type = 'Full Buy'), 0),
        1
    ) AS frequency_pct
FROM ability_events ae
JOIN rounds r ON ae.round_id = r.round_id
JOIN matches m ON r.match_id = m.match_id
WHERE ae.ability_category = 'sentinel'
  AND r.defense_buy_type = 'Full Buy'
GROUP BY m.map_name, ae.agent, ae.ability_name, ae.callout_zone
HAVING rounds_with_setup >= 5
ORDER BY frequency_pct DESC;

-- 2. Primary Operator Economy & Glass Cannon Profile
SELECT
    p.ign,
    COUNT(*) AS op_rounds,
    MIN(r.round_number) AS earliest_op_round,
    ROUND(AVG(ls.credits_start), 0) AS avg_player_credits,
    ROUND(AVG(ls.team_avg_credits), 0) AS avg_team_credits,
    ROUND(100.0 * SUM(ls.is_glass_cannon) / COUNT(*), 1) AS glass_cannon_pct
FROM loadout_snapshots ls
JOIN players p ON ls.player_id = p.player_id
JOIN rounds r ON ls.round_id = r.round_id
WHERE ls.primary_weapon = 'Operator'
GROUP BY p.ign
ORDER BY op_rounds DESC;

-- 3. 0-20s First-Contact Operator Hotspots
SELECT
    m.map_name,
    p.ign AS sniper_ign,
    ROUND(ce.killer_norm_x, 2) AS x_bucket,
    ROUND(ce.killer_norm_y, 2) AS y_bucket,
    COUNT(*) AS opening_kills,
    ROUND(AVG(ce.round_clock_s), 1) AS avg_contact_sec
FROM combat_events ce
JOIN players p ON ce.killer_id = p.player_id
JOIN rounds r ON ce.round_id = r.round_id
JOIN matches m ON r.match_id = m.match_id
WHERE ce.weapon = 'Operator'
  AND ce.round_clock_s <= 20.0
GROUP BY m.map_name, p.ign, x_bucket, y_bucket
ORDER BY opening_kills DESC;
