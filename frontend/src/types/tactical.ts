export type SideFilter = "All" | "Attack" | "Defense";
export type ConfidenceTier = "High" | "Medium" | "Low";
export type AlertLevel = "LOW" | "MODERATE" | "HIGH" | "CRITICAL";

export interface UtilityGapAlert {
  alert_id: string;
  title: string;
  habit_summary: string;
  uncovered_zone: string;
  counter_play: string;
  frequency_pct: number;
  matched_rounds: number;
  total_rounds: number;
  confidence: ConfidenceTier;
  focus_x: number;
  focus_y: number;
}

export interface OpPredictionResponse {
  probability: number;
  probability_pct: number;
  alert_level: AlertLevel;
  glass_cannon_warning: boolean;
  top_drivers: Array<{ feature: string; impact: string }>;
}
