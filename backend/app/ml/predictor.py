from math import exp

from app.schemas.tactical import (
    AlertLevel,
    FeatureDriver,
    OpPredictionRequest,
    OpPredictionResponse,
)


def classify_alert(prob: float) -> AlertLevel:
    if prob >= 0.85:
        return "CRITICAL"
    if prob >= 0.65:
        return "HIGH"
    if prob >= 0.35:
        return "MODERATE"
    return "LOW"


def predict_operator_probability(payload: OpPredictionRequest) -> OpPredictionResponse:
    """Predict Operator buy probability with explainable drivers.

    Uses a calibrated logistic baseline until a team-specific scikit-learn artifact
    (`app/ml/artifacts/op_model.joblib`) is loaded.
    """
    if payload.survived_with_op_prev_round:
        return OpPredictionResponse(
            probability=0.97,
            probability_pct=97.0,
            alert_level="CRITICAL",
            glass_cannon_warning=False,
            top_drivers=[
                FeatureDriver(feature="OP Carry-Over", impact="+97% (survived previous round)"),
                FeatureDriver(feature="Side Advantage", impact=payload.side),
            ],
        )

    if payload.player_credits < 4700:
        return OpPredictionResponse(
            probability=0.03,
            probability_pct=3.0,
            alert_level="LOW",
            glass_cannon_warning=False,
            top_drivers=[
                FeatureDriver(feature="Insufficient Credits", impact=f"{payload.player_credits} < 4,700 CR"),
                FeatureDriver(feature="Team Drop Chance", impact="Low unless hero-buy drop"),
            ],
        )

    glass_cannon = 4700 <= payload.player_credits < 5700
    logit = -1.6
    drivers: list[FeatureDriver] = []

    if payload.player_credits >= 5700:
        logit += 1.45
        drivers.append(FeatureDriver(feature="Full OP + Armor Bank", impact=f"{payload.player_credits} CR"))
    else:
        logit += 0.65
        drivers.append(FeatureDriver(feature="Glass Cannon Threshold", impact=f"{payload.player_credits} CR (No Heavy Shield)"))

    if payload.side == "Defense":
        logit += 0.55
        drivers.append(FeatureDriver(feature="Defense Side Holding Bonus", impact="+High OP value"))

    if payload.team_avg_credits >= 4200:
        logit += 0.45
        drivers.append(FeatureDriver(feature="Healthy Team Economy", impact=f"Avg {payload.team_avg_credits} CR"))

    logit += (payload.player_historical_op_rate - 0.30) * 2.2
    if payload.round_number in (1, 13):
        logit = -4.0

    prob = round(1.0 / (1.0 + exp(-logit)), 3)
    return OpPredictionResponse(
        probability=prob,
        probability_pct=round(prob * 100, 1),
        alert_level=classify_alert(prob),
        glass_cannon_warning=glass_cannon and prob >= 0.45,
        top_drivers=drivers[:3],
    )
