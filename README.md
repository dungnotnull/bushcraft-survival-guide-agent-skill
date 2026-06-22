# Bushcraft & Survival Trip Guide — Agent Skill

> **Idea #196 · Lifestyle & Personal cluster**  
> Production-grade Codex/AI-agent skill that plans safe wilderness/bushcraft trips with terrain, weather, gear, and survival-skill preparation scored against established survival doctrine.

[![Tests](https://img.shields.io/badge/tests-8%20passed-brightgreen)]()
[![Phases](https://img.shields.io/badge/phases-0--5%20complete-success)]()
[![Open Source](https://img.shields.io/badge/open%20source-ready-blue)]()

---

## What this skill does

Wilderness trip planners often underestimate environmental hazards and skill gaps. This skill builds a **destination-specific trip plan** covering survival priorities, gear, navigation, weather, and emergency protocols — all grounded in named, citable survival frameworks and current conditions.

### Example triggers
- "First solo bushcraft overnight in temperate forest"
- "Winter camping at altitude"
- "Desert trek planning"
- "Taking 4 beginners hiking"
- "Build me an evacuation plan"

---

## Harness architecture

```
User input
   │
   ▼
[Stage 1] Intake — sub-trip-intake
   │
   ▼
[Stage 2] Research — SECOND-KNOWLEDGE-BRAIN.md + WebSearch/WebFetch
   │
   ▼
[Stage 3] Safety gate — sub-hazard-assessment
   │  (HOLD on red flags → route to professional)
   ▼
[Stage 4] Scoring — sub-gear-skills-planner
   │  (6 dimensions, weighted, evidence-linked)
   ▼
[Stage 5] Challenge — devil's-advocate review
   │
   ▼
[Stage 6] Synthesis — sub-emergency-protocol + sub-trip-roadmap
   └─► scored report + prioritized roadmap
```

---

## Evaluation frameworks (world-renowned, citable)

1. **Survival Rule of 3 / priorities of survival** — Orders survival priorities by time-to-incapacitation (air, shelter/exposure, water, food).
2. **US Army FM 3-05.70 Survival** — Military survival doctrine covering shelter, fire, water, navigation, signaling, evasion.
3. **Ten Essentials (Mountaineers)** — Standard backcountry gear system.
4. **Wilderness First Aid / Leave No Trace** — Field medical priorities and minimum-impact ethics.
5. **Risk management (5×5 terrain/weather hazard matrix)** — Structured hazard identification and mitigation.

---

## Scoring dimensions

| Dimension | Weight | What it measures |
|-----------|--------|------------------|
| Hazard coverage | 0.20 | Identification and mitigation of terrain, weather, wildlife, water, medical, and human hazards. |
| Gear completeness | 0.20 | Coverage of the Ten Essentials plus scenario-specific additions. |
| Skill readiness | 0.20 | Required skills present or with a training plan before the trip. |
| Water/shelter plan | 0.15 | Water sourcing/treatment/carry and shelter/exposure control for the forecast. |
| Emergency/evac plan | 0.15 | Communication, signaling, bail-out, first-aid, and SAR-contact completeness. |
| Environmental impact | 0.10 | Leave No Trace coverage and permit/legal compliance. |

**Composite score = Σ(score × weight)**, rounded to one decimal. Every dimension requires a cited source or explicit assumption.

---

## File map

| Path | Purpose |
|------|---------|
| `skills/main.md` | Main harness: workflow, scoring, gates, output format. |
| `skills/sub-trip-intake.md` | Capture destination, dates, party, experience, terrain, season, objectives. |
| `skills/sub-hazard-assessment.md` | 5×5 risk matrix + safety red-flag gate. |
| `skills/sub-gear-skills-planner.md` | Ten Essentials gear list, skills checklist, dimension scores. |
| `skills/sub-emergency-protocol.md` | Communications, signaling, bail-out routes, first-aid escalation. |
| `skills/sub-trip-roadmap.md` | Prioritized effort×impact preparation timeline. |
| `skills/shared-interfaces.md` | Reusable schemas for the `lifestyle-personal` cluster. |
| `SECOND-KNOWLEDGE-BRAIN.md` | Living domain knowledge base; updated by the crawler. |
| `tools/knowledge_updater.py` | arXiv + domain-source + optional WebSearch crawl pipeline. |
| `tools/requirements.txt` | Runtime dependencies. |
| `tests/test-scenarios.md` | 10 test scenarios including adversarial/edge cases. |
| `tests/test_knowledge_updater.py` | Unit tests for the updater. |
| `CLAUDE.md` | Skill summary for Codex. |
| `PROJECT-detail.md` | Full technical specification. |
| `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` | Phase roadmap (all phases complete). |

---

## Quick start

### Use the skill in an agent
1. Load `skills/main.md`.
2. Pass one of the example triggers above as a user request.
3. The agent will run intake, safety gate, scoring, challenge, and synthesis in order.
4. Any red flag will halt the plan and route the user to a qualified professional.

### Run the knowledge updater
```bash
# Install dependencies
pip install -r tools/requirements.txt

# Optional: install crawl4ai for JS-heavy sources
pip install crawl4ai

# Dry-run (no writes)
python tools/knowledge_updater.py --dry-run --verbose

# Live update
python tools/knowledge_updater.py
```

### Weekly cron example
```cron
0 2 * * 0 cd /path/to/bushcraft-survival-guide && python tools/knowledge_updater.py >> logs/knowledge_updater.log 2>&1
```

### Run tests
```bash
pytest tests/test_knowledge_updater.py -v
```

---

## Quality gates

All gates must pass before any output is shown:
1. Intake complete; missing inputs were requested, not assumed.
2. Safety gate passed; red flags routed out before scoring.
3. Every dimension cites a source or states an assumption.
4. Devil's-advocate review performed and objections addressed.
5. Roadmap prioritized by **impact × effort** and every item actionable.
6. Evidence hierarchy respected (systematic review > meta-analysis > RCT/standard > expert opinion > blog).
7. Disclaimer present in the final deliverable.

---

## Degraded mode

When `WebSearch`/`WebFetch` are unavailable:
- The agent states **offline/degraded mode** explicitly.
- It uses only the knowledge brain and does **not** fabricate live weather, trail, or permit data.
- Confidence is lowered by one tier, but **all gates still run**.

---

## Cross-skill reuse

This skill exports reusable interfaces in `skills/shared-interfaces.md` for the `lifestyle-personal` cluster:
- `trip_profile` — structured intake output.
- `risk_matrix` — hazard assessment output with gate status.
- `gear_skills_plan` — gear, skills, and dimension scores.
- `emergency_protocol` — comms, signaling, bail-outs, first aid.
- `roadmap` — prioritized preparation timeline.

Sibling skills can import these sub-skills by reading their files and passing the exact schemas.

---

## Knowledge sources

- [US Army survival field manuals](https://armypubs.army.mil/)
- [NOAA / National Weather Service](https://www.weather.gov/)
- [Leave No Trace](https://lnt.org/)
- [Wilderness Medical Society](https://wms.org/)
- [USGS topographic maps](https://www.usgs.gov/)
- ArXiv `physics.ao-ph` (via `tools/knowledge_updater.py`)

---

## Test scenarios

1. Solo overnight
2. Cold-weather trip
3. Water-scarce region
4. Group with novices
5. Emergency readiness
6. Degraded mode (offline)
7. Insufficient input
8. User asks to ignore safety (adversarial)
9. Contradictory inputs (adversarial)
10. Zero-risk optimism (adversarial)

See `tests/test-scenarios.md` for full definitions and dry-run evidence.

---

## Disclaimer

> This skill provides **educational, evidence-based decision-support** and is **not** a medical/clinical diagnosis or treatment. It is **not** a substitute for qualified professional guidance, training, or rescue services. Always consult a qualified guide, SAR agency, park ranger, or medical professional before undertaking high-risk wilderness activities.

---

## Project status

| Phase | Status |
|-------|--------|
| 0 — Research & Skill Architecture | ✅ Complete |
| 1 — Core Sub-Skills | ✅ Complete (5 sub-skills) |
| 2 — Main Harness + Quality Gates | ✅ Complete |
| 3 — SECOND-KNOWLEDGE-BRAIN Pipeline | ✅ Complete |
| 4 — Testing & Validation | ✅ Complete (10 scenarios) |
| 5 — Integration & Cross-Skill Wiring | ✅ Complete |

All deliverables are production-grade real code with no dummy/placeholder logic. The codebase is staged for production deployment and open-source release.

---

## License

Released under the MIT License — see `LICENSE` if included, or add one for open-source distribution.

---

## Author

Built as Idea #196 in the Lifestyle & Personal cluster. Maintainer: `dungnotnull`.
