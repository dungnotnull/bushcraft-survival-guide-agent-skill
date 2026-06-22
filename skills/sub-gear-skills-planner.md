---
name: bushcraft-survival-guide__sub-gear-skills-planner
description: Sub-skill of bushcraft-survival-guide — Build a Ten-Essentials-based gear list and required-skills checklist, then score the six dimensions for the main harness.
---

## Purpose
Define the gear and skills needed for the trip, map them to the survival frameworks, and score the six scoring dimensions.

## Inputs
- `trip_profile` from `skills/sub-trip-intake.md`.
- `risk_matrix` from `skills/sub-hazard-assessment.md`.
- Evidence from `SECOND-KNOWLEDGE-BRAIN.md` and live sources.

## Ten Essentials Categories
For each category, decide whether an item is required, who carries it, and its status. Scenario-specific additions go in a separate list.

| Category | Baseline items |
|----------|----------------|
| Navigation | Map (paper), compass, GPS device/app, route plan. |
| Headlamp | Headlamp + spare batteries (or known battery life > 2× trip duration). |
| Sun protection | Sunglasses, sunscreen, lip balm, hat with brim. |
| First aid | First-aid kit sized to party and trip; include blister, wound, allergy, and trauma basics. |
| Knife/tools | Knife/multi-tool, repair tape/zip ties/paracord, fire starter. |
| Fire | Waterproof matches/lighter, fire starter, stove + fuel if cooking required. |
| Shelter | Tent/tarp/bivy, sleeping bag rated for expected low, sleeping pad. |
| Extra food | Calories ≥ planned meals + 1 extra day for emergencies. |
| Extra water | Carry capacity + treatment method; plan for worst-case source failure. |
| Extra clothes | Layers for expected and 10 °C below forecast low; rain/wind shell. |

## Scenario-Specific Additions
Add items based on `trip_profile.terrain` and `risk_matrix`:
- **Alpine/winter**: avalanche transceiver, probe, shovel, ice axe, crampons, snow goggles, warmer sleep system.
- **Desert/heat**: extra water capacity, electrolytes, sun umbrella, light-colored loose clothing, heat-reflective shelter.
- **Coastal**: tide tables, waterproof storage, flotation consideration, route above high tide.
- **Jungle**: bug net, permethrin-treated clothing, hammock/tarp shelter, water treatment redundancy.
- **Solo**: redundant critical items, satellite messenger/PLB, detailed itinerary left with trusted contact.
- **Group with novices**: extra first-aid depth, spare headlamps, clear role assignments, conservative turn-around triggers.

## Required Skills Checklist
For each skill, assign a priority (P1–P3) and verify the party possesses it or has a plan to acquire it before the trip.

| Skill | Priority | Evidence / How to verify |
|-------|----------|--------------------------|
| Map/compass navigation | P1 | Self-test or course record. |
| Route finding / off-trail travel | P1–P2 | Experience log or guided practice. |
| Shelter setup in expected conditions | P1 | Demonstration or recent practice. |
| Fire starting with available materials | P1–P2 | Practice in similar conditions. |
| Water sourcing and treatment | P1 | Knowledge of local sources and filter/chemical use. |
| First aid / CPR / WFR | P2–P3 | Certification card or training plan. |
| Risk-aware decision making / turnaround triggers | P1 | Pre-trip briefing and agreed signals. |
| Leave No Trace practices | P1–P2 | Knowledge check or course. |
| Terrain-specific skill (river crossing, avalanche, rope, etc.) | P1–P3 | Training/certification for the specific hazard. |

## Dimension Scoring
Score each dimension 0–100 using the rubric in `skills/main.md`. Record rationale and source/assumption for every score.

| Dimension | Weight | Guidance |
|-----------|--------|----------|
| Hazard coverage | 0.20 | Based on `risk_matrix` completeness and mitigation quality. |
| Gear completeness | 0.20 | Percentage of required Ten Essentials + scenario additions covered. |
| Skill readiness | 0.20 | Percentage of required skills present or with a training plan before trip. |
| Water/shelter plan | 0.15 | Adequacy of water sourcing, treatment, carry capacity, shelter, and sleep system for forecast. |
| Emergency/evac plan | 0.15 | Completeness of communication, signaling, bail-out, first aid, and SAR contacts. |
| Environmental impact | 0.10 | Leave No Trace coverage and permit/legal compliance. |

Composite = Σ(score × weight), rounded to one decimal.

## Procedure
1. Read `trip_profile` and `risk_matrix`.
2. Build the Ten Essentials checklist; mark each item required/optional/N/A and its status (packed/missing/planned/N/A).
3. Add scenario-specific items derived from the risk matrix.
4. Build the required skills checklist; mark present / training planned / gap.
5. Score each dimension with rationale and source/assumption.
6. Compute composite score and confidence.
7. Return the `gear_skills_plan` output.

## Output Schema (`gear_skills_plan`)
```json
{
  "ten_essentials": [
    { "category": "", "items": [""], "required": true, "status": "packed|missing|planned|N/A", "carrier": "", "rationale": "" }
  ],
  "scenario_additions": [
    { "item": "", "trigger": "", "status": "packed|missing|planned|N/A", "rationale": "" }
  ],
  "skills_checklist": [
    { "skill": "", "priority": "P1|P2|P3", "status": "present|training_planned|gap", "verification": "", "deadline": "YYYY-MM-DD" }
  ],
  "dimension_scores": [
    { "dimension": "", "score": 0, "weight": 0.0, "weighted": 0.0, "rationale": "", "source_or_assumption": "" }
  ],
  "composite_score": 0.0,
  "confidence": "High|Medium|Low",
  "assumptions": [""]
}
```

## Framework Mapping
- Ten Essentials (Mountaineers): baseline gear categories.
- Survival Rule of 3: prioritize shelter, water, and fire gear/skills over food and comfort.
- US Army FM 3-05.70: environment-specific survival priorities.
- Leave No Trace: minimum-impact gear choices and waste management.

## Quality Gate
- [ ] Ten Essentials checklist covers all ten categories.
- [ ] Scenario-specific additions are tied to hazards in `risk_matrix`.
- [ ] Each required skill has a priority, status, and verification path.
- [ ] Every dimension score cites a source or assumption.
- [ ] Composite and confidence are computed and disclosed.
