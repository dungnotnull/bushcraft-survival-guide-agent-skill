---
name: bushcraft-survival-guide__sub-trip-roadmap
description: Sub-skill of bushcraft-survival-guide — Produce a prioritized, effort/impact-ranked pre-trip preparation timeline with owners and deadlines.
---

## Purpose
Convert the gaps identified by scoring and emergency planning into a concrete, prioritized action list. Higher impact × effort items come first.

## Inputs
- `trip_profile` from `skills/sub-trip-intake.md`.
- `risk_matrix` from `skills/sub-hazard-assessment.md`.
- `gear_skills_plan` from `skills/sub-gear-skills-planner.md`.
- `emergency_protocol` from `skills/sub-emergency-protocol.md`.

## Timeline Baseline
Use trip start date to calculate deadlines. Assume today is the current date if not provided.

| Time before trip | Typical actions |
|------------------|-----------------|
| > 8 weeks | Major gear purchases, skills courses (WFA, avy, navigation), permit applications. |
| 4–8 weeks | Scenario-specific gear acquisition, group briefing, route research, fitness prep. |
| 1–4 weeks | Gear shakedown, skills practice, final weather watch, first-aid refresh, menu/water plan. |
| 24–72 hours | Pack, charge devices, share itinerary, confirm check-in contact, print maps, check alerts. |
| Day-of | Weather check, gear check, safety briefing, activate check-in schedule. |

## Effort & Impact Scoring
Each action receives an impact (1–5) and effort (1–5) score. Priority = impact × effort.

| Impact | Effort | Priority |
|--------|--------|----------|
| 5 = eliminates a red-flag or life-safety gap | 1 = trivial (< 1 hour) | 25 = highest |
| 4 = removes a major gap | 2 = easy (1–4 hours) | 16–24 = very high |
| 3 = noticeable improvement | 3 = moderate (half day) | 12–15 = high |
| 2 = minor improvement | 4 = substantial (1–2 days) | 6–10 = medium |
| 1 = nice-to-have | 5 = major (multi-day/course) | 1–5 = lower |

Sort descending by priority. When two items tie, sort by effort ascending (lower effort first).

## Action Categories
Derive actions from the inputs:
- **Gear**: acquire, repair, test, or carry missing items.
- **Skills**: learn, practice, or certify required skills.
- **Planning**: permits, reservations, route printouts, weather monitoring.
- **Health/fitness**: condition, vaccinations, medication planning.
- **Group**: briefings, role assignments, emergency contact setup.

## Procedure
1. Read `trip_profile`, `risk_matrix`, `gear_skills_plan`, and `emergency_protocol`.
2. List every gap from `gear_skills_plan` (missing gear, skills gaps, low scores).
3. List every emergency-preparedness gap (missing comms backup, undefined bail-out, etc.).
4. Convert each gap into one or more actionable items with owner and deadline.
5. Score impact and effort for each item.
6. Compute priority = impact × effort and sort descending.
7. Return the `roadmap` output.

## Output Schema (`roadmap`)
```json
{
  "trip_start": "YYYY-MM-DD",
  "actions": [
    {
      "rank": 1,
      "action": "",
      "category": "gear|skills|planning|health|group",
      "impact": 5,
      "effort": 1,
      "priority": 5,
      "owner": "",
      "deadline": "YYYY-MM-DD",
      "rationale": "",
      "source_or_assumption": ""
    }
  ],
  "pre_trip_checklist": {
    "weeks_8_plus": [""],
    "weeks_4_to_8": [""],
    "weeks_1_to_4": [""],
    "hours_24_to_72": [""],
    "day_of": [""]
  },
  "critical_path": ["action_ids_or_names"],
  "assumptions": [""]
}
```

## Framework Mapping
- Risk management: prioritize mitigations that reduce the highest residual risks.
- Survival Rule of 3: prioritize shelter, water, and safety-critical actions before comfort.
- Leave No Trace: include permit and low-impact planning actions.

## Quality Gate
- [ ] Every gap from scoring has at least one corresponding action.
- [ ] Each action has impact, effort, priority, owner, and deadline.
- [ ] Roadmap is sorted descending by impact × effort.
- [ ] Critical path (items that block the trip) is identified.
- [ ] No action is vague; each is specific and verifiable.
