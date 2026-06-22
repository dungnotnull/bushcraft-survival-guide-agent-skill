---
name: bushcraft-survival-guide__sub-trip-intake
description: Sub-skill of bushcraft-survival-guide — Capture destination, dates, party size/experience, terrain, season, objectives, and constraints; validate inputs and produce a normalized trip_profile record.
---

## Purpose
Capture all inputs needed to plan, score, and prepare a wilderness/bushcraft trip. Request missing required fields; do not assume them.

## Inputs
- Raw user request (free text).
- Prior conversation context (if any).
- Optional evidence from `SECOND-KNOWLEDGE-BRAIN.md` to help interpret destination/terrain.

## Required Fields
| Field | Description | Why required |
|-------|-------------|--------------|
| destination | Country/region/area and named trail or coordinates if known. | Drives terrain, weather, permit, and hazard research. |
| dates | Start and end dates (or date range) of the trip. | Drives weather windows, daylight, seasonal hazards. |
| duration_nights | Number of nights in the field. | Drives shelter, sleep system, food, and water planning. |
| party_size | Integer count of people. | Drives gear scaling and group risk. |
| experience_level | Lowest experience level in the party: novice / intermediate / advanced / expert. | Determines conservative risk posture and skill gaps. |
| terrain_type | Primary terrain: forest / alpine / desert / coastal / jungle / mixed / other. | Drives hazard categories and gear. |
| season | Target season: spring / summer / fall / winter. | Drives weather and daylight assumptions. |
| objectives | Primary activity goals: overnight camping / multi-day trek / bushcraft practice / summit / photography / other. | Drives gear/skills emphasis. |

## Optional Fields
| Field | Default handling |
|-------|------------------|
| specific_route | Ask if known; otherwise leave blank. |
| water_availability | Ask if known; otherwise mark “unknown—assumed carry/treat all water.” |
| expected_weather | Ask if user has a forecast; otherwise mark “to be refreshed via WebSearch/WebFetch.” |
| medical_considerations | Ask about conditions/medications/allergies; default “none declared.” |
| group_composition | Adults/minors/pets; default “adults only.” |
| budget_constraints | Ask if gear purchase budget matters; default “not specified.” |
| permit_status | Ask if required permits are obtained; default “unknown.” |

## Procedure
1. Parse the user request and map explicit values to the fields above.
2. Identify missing required fields.
3. Ask the user targeted clarifying questions, one to three at a time, grouped logically (who/where/when/what/why/risks).
4. Normalize answers into the output schema below.
5. If the user provides vague or contradictory answers, flag them and ask again before proceeding.
6. Attach one evidence link or assumption statement to every material claim in the profile (e.g., terrain classification).

## Output Schema (`trip_profile`)
Return a structured record. Use JSON-like markdown or a table; never return prose-only answers.

```json
{
  "destination": { "name": "", "country": "", "coordinates": "optional", "notes": "" },
  "dates": { "start": "YYYY-MM-DD", "end": "YYYY-MM-DD", "duration_nights": 0, "season": "" },
  "party": { "size": 0, "experience_level": "novice|intermediate|advanced|expert", "composition": "adults only|minors|pets|mixed", "medical_considerations": "" },
  "terrain": { "primary": "forest|alpine|desert|coastal|jungle|mixed|other", "route": "", "water_availability": "" },
  "objectives": [""],
  "constraints": { "budget": "", "permits": "", "expected_weather": "", "legal_restrictions": "" },
  "assumptions": [""],
  "evidence": ["source_name: url_or_assumption_note"]
}
```

## Framework Mapping
- Apply the Survival Rule of 3 to prioritize questions when inputs are sparse: first confirm shelter/exposure exposure, then water, then food.
- Use US Army FM 3-05.70 to identify environment-specific hazards for the stated terrain.
- Use Leave No Trace to note expected regulations/permits for the destination.

## Quality Gate
- [ ] All required fields are present or explicitly requested.
- [ ] No required field is assumed without user confirmation.
- [ ] Each material claim links to evidence or is marked as an assumption.
- [ ] Output is structured (JSON or table), not prose-only.
