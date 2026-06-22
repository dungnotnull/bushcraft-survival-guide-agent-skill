# CLAUDE.md — Bushcraft & Survival Trip Guide

**Skill name:** `bushcraft-survival-guide`
**Source idea:** #196 (ideas.md)
**Cluster:** Lifestyle & Personal (`lifestyle-personal`)
**Tagline:** Plans safe wilderness/bushcraft trips with terrain, weather, gear, and survival-skill preparation scored against established survival doctrine.
**Current phase:** Phase 5 — Integration & Cross-Skill Wiring ✅ Complete

## Problem This Skill Solves
Wilderness trip planners underestimate environmental hazards and skill gaps. This skill builds a destination-specific trip plan covering the survival priorities, gear, navigation, weather and emergency protocols, grounded in established survival doctrine and current conditions.

## Harness Flow Summary
1. **Intake** → `skills/sub-trip-intake.md` gathers structured inputs.
2. **Research / evidence sync** → consult `SECOND-KNOWLEDGE-BRAIN.md`; refresh via `WebSearch`/`WebFetch` when available.
3. **Gate** → safety screen (`skills/sub-hazard-assessment.md`) runs before analysis.
4. **Analysis / scoring** → `skills/sub-gear-skills-planner.md` scores against the named frameworks.
5. **Challenge** → devil's-advocate review stress-tests assumptions and evidence.
6. **Synthesize** → `skills/sub-emergency-protocol.md` produces the emergency protocol and `skills/sub-trip-roadmap.md` produces the prioritized roadmap.

**Safety gate:** `skills/sub-hazard-assessment.md` MUST run before any guidance is produced. Red-flag findings route the user to a qualified professional; this skill is decision-support, not a substitute for professional care.

## Sub-skills
- `skills/sub-trip-intake.md` — Capture destination, dates, party size/experience, terrain, season and objectives.
- `skills/sub-hazard-assessment.md` — Assess terrain, weather, wildlife and water hazards into a risk matrix with mitigations; enforces the safety gate.
- `skills/sub-gear-skills-planner.md` — Build a Ten-Essentials-based gear list and required-skills checklist by priority of survival; scores the six dimensions.
- `skills/sub-emergency-protocol.md` — Define navigation, signaling, evacuation and first-aid contingency protocols.
- `skills/sub-trip-roadmap.md` — Produce a pre-trip preparation timeline (skills to practice, gear to acquire, permits).

## Shared Cluster Interfaces
Cross-skill reuse contracts are documented in `skills/shared-interfaces.md`. Other `lifestyle-personal` skills may reuse the intake, hazard matrix, scoring, emergency protocol, and roadmap sub-skills by reading their exact schemas.

## Evaluation Frameworks (world-renowned, citable)
- **Survival Rule of 3 / priorities of survival** — Doctrine ordering survival priorities (air, shelter/exposure, water, food) by time-to-incapacitation.
- **US Army FM 3-05.70 Survival** — Authoritative military survival manual covering shelter, fire, water, navigation, signaling.
- **Ten Essentials (Mountaineers)** — Standard backcountry gear system for self-sufficiency and emergencies.
- **Wilderness First Aid / Leave No Trace** — Field medical priorities and minimum-impact ethics.
- **Risk management (terrain/weather hazard matrix)** — Structured hazard identification and mitigation for trip planning.

## Scoring Dimensions
| Dimension | Weight |
|-----------|--------|
| Hazard coverage | 0.20 |
| Gear completeness | 0.20 |
| Skill readiness | 0.20 |
| Water/shelter plan | 0.15 |
| Emergency/evac plan | 0.15 |
| Environmental impact | 0.10 |

Composite = Σ(score × weight). Every dimension requires a cited source or explicit assumption.

## Tools Required
- `WebSearch`, `WebFetch` — live evidence and trend updates (graceful degradation to the knowledge brain when unavailable).
- `Read`, `Write` — load the knowledge brain; emit the deliverable.
- `Bash` — run `tools/knowledge_updater.py` (crawl4ai/requests pipeline).

## Knowledge Sources
- **ArXiv / academic categories:** physics.ao-ph
- [US Army survival field manuals](https://armypubs.army.mil/) — Authoritative survival doctrine.
- [NOAA / national weather services](https://www.weather.gov/) — Forecast and severe-weather data for destination.
- [Leave No Trace](https://lnt.org/) — Minimum-impact backcountry ethics.
- [Wilderness Medical Society](https://wms.org/) — Wilderness first-aid guidelines.
- [USGS topographic maps](https://www.usgs.gov/) — Terrain and navigation data.

## Supporting Tools
- `tools/knowledge_updater.py` — arXiv + domain-source + optional WebSearch pipeline that grows `SECOND-KNOWLEDGE-BRAIN.md` (recommended weekly cron).
- `tools/requirements.txt` — runtime dependencies for the updater.
- `tests/test_knowledge_updater.py` — unit tests for the updater's hashing, scoring, deduplication, and append logic.

## Active Development Tasks
- [x] Scaffold all required deliverables
- [x] Define frameworks, sub-skills and scoring dimensions
- [x] Author knowledge brain v1 and crawl pipeline
- [x] Expand knowledge brain framework details and harden updater
- [x] Add adversarial/edge-case test scenarios beyond the initial 5
- [x] Document shared cluster interfaces for reuse

## Related Root Docs
- `PROJECT-detail.md` — full technical spec
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — phase roadmap (all phases complete)
- `SECOND-KNOWLEDGE-BRAIN.md` — living domain knowledge base
- `skills/shared-interfaces.md` — cross-skill reuse contracts
