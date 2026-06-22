# SECOND-KNOWLEDGE-BRAIN.md — Bushcraft & Survival Trip Guide

> Self-improving domain knowledge base for `bushcraft-survival-guide` (idea #196). Grown by `tools/knowledge_updater.py`.

## Core Concepts & Frameworks

### Survival Rule of 3 / priorities of survival
Doctrine ordering survival priorities by time-to-incapacitation:
1. Air / oxygen (minutes)
2. Shelter / exposure control (hours in extreme cold/heat)
3. Water (days)
4. Food (weeks)

Use this ordering to decide which gear and skills receive priority when resources or time are limited.

### US Army FM 3-05.70 Survival
Authoritative military survival manual covering:
- Personal camouflage and evasion
- Shelters (natural and improvised)
- Fire starting, management, and uses
- Water sourcing, treatment, and conservation
- Navigation (map, compass, terrain association)
- Signaling (ground-to-air, electronic, audible)
- Recovery and rescue
- Health and first aid in austere environments

### Ten Essentials (Mountaineers)
Standard backcountry gear system for self-sufficiency and emergencies:
1. Navigation
2. Headlamp
3. Sun protection
4. First aid
5. Knife / repair kit
6. Fire
7. Shelter
8. Extra food
9. Extra water
10. Extra clothes

### Wilderness First Aid / Leave No Trace
- Wilderness First Aid: extended care, evacuation decision making, environmental injuries, wound and fracture management, medical-legal scope of practice.
- Leave No Trace seven principles: plan ahead and prepare, travel and camp on durable surfaces, dispose of waste properly, leave what you find, minimize campfire impacts, respect wildlife, be considerate of others.

### Risk management (terrain/weather hazard matrix)
Structured hazard identification using likelihood × severity. Mitigations follow the hierarchy:
1. Eliminate the hazard (change route, date, or objective)
2. Substitute a lower-risk option
3. Engineer controls (gear, route plan, check-ins)
4. Administrative controls (training, briefings, turn-around triggers)
5. Personal protective equipment (PPE)

## Key Research Papers

| Title | Authors | Year | Venue | Link | Relevance |
|-------|---------|------|-------|------|-----------|
| *(Populated automatically by `tools/knowledge_updater.py`; see the Knowledge Update Log below for the latest crawl.) | — | — | — | — | — |

The crawl pipeline populates this table from ArXiv (physics.ao-ph) and the authoritative sources below, ranked by recency × relevance.

## State-of-the-Art Methods & Tools
- Apply the frameworks above as the scoring backbone.
- Prefer the highest available evidence tier: systematic review > meta-analysis > RCT/standard/guideline > expert opinion > blog/unverified.
- Refresh trend-sensitive figures (weather, trail conditions, fire restrictions, permit rules) at analysis time via `WebSearch`/`WebFetch`.
- Use the 5×5 risk matrix (likelihood × severity) for every hazard category.

## Authoritative Data Sources
| Source | Why it matters |
|--------|----------------|
| [US Army survival field manuals](https://armypubs.army.mil/) | Authoritative survival doctrine. |
| [NOAA / National Weather Service](https://www.weather.gov/) | Forecast and severe-weather data for destination. |
| [Leave No Trace](https://lnt.org/) | Minimum-impact backcountry ethics. |
| [Wilderness Medical Society](https://wms.org/) | Wilderness first-aid guidelines. |
| [USGS topographic maps](https://www.usgs.gov/) | Terrain and navigation data. |

## Analytical Frameworks (used for scoring)
- **Survival Rule of 3 / priorities of survival**
- **US Army FM 3-05.70 Survival**
- **Ten Essentials (Mountaineers)**
- **Wilderness First Aid / Leave No Trace**
- **Risk management (terrain/weather hazard matrix)**

Scoring dimensions derived from these frameworks: Hazard coverage, Gear completeness, Skill readiness, Water/shelter plan, Emergency/evac plan, Environmental impact.

## Self-Update Protocol
- **Crawl sources:** ArXiv (physics.ao-ph) + the authoritative domain sources above.
- **Search queries:**
  - `wilderness survival priorities doctrine`
  - `hypothermia exposure prevention backcountry`
  - `search and rescue trip planning best practice`
  - `leave no trace updated principles`
- **Frequency:** weekly (cron).
- **Append format:** `### [YYYY-MM-DD] <title>` with Authors, Venue/Source, Link, Key finding, Relevance score (0–1), and `<!--hash:...-->` for deduplication.
- **Dedupe:** skip entries whose URL/DOI hash already exists in this file.
- **Run command:**
  ```bash
  python tools/knowledge_updater.py
  ```
  Optional dry-run:
  ```bash
  python tools/knowledge_updater.py --dry-run --verbose
  ```
- **Cron example (weekly, Sundays at 02:00):**
  ```cron
  0 2 * * 0 cd /path/to/bushcraft-survival-guide && python tools/knowledge_updater.py >> logs/knowledge_updater.log 2>&1
  ```

## Knowledge Update Log
- **2026-06-18** — Knowledge brain v1 seeded with core frameworks, sources and crawl config for idea #196.
- **2026-06-22** — Expanded framework details, added scoring evidence hierarchy, and hardened the updater pipeline. Pipeline ready for first scheduled crawl.

