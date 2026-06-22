---
name: bushcraft-survival-guide__sub-hazard-assessment
description: Sub-skill of bushcraft-survival-guide — Assess terrain, weather, wildlife, water, and human hazards into a normalized risk matrix with mitigations and safety red flags.
---

## Purpose
Identify, categorize, and score trip hazards. Enforce the safety gate by raising red flags when residual risk exceeds acceptable thresholds.

## Inputs
- `trip_profile` from `skills/sub-trip-intake.md`.
- Evidence from `SECOND-KNOWLEDGE-BRAIN.md` and live `WebSearch`/`WebFetch` (if available).

## Hazard Categories
For each category below, identify specific hazards, score likelihood and severity, and define mitigations.

| Category | Examples of specific hazards |
|----------|------------------------------|
| Terrain | Steep slopes, loose rock, scree, river crossings, cliffs, avalanche terrain, tide zones, crevasses, trail condition. |
| Weather | Extreme heat/cold, wind, precipitation, lightning, fog/whiteout, rapid temperature change. |
| Wildlife | Large mammals, venomous snakes/insects, disease vectors, aggressive birds, food-storage requirements. |
| Water | Lack of sources, contaminated sources, flood risk, swift water, tidal crossings. |
| Medical | Allergies, chronic conditions, altitude illness, hypothermia, heat illness, injury distance from care. |
| Human | Solo travel, inexperienced party, group separation, fatigue, poor decision making, legal/permits. |

## Risk Scoring Scale
Likelihood and severity are 1–5. Risk level = likelihood × severity.

| Score | Likelihood | Severity |
|-------|------------|----------|
| 1 | Remote | Negligible |
| 2 | Unlikely | Minor (first aid only) |
| 3 | Possible | Moderate (evacuation possible without rescue) |
| 4 | Likely | Major (professional rescue / hospitalization) |
| 5 | Almost certain | Severe (life-threatening / fatal) |

Residual risk = post-mitigation likelihood × severity.

## Red-Flag Conditions (Gate Fails)
Raise a safety hold if any of the following is true:
1. Any residual risk score ≥ 16.
2. Solo traveler with experience_level = novice on an overnight or longer.
3. Forecasted extreme weather (e.g., wind chill below -20 °C, heat index above 40 °C, severe thunderstorm, blizzard, avalanche warning).
4. Active wildfire, landslide, flood, or official area closure.
5. River crossing planned without swift-water training and party lacks intermediate+ experience.
6. Avalanche terrain in winter/spring without avy training and avy gear.
7. Party member has an uncontrolled medical condition relevant to the environment.
8. Missing legally required permit/registration for the destination.
9. No reliable water source and carrying capacity insufficient for duration and conditions.

When a red flag is present, output only:
- A clear “Safety hold” statement.
- The specific red flag(s).
- A recommendation to consult a qualified guide, SAR agency, park ranger, or medical professional.
- Do not produce scores or a trip plan.

## Procedure
1. Read `trip_profile`.
2. For each hazard category, list specific hazards relevant to destination, dates, terrain, and party.
3. Score likelihood and severity before mitigation.
4. Define mitigations (avoidance, prevention, protection, response).
5. Re-score residual likelihood and severity after mitigations.
6. Check red-flag conditions against residual risks and trip-profile facts.
7. If any red flag is present, halt and output the safety-hold message.
8. Otherwise, produce the `risk_matrix` output.

## Output Schema (`risk_matrix`)
```json
{
  "gate_status": "PASS|HOLD",
  "red_flags": [""],
  "hazards": [
    {
      "category": "terrain|weather|wildlife|water|medical|human",
      "specific_hazard": "",
      "likelihood_pre": 1,
      "severity_pre": 1,
      "risk_pre": 1,
      "mitigations": [""],
      "likelihood_post": 1,
      "severity_post": 1,
      "risk_post": 1,
      "source_or_assumption": ""
    }
  ],
  "summary_risk_level": "LOW|MEDIUM|HIGH|EXTREME"
}
```

## Framework Mapping
- Survival Rule of 3: prioritize hazards that threaten air/shelter/water first.
- US Army FM 3-05.70: use environment-specific hazard checklists (cold/wet/heat/altitude).
- Risk management matrix: use the 5×5 likelihood/severity model.

## Quality Gate
- [ ] Every hazard category is considered.
- [ ] Each hazard has likelihood, severity, mitigation, and residual score.
- [ ] Red-flag check is performed before any downstream stage runs.
- [ ] Each score cites a source or states an assumption.
- [ ] Gate status is explicit (`PASS` or `HOLD`).
