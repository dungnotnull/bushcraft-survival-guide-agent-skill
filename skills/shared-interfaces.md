---
name: bushcraft-survival-guide__shared-interfaces
description: Reusable sub-skill interfaces for the lifestyle-personal cluster, exported by bushcraft-survival-guide for cross-skill reuse.
---

## Purpose
This document defines the structured inputs and outputs produced by each sub-skill so that other skills in the `lifestyle-personal` cluster can invoke or reuse them without re-reading internal implementation details.

## Reusable Sub-Skills
| Sub-skill | File | Reuse Pattern |
|-----------|------|---------------|
| Trip intake | `skills/sub-trip-intake.md` | Use as a generic structured-intake pattern for any activity that needs who/where/when/experience/terrain data. |
| Hazard assessment | `skills/sub-hazard-assessment.md` | Use as a generic 5×5 risk-matrix builder with red-flag gate. |
| Gear & skills planner | `skills/sub-gear-skills-planner.md` | Use as a checklist-and-scoring engine once hazards are known. |
| Emergency protocol | `skills/sub-emergency-protocol.md` | Use as a communications/evacuation protocol builder. |
| Trip roadmap | `skills/sub-trip-roadmap.md` | Use as an effort/impact prioritization timeline generator. |

## Interface Contracts

### `trip_profile`
Produced by `sub-trip-intake`. Consumed by all downstream sub-skills.

```json
{
  "destination": { "name": "", "country": "", "coordinates": "", "notes": "" },
  "dates": { "start": "", "end": "", "duration_nights": 0, "season": "" },
  "party": { "size": 0, "experience_level": "novice|intermediate|advanced|expert", "composition": "", "medical_considerations": "" },
  "terrain": { "primary": "", "route": "", "water_availability": "" },
  "objectives": [""],
  "constraints": { "budget": "", "permits": "", "expected_weather": "", "legal_restrictions": "" },
  "assumptions": [""],
  "evidence": [""]
}
```

### `risk_matrix`
Produced by `sub-hazard-assessment`. Consumed by scoring, emergency, and roadmap sub-skills.

```json
{
  "gate_status": "PASS|HOLD",
  "red_flags": [""],
  "hazards": [ { "category": "", "specific_hazard": "", "likelihood_pre": 1, "severity_pre": 1, "risk_pre": 1, "mitigations": [""], "likelihood_post": 1, "severity_post": 1, "risk_post": 1, "source_or_assumption": "" } ],
  "summary_risk_level": "LOW|MEDIUM|HIGH|EXTREME"
}
```

### `gear_skills_plan`
Produced by `sub-gear-skills-planner`. Consumed by emergency and roadmap sub-skills.

```json
{
  "ten_essentials": [ { "category": "", "items": [""], "required": true, "status": "", "carrier": "", "rationale": "" } ],
  "scenario_additions": [ { "item": "", "trigger": "", "status": "", "rationale": "" } ],
  "skills_checklist": [ { "skill": "", "priority": "", "status": "", "verification": "", "deadline": "" } ],
  "dimension_scores": [ { "dimension": "", "score": 0, "weight": 0.0, "weighted": 0.0, "rationale": "", "source_or_assumption": "" } ],
  "composite_score": 0.0,
  "confidence": "",
  "assumptions": [""]
}
```

### `emergency_protocol`
Produced by `sub-emergency-protocol`. Consumed by the final synthesizer and roadmap.

```json
{
  "communications": { "check_in_schedule": "", "primary_device": "", "backup_device": "", "emergency_contact": {}, "activation_trigger": "" },
  "signaling": { "electronic": "", "visual": "", "auditory": "" },
  "bail_out_routes": [ { "name": "", "description": "", "distance_km": 0, "terrain": "", "eta_hours": 0, "trigger": "" } ],
  "roles": [ { "role": "", "owner": "", "responsibilities": [""] } ],
  "first_aid": { "likely_conditions": [""], "self_care": [""], "evacuation_criteria": [""], "nearest_medical_sar": {} },
  "decision_triggers": [ { "category": "", "trigger": "", "action": "" } ],
  "assumptions": [""],
  "sources": [""]
}
```

### `roadmap`
Produced by `sub-trip-roadmap`. Consumed by the final synthesizer.

```json
{
  "trip_start": "",
  "actions": [ { "rank": 0, "action": "", "category": "", "impact": 0, "effort": 0, "priority": 0, "owner": "", "deadline": "", "rationale": "", "source_or_assumption": "" } ],
  "pre_trip_checklist": { "weeks_8_plus": [], "weeks_4_to_8": [], "weeks_1_to_4": [], "hours_24_to_72": [], "day_of": [] },
  "critical_path": [""],
  "assumptions": [""]
}
```

## Cross-Skill Usage Guidelines
1. Import a sub-skill by reading its file directly; do not copy its logic.
2. Pass the exact output schema of the upstream sub-skill as input to the downstream sub-skill.
3. Preserve `assumptions` and `evidence` arrays through every stage so the final report can cite them.
4. If a reusing skill does not need a field (e.g., `terrain.water_availability` for an urban activity), leave it blank or mark N/A but keep the schema shape.
5. Reusing skills may override the scoring weights in `gear_skills_plan` but must disclose the override in the final report.

## Cluster-Specific Adaptations
| Sibling skill | Likely reuse | Adaptation |
|---------------|--------------|------------|
| hiking-trip-planner | intake + hazard + roadmap | Remove bushcraft-specific fire/shelter emphasis. |
| camping-checklist | gear & skills planner | Replace Ten Essentials with car-camping checklist. |
| travel-health-prep | emergency protocol | Add vaccination/medication fields. |
| family-outdoor-planner | intake + gear & skills | Add child/minor-specific questions. |

## Version
Interface version 1.0.0. Any breaking schema change must increment the minor version and update this file.
