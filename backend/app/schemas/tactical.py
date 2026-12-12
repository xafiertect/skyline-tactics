from typing import Literal
from pydantic import BaseModel, Field

ConfidenceTier = Literal["High", "Medium", "Low"]
SideFilter = Literal["All", "Attack", "Defense"]
AlertLevel = Literal["LOW", "MODERATE", "HIGH", "CRITICAL"]


class TacticalPoint(BaseModel):
    norm_x: float = Field(ge=0.0, le=1.0)
    norm_y: float = Field(ge=0.0, le=1.0)
    agent: str
    ability_name: str
    ability_category: str
    round_clock_s: float
    callout_zone: str | None = None


class ClusterSummary(BaseModel):
    cluster_id: str
    label: str
    callout_zone: str
    centroid_x: float = Field(ge=0.0, le=1.0)
    centroid_y: float = Field(ge=0.0, le=1.0)
    frequency_pct: float
    matched_rounds: int
    total_rounds: int
    confidence: ConfidenceTier


class UtilityGapAlert(BaseModel):
    alert_id: str
    title: str
    habit_summary: str
    uncovered_zone: str
    counter_play: str
    frequency_pct: float
    matched_rounds: int
    total_rounds: int
    confidence: ConfidenceTier
    focus_x: float = Field(ge=0.0, le=1.0)
    focus_y: float = Field(ge=0.0, le=1.0)


class OpPredictionRequest(BaseModel):
    player_credits: int = Field(ge=0, le=9000)
    team_avg_credits: int = Field(ge=0, le=9000)
    loss_bonus_tier: int = Field(default=0, ge=0, le=3)
    round_number: int = Field(ge=1, le=30)
    score_diff: int = Field(default=0, ge=-12, le=12)
    side: Literal["Attack", "Defense"] = "Defense"
    map_name: str = "ascent"
    survived_with_op_prev_round: bool = False
    player_historical_op_rate: float = Field(default=0.35, ge=0.0, le=1.0)


class FeatureDriver(BaseModel):
    feature: str
    impact: str


class OpPredictionResponse(BaseModel):
    probability: float = Field(ge=0.0, le=1.0)
    probability_pct: float
    alert_level: AlertLevel
    glass_cannon_warning: bool
    top_drivers: list[FeatureDriver]


class BriefGenerateRequest(BaseModel):
    team_id: str
    map_name: str
    side: SideFilter = "Defense"
    buy_type: str = "Full Buy"


class BriefBullet(BaseModel):
    category: str
    headline: str
    recommendation: str
    citation_badge: str
    focus_x: float | None = None
    focus_y: float | None = None


class PreMatchBriefResponse(BaseModel):
    team_id: str
    map_name: str
    side: SideFilter
    generated_by: Literal["llm", "deterministic_fallback"]
    matchup_snapshot: str
    bullets: list[BriefBullet]
