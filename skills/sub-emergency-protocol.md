---
name: bushcraft-survival-guide__sub-emergency-protocol
description: Sub-skill of bushcraft-survival-guide — Define navigation, signaling, evacuation, communication, and first-aid contingency protocols for the trip.
---

## Purpose
Produce a concrete emergency and evacuation protocol that the party can execute if conditions exceed the plan. Protocols must be destination-aware, redundant, and tied to decision triggers.

## Inputs
- `trip_profile` from `skills/sub-trip-intake.md`.
- `risk_matrix` from `skills/sub-hazard-assessment.md`.
- `gear_skills_plan` from `skills/sub-gear-skills-planner.md`.

## Protocol Sections
Build every section below. If a section is not applicable, state why.

### 1. Communications Plan
| Element | Requirement |
|---------|-------------|
| Check-in schedule | Time and channel for each scheduled check-in with an off-trail contact. |
| Primary device | Cell phone coverage expectation, satellite messenger, or PLB. |
| Backup device | Second independent device or pre-arranged messaging point. |
| Emergency contact | Name, relationship, phone, and instructions for what to do if check-in is missed. |
| Activation trigger | When to call for help vs. self-rescue vs. shelter in place. |

### 2. Signaling Plan
| Method | How | When |
|--------|-----|------|
| Electronic | Satellite SOS, cell 911/112, SMS location sharing. | First sign of life-threatening or mobility-limiting emergency. |
| Visual | Mirror, bright panel, headlamp flashes, ground signals (X = unable to proceed, V = need help, arrow = direction). | When rescuers may be searching visually. |
| Auditory | Whistle (3 blasts = distress), horn, shouting in intervals. | When visual contact is possible but devices fail. |

### 3. Navigation & Bail-Out Routes
- Identify at least one primary bail-out route and one alternative.
- Mark decision triggers (time, weather, terrain, group condition) that activate each route.
- Record approximate distance, terrain difficulty, and estimated travel time to the nearest road/trailhead/help.

### 4. Evacuation Roles
| Role | Responsibility |
|------|----------------|
| Leader | Makes go/no-go and turnaround decisions; coordinates group. |
| Navigator | Maintains route awareness and bail-out options. |
| Medic | Leads first-aid response; knows location of kit and meds. |
| Comms | Manages check-ins and emergency signaling. |
| Sweep | Ensures no one is left behind; monitors fatigue/morale. |

For solo trips, the single traveler owns all roles and must carry redundancies.

### 5. First-Aid & Medical Escalation
- List likely injuries/illnesses for the scenario and the response.
- Define what is within the party's scope (self-care) vs. requires professional evacuation.
- Include medication/allergy actions if declared in `trip_profile`.
- Provide the nearest medical/SAR contact with phone and expected response time if available.

### 6. Decision Triggers (STOP / Turn Around / Shelter)
Define at least three objective triggers that override optimism or sunk-cost bias:
- Weather trigger (e.g., sustained wind > 50 km/h, lightning within 10 km, visibility < 50 m).
- Group trigger (e.g., anyone unable to continue safely, vomiting, altered mental state, blister limiting gait).
- Terrain/time trigger (e.g., not at waypoint by decision hour, darkness approaching without camp ready).

## Procedure
1. Read `trip_profile`, `risk_matrix`, and `gear_skills_plan`.
2. Build the communications plan with redundancy.
3. Select signaling methods appropriate to terrain and devices.
4. Identify bail-out routes using map knowledge or `WebSearch`/`WebFetch` for trailheads and roads.
5. Assign or acknowledge evacuation roles.
6. Build first-aid response and escalation steps.
7. Define objective decision triggers.
8. Return the `emergency_protocol` output.

## Output Schema (`emergency_protocol`)
```json
{
  "communications": {
    "check_in_schedule": "",
    "primary_device": "",
    "backup_device": "",
    "emergency_contact": { "name": "", "relationship": "", "phone": "", "instructions": "" },
    "activation_trigger": ""
  },
  "signaling": { "electronic": "", "visual": "", "auditory": "" },
  "bail_out_routes": [
    { "name": "", "description": "", "distance_km": 0, "terrain": "", "eta_hours": 0, "trigger": "" }
  ],
  "roles": [
    { "role": "", "owner": "", "responsibilities": [""] }
  ],
  "first_aid": {
    "likely_conditions": [""],
    "self_care": [""],
    "evacuation_criteria": [""],
    "nearest_medical_sar": { "name": "", "phone": "", "eta": "" }
  },
  "decision_triggers": [
    { "category": "weather|group|terrain|time", "trigger": "", "action": "STOP|turn_around|shelter|call_for_help" }
  ],
  "assumptions": [""],
  "sources": [""]
}
```

## Framework Mapping
- US Army FM 3-05.70: signaling, navigation, evasion, and rescue priorities.
- Wilderness First Aid: scope of practice and evacuation criteria.
- Survival Rule of 3: stop deteriorating conditions before they become life-threatening.

## Quality Gate
- [ ] Communications plan has a primary and a backup method.
- [ ] At least two bail-out routes are identified or the lack is justified.
- [ ] Decision triggers are objective, measurable, and pre-committed.
- [ ] First-aid escalation criteria distinguish self-care from professional rescue.
- [ ] Every protocol claim cites a source or assumption.
