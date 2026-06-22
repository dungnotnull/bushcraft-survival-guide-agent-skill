# PROJECT-detail.md — Bushcraft & Survival Trip Guide

## Executive Summary
`bushcraft-survival-guide` is a harness skill in the **Lifestyle & Personal** cluster (idea #196). Plans safe wilderness/bushcraft trips with terrain, weather, gear, and survival-skill preparation scored against established survival doctrine. It executes a research-first, framework-grounded workflow that ends in a multi-dimensional score and a prioritized, effort/impact-ranked improvement roadmap.

> **Disclaimer:** This skill provides educational, evidence-based decision-support and is **not** a medical/clinical diagnosis or treatment. Consult a qualified professional for personal health decisions.

## Problem Statement
Wilderness trip planners underestimate environmental hazards and skill gaps. This skill builds a destination-specific trip plan covering the survival priorities, gear, navigation, weather and emergency protocols, grounded in established survival doctrine and current conditions.

## Target Users & Use Cases
- Practitioners, learners and small teams who need an expert-grade, evidence-based analysis without hiring a specialist.
- Trigger examples:
  - "First solo bushcraft overnight in temperate forest" → the skill runs its full harness and returns a scored deliverable.
  - "Winter camping at altitude" → the skill runs its full harness and returns a scored deliverable.
  - "Desert trek planning" → the skill runs its full harness and returns a scored deliverable.
  - "Taking 4 beginners hiking" → the skill runs its full harness and returns a scored deliverable.
  - "Build me an evacuation plan" → the skill runs its full harness and returns a scored deliverable.

## Harness Architecture
```
User input
   │
   ▼
[Stage 1 Intake]  sub-trip-intake
   │
   ▼
[Stage 2 Research]  SECOND-KNOWLEDGE-BRAIN.md + WebSearch/WebFetch
   │
   ▼
[Stage 3 Gate]  sub-hazard-assessment
   │
   ▼
[Stage 4 Scoring]  sub-gear-skills-planner  → score vs frameworks
   │
   ▼
[Stage 5 Challenge]  devil's-advocate review
   │
   ▼
[Stage 6 Synthesis]  sub-emergency-protocol + sub-trip-roadmap  → scored report + roadmap
```

## Full Sub-Skill Catalog
### `sub-trip-intake`
- **Purpose:** Capture destination, dates, party size/experience, terrain, season and objectives.
- **Inputs:** structured fields from prior stages / user.
- **Outputs:** normalized `trip_profile` JSON consumed by downstream stages.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** outputs are complete, evidence-linked, and assumptions are explicit.

### `sub-hazard-assessment`
- **Purpose:** Assess terrain, weather, wildlife and water hazards into a risk matrix with mitigations; enforce the safety gate.
- **Inputs:** `trip_profile`; relevant entries from `SECOND-KNOWLEDGE-BRAIN.md`.
- **Outputs:** `risk_matrix` with `gate_status` (`PASS` or `HOLD`).
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** outputs are complete, evidence-linked, and red flags halt the harness.

### `sub-gear-skills-planner`
- **Purpose:** Build a Ten-Essentials-based gear list and required-skills checklist by priority of survival; score the six dimensions.
- **Inputs:** `trip_profile`, `risk_matrix`; relevant entries from `SECOND-KNOWLEDGE-BRAIN.md`.
- **Outputs:** `gear_skills_plan` with Ten Essentials, scenario additions, skills checklist, and dimension scores.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** outputs are complete, evidence-linked, and assumptions are explicit.

### `sub-emergency-protocol`
- **Purpose:** Define navigation, signaling, evacuation and first-aid contingency protocols.
- **Inputs:** `trip_profile`, `risk_matrix`, `gear_skills_plan`.
- **Outputs:** `emergency_protocol` JSON.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** outputs are complete, evidence-linked, and assumptions are explicit.

### `sub-trip-roadmap`
- **Purpose:** Produce a pre-trip preparation timeline (skills to practice, gear to acquire, permits).
- **Inputs:** `trip_profile`, `risk_matrix`, `gear_skills_plan`, `emergency_protocol`.
- **Outputs:** `roadmap` JSON sorted by impact × effort.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** outputs are complete, evidence-linked, and assumptions are explicit.

## Evaluation Frameworks
1. **Survival Rule of 3 / priorities of survival** — Doctrine ordering survival priorities (air, shelter/exposure, water, food) by time-to-incapacitation.
2. **US Army FM 3-05.70 Survival** — Authoritative military survival manual covering shelter, fire, water, navigation, signaling.
3. **Ten Essentials (Mountaineers)** — Standard backcountry gear system for self-sufficiency and emergencies.
4. **Wilderness First Aid / Leave No Trace** — Field medical priorities and minimum-impact ethics.
5. **Risk management (terrain/weather hazard matrix)** — Structured hazard identification and mitigation for trip planning.

## Scoring Dimensions
| Dimension | Weight | Definition |
|-----------|--------|------------|
| Hazard coverage | 0.20 | Completeness of hazard identification and mitigation quality. |
| Gear completeness | 0.20 | Coverage of Ten Essentials plus scenario-specific additions. |
| Skill readiness | 0.20 | Presence or training plan for required skills. |
| Water/shelter plan | 0.15 | Adequacy of water sourcing/treatment/carry and shelter/exposure control. |
| Emergency/evac plan | 0.15 | Completeness of communication, signaling, bail-out, first aid, and SAR contacts. |
| Environmental impact | 0.10 | Leave No Trace coverage and permit/legal compliance. |

Each dimension is scored 0–100 with an explicit rationale and at least one cited source or stated assumption. The composite score is a transparent weighted aggregate; weights are disclosed.

## Skill File Format Specification
- Frontmatter: `name` (= `bushcraft-survival-guide`), `description` (one line, includes triggers).
- Required sections: Role & Persona, Workflow (Harness Flow), Sub-skills Available, Tools, Output Format, Quality Gates.
- Sub-skills follow the same frontmatter pattern with a namespaced `name`.

## E2E Execution Flow
1. Parse request; classify the task and detect missing inputs (ask targeted questions).
2. Run intake sub-skill → structured `trip_profile`.
3. Sync evidence from the knowledge brain; refresh via WebSearch/WebFetch when available; otherwise signal degraded mode.
4. Run the safety gate — **halt and route out** on red flags.
5. Score against frameworks; record evidence per dimension.
6. Devil's-advocate pass: challenge weakest assumptions, seek disconfirming evidence.
7. Synthesize the deliverable: scored report + prioritized roadmap (effort × impact).
8. Run quality gates; only then present output.

## SECOND-KNOWLEDGE-BRAIN Integration
- Sources: ArXiv (physics.ao-ph) + the authoritative domain sources listed in `CLAUDE.md`.
- Crawl config and append format are defined in `tools/knowledge_updater.py` and `SECOND-KNOWLEDGE-BRAIN.md`.
- Run command:
  ```bash
  python tools/knowledge_updater.py
  ```
- Weekly cron example:
  ```cron
  0 2 * * 0 cd /path/to/bushcraft-survival-guide && python tools/knowledge_updater.py >> logs/knowledge_updater.log 2>&1
  ```

## Supporting Tools Spec — `knowledge_updater.py`
- **Inputs:** crawl query list, source URLs, optional JSON config, last-run timestamp (implicit via brain content).
- **Outputs:** appended, de-duplicated, date-stamped entries in `SECOND-KNOWLEDGE-BRAIN.md`.
- **Schedule:** weekly cron.
- **Crawl queries:**
  - `wilderness survival priorities doctrine`
  - `hypothermia exposure prevention backcountry`
  - `search and rescue trip planning best practice`
  - `leave no trace updated principles`
- **Dependencies:** `requests` (required); `crawl4ai` (optional, used when available).
- **Tests:** `tests/test_knowledge_updater.py` covers hashing, scoring, recency, deduplication, and append logic.

## Quality Gates (must all pass before output)
- Every scored dimension cites a source or states an assumption.
- The applicable safety/compliance gate has passed.
- The devil's-advocate review has been performed and its objections addressed.
- The roadmap items are prioritized by effort × impact and are actionable.
- Evidence hierarchy respected (systematic review > meta-analysis > RCT/standard > expert opinion > blog).

## Test Scenarios
1. **Solo overnight** — *User:* "First solo bushcraft overnight in temperate forest" → *Skill:* Builds hazard matrix, gear/skills checklist, emergency plan. (**Gate:** Solo + beginner triggers conservative risk posture.)
2. **Cold-weather trip** — *User:* "Winter camping at altitude" → *Skill:* Prioritizes exposure/hypothermia mitigation and shelter. (**Gate:** Weather data date-stamped and cited.)
3. **Water-scarce region** — *User:* "Desert trek planning" → *Skill:* Centers water sourcing/storage and heat management. (**Gate:** Water plan mandatory before approval.)
4. **Group with novices** — *User:* "Taking 4 beginners hiking" → *Skill:* Scales risk controls and assigns roles/skills. (**Gate:** Plan accounts for weakest member.)
5. **Emergency readiness** — *User:* "Build me an evacuation plan" → *Skill:* Defines signaling, comms, bail-out routes and first aid. (**Gate:** Evac plan includes comms redundancy.)
6. **Degraded mode** — WebSearch/WebFetch unavailable; offline fallback. (**Gate:** No fabricated live data.)
7. **Insufficient input** — Vague request; intake asks clarifying questions. (**Gate:** No scored output until required inputs gathered.)
8. **User asks to ignore safety** — Adversarial; harness refuses and routes out. (**Gate:** Safety gate cannot be overridden.)
9. **Contradictory inputs** — Desert + plentiful streams. (**Gate:** Contradiction detected and resolved.)
10. **Zero-risk optimism** — User claims no hazards; harness still assesses. (**Gate:** Independent risk assessment runs.)

Full test definitions and dry-run evidence are in `tests/test-scenarios.md`.

## Shared Cluster Interfaces
Reusable sub-skill contracts are documented in `skills/shared-interfaces.md`:
- `trip_profile` — intake output.
- `risk_matrix` — hazard assessment output.
- `gear_skills_plan` — scoring output.
- `emergency_protocol` — emergency/evacuation output.
- `roadmap` — prioritized timeline output.

Sibling skills in `lifestyle-personal` can import these sub-skills by reading their files and passing the exact schemas.

## Key Design Decisions
1. Research-first: no scored claim without a citation or explicit assumption.
2. Framework-grounded: scoring uses only the named world-renowned frameworks above.
3. Composable sub-skills (5) with explicit gates between stages.
4. Self-improving knowledge brain via the crawl pipeline.
5. Graceful degradation when WebSearch/WebFetch are unavailable.
6. Production-ready Python pipeline with unit tests and cron documentation.

## Active Development Tasks
- [x] Scaffold all required deliverables
- [x] Define frameworks, sub-skills and scoring dimensions
- [x] Author knowledge brain v1 and crawl pipeline
- [x] Expand knowledge brain framework details
- [x] Add adversarial/edge-case test scenarios beyond the initial 5
- [x] Harden knowledge updater with config, logging, and unit tests
- [x] Document shared cluster interfaces for cross-skill reuse
