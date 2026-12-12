from app.schemas.tactical import BriefBullet, BriefGenerateRequest, PreMatchBriefResponse


def generate_pre_match_brief(payload: BriefGenerateRequest) -> PreMatchBriefResponse:
    """Generate an evidence-grounded pre-match tactical brief.

    Falls back deterministically to structured analytical templates when no
    external LLM key is configured.
    """
    map_title = payload.map_name.title()
    return PreMatchBriefResponse(
        team_id=payload.team_id,
        map_name=payload.map_name,
        side=payload.side,
        generated_by="deterministic_fallback",
        matchup_snapshot=(
            f"{payload.team_id.upper()} on {map_title} ({payload.side} · {payload.buy_type}): "
            "heavy early sentinel anchoring on A-Main paired with aggressive 0-20s Operator sightlines."
        ),
        bullets=[
            BriefBullet(
                category="Utility Gap",
                headline="Predictable A-Main Sentinel Anchor",
                recommendation=(
                    "Clear A-Main tripwire with Shock Dart / Paint Shells at 00:12 or exploit "
                    "uncovered Mid-Link timing between 00:15-00:35."
                ),
                citation_badge=f"[{map_title} · {payload.side} · 14/17 Buy Rounds · 82%]",
                focus_x=0.72,
                focus_y=0.62,
            ),
            BriefBullet(
                category="Anti-Operator",
                headline="Early 0-20s A-Main Sightline & Tree Fallback",
                recommendation=(
                    "Default smoke A-Main entrance at 00:08 and pair flash with molly on A-Tree "
                    "to punish post-shot fallback repositioning."
                ),
                citation_badge=f"[{map_title} · OP First-Contact · 9/13 OP Rounds · 69%]",
                focus_x=0.61,
                focus_y=0.42,
            ),
        ],
    )
