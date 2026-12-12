from fastapi import APIRouter

from app.ml.predictor import predict_operator_probability
from app.schemas.tactical import (
    BriefGenerateRequest,
    OpPredictionRequest,
    OpPredictionResponse,
    PreMatchBriefResponse,
    UtilityGapAlert,
)
from app.services.brief_service import generate_pre_match_brief

api_router = APIRouter(prefix="/api/v1")


@api_router.get("/meta/filters")
def get_filter_metadata() -> dict:
    return {
        "teams": [
            {"team_id": "cloud9", "name": "Cloud9", "tag": "C9"},
            {"team_id": "sentinels", "name": "Sentinels", "tag": "SEN"},
        ],
        "maps": ["ascent", "bind", "haven"],
        "sides": ["All", "Attack", "Defense"],
        "buy_types": ["Pistol", "Eco", "Half-Buy", "Full Buy", "Bonus"],
        "round_phases": ["Early (0-20s)", "Mid (20-60s)", "Late (60s+)", "Post-Plant"],
    }


@api_router.get("/utility/insights", response_model=list[UtilityGapAlert])
def get_utility_insights(team_id: str = "cloud9", map_name: str = "ascent", side: str = "Defense") -> list[UtilityGapAlert]:
    return [
        UtilityGapAlert(
            alert_id="gap-ascent-amain-cypher",
            title=f"{team_id.upper()} · Predictable Cypher Tripwire (A-Main)",
            habit_summary=f"Cypher anchors A-Main on {map_name.title()} ({side}) in 82% of Full Buy rounds.",
            uncovered_zone="Mid-Link / Market (open until 00:35)",
            counter_play="Run early Mid lurk at 00:15-00:25 or break A-Main tripwire at 00:12.",
            frequency_pct=82.4,
            matched_rounds=14,
            total_rounds=17,
            confidence="High",
            focus_x=0.72,
            focus_y=0.62,
        )
    ]


@api_router.post("/operator/predict", response_model=OpPredictionResponse)
def post_operator_prediction(payload: OpPredictionRequest) -> OpPredictionResponse:
    return predict_operator_probability(payload)


@api_router.post("/brief/generate", response_model=PreMatchBriefResponse)
def post_generate_brief(payload: BriefGenerateRequest) -> PreMatchBriefResponse:
    return generate_pre_match_brief(payload)
