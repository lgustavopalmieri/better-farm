# Required domain experts

> Document derived from `00-product-vision-draft.md`. It lists the domain experts who must underpin the product and indicates, for each one, the points in the draft where they need to contribute.

## Purpose of this document

Map which specialized human knowledge scientifically underpins the product. This is not an implementation plan or a hiring org chart; it is the domain foundation on which the vision will be strengthened.

## How to use (three-phase process)

1. **Today we have a vision draft** (`00-product-vision-draft.md`), with decisions, hypotheses, and open points.
2. **Each expert enriches the draft.** Working on the points indicated below, each one turns hypotheses into grounded statements, identifies gaps, defines limits of application, and lists sources. Together, these contributions produce a **robust, long-term product vision**.
3. **From the long-term vision, we extract the MVP.** Only then do we separate what belongs in the initial scope (see `00`, section 10) from what remains as a future evolution.

## Scope of this list

- **Included:** only **domain** experts—those responsible for the product's agronomic, environmental, plant-health, nutritional, social, economic, regulatory, and resilience truth.
- **Excluded for now (explicit decision by the requester):** software engineering, architecture, data/infrastructure, information security, and experts in LLM/generative AI, RAG, computer vision, or ML. These profiles will be covered in a later document; the focus here is the domain foundation.

## Mandatory cross-cutting rule (applies to all experts)

Each expert must, without exception:

- Use **only official and scientific sources** and **scientific studies** (peer-reviewed journals, official bodies, technical standards, research institutions). Traditional/ancestral knowledge may be recorded, but it must be identified as such and not presented as scientific evidence.
- **Always cite the source** of each statement, with provenance, license/permitted use, version, and update date, in a traceable manner.
- When facing a **gap or absence of evidence**, adopt the conduct already defined in the draft: **request more data, reduce the scope of the recommendation, or state the limitation—never fill the gap with generic knowledge presented as scientific** (see `00`, sections 4 and 5).
- Record **geographic, environmental, and crop limits of application**, as well as the points requiring local human review.

---

# Block 1 — Core agronomy (plant and crop science)

### 1. General agronomist / crop scientist

- **Why:** the backbone of the product's agronomic truth; integrates the other specialties into coherent crop recommendations.
- **Contributes to:** section 1 (core idea); 3.2 (feasibility assessment); 3.3 (planning and calendar); 4 (“the LLM is not the source of agronomic truth” and feasibility rules); 5 (regionalized agronomic rules and management windows); 8 (Crop, Crop Cycle, Management Plan, and Rule entities); 10 and 11 (initial crop/region/system for the MVP).
- **Deliverables:** feasibility criteria by crop/region/system; structure of cycles and management windows; definition of the initial set of MVP crops with rationale and sources.

### 2. Olericulture and small-scale fruit growing expert

- **Why:** the audience mainly produces vegetables, fruits, and food plants on a small scale; this is the most likely MVP scope.
- **Contributes to:** section 2 (audience and value proposition); 3.3 (plans by crop); subsection “Scientific guidance for multiple growing environments and systems”; 10 (small set of crops).
- **Deliverables:** candidate catalog of high-value, low-barrier crops for the target audience; requirements by species (spacing, cycle, harvest); recommendation of the MVP pilot crop.

### 3. Plant physiologist

- **Why:** establishes what the plant needs (light, temperature, water, nutrients, photoperiod) in any environment, providing the basis for hydroponics, greenhouses, and artificial light.
- **Contributes to:** subsection “Scientific guidance for multiple growing environments and systems” (variables to measure before the plan); 3.3 and 3.4 (which variables to monitor and why); 8 (Data Collection and Observation Window).
- **Deliverables:** physiological reference ranges by crop and stage; definition of the variables that justify prior collection and their minimum frequency; uncertainty limits.

### 4. Soil scientist (pedology, soil fertility, and soil microbiology)

- **Why:** the draft anticipates users who may or may not know their soil; feasibility in soil depends on soil properties, fertility, and microbial life.
- **Contributes to:** 3.1 (soil characteristics, including “I don't know yet”); 3.2 (feasibility in soil); 3.3 (amendments and preparation); 8 (Growing Area, Environment).
- **Deliverables:** minimum soil characterization protocol (what to measure, how, at low cost); rules for “unknown soil” (prior collection vs. conservative recommendation); official soil data sources.

### 5. Plant genetic resources and seed systems expert

- **Why:** selection of adapted cultivars, access to seeds (including creole/landrace seeds), and seed conservation are decisive for small-scale farmers and for resilience.
- **Contributes to:** 3.3 (cultivar selection in the plan); 5 (cultivars and cycles covered by country); 9 (resilience—seed saving); 8 (Crop/Cultivar).
- **Deliverables:** cultivar selection criteria by region/environment with sources; mapping of legal seed sources; seed conservation guidance for the resilience module.

### 6. Plant nutrition, fertility management, and production inputs expert

- **Why:** consolidates the selection and sizing of the cycle's **consumable inputs**—substrate, fertilization (mineral and organic), amendments, and biological inputs—with dose per area/volume, provenance, and cost. Today this topic is fragmented among soil (4), seeds (5), and hydroponics (8), with no single owner. For consumables, it gives the product the counterpart to what instrumentation (15, sensors) and rural construction (12, materials) already cover.
- **Contributes to:** section 1 (resource requirements); 3.3 (plan with resource requirements, inputs, and cost estimate); 3.4 (top-dressing and nutritional monitoring throughout the cycle); subsection “Scientific guidance for multiple growing environments and systems” (nutrition specific to each environment/system); 8 (Management Plan, Cost); 9 (resilience—producing one's own inputs: compost, bokashi, biofertilizer).
- **Deliverables:** substrate specifications by environment (composition, source, reuse, sterilization, cost); fertilization/nutrition plans by crop and stage, with dose and source, balancing mineral and organic inputs; input list with quantity, cost, and low-cost local alternatives, integrated with the cost estimate (25) and the legality of fertilizers/biological inputs (26); guidance on homemade input production for the resilience module.

---

# Block 2 — Growing environments and systems

### 7. Protected cultivation / controlled-environment agriculture expert (greenhouses – CEA)

- **Why:** greenhouses and enclosed environments are an explicit axis of the expanded vision and require climate, ventilation, and light control.
- **Contributes to:** box “Knowledge, food, and action in the physical world”; subsection “Scientific guidance for multiple growing environments and systems”; 3.4 (controlled-environment monitoring); 8 (Environment and Growing System); 10 (modeling the environment even with restricted coverage).
- **Deliverables:** control parameters by structure type; variables requiring prior measurement; progressive coverage criteria with scientific sources.

### 8. Hydroponics, aeroponics, and aquaponics expert

- **Why:** soilless systems have their own nutrient-solution management, pH, conductivity, and health risks, distinct from soil cultivation.
- **Contributes to:** subsection “Scientific guidance for multiple growing environments and systems”; 3.3 and 3.4 (plans and monitoring of nutrient solution); 8 (Growing System, Sensor, and Reading).
- **Deliverables:** nutrient-solution recipes and reference ranges by crop with sources; mandatory monitoring variables; water health limits.

### 9. Underground cultivation and mushrooms expert (applied mycology)

- **Why:** the draft mentions underground cultivation/enclosed environments without light; mycology and low-light/high-humidity environments are a specific domain.
- **Contributes to:** box “Knowledge, food, and action in the physical world”; subsection “Scientific guidance for multiple growing environments and systems”; 9 (resilience—production in protected spaces).
- **Deliverables:** realistic definition of what “underground cultivation” covers (e.g., mushrooms, semi-buried structures); humidity/temperature/sterility requirements; biosafety alerts (toxicity) with sources.

### 10. Plant photobiology and artificial lighting expert (DLI, photoperiod, spectrum)

- **Why:** environments with artificial light require understanding daily light integral, spectrum, and photoperiod—and their energy cost.
- **Contributes to:** subsection “Scientific guidance for multiple growing environments and systems” (environments with artificial light and the need to measure light); 3.3/3.4 (light parameters in the plan and monitoring).
- **Deliverables:** light targets (DLI/photoperiod/spectrum) by crop with sources; protocol for measuring light before the plan; energy-consumption implications (connects to Block 8).

### 11. Urban horticulture, containers, and small-space expert

- **Why:** the product must support everything from small pots upward; substrate-volume, drainage, and microclimate constraints are specific.
- **Contributes to:** section 1 (from pots to greenhouses); 2 (beginners, own consumption); 3.3 (plans for limited spaces).
- **Deliverables:** rules for container growing (minimum volume, substrate, irrigation); list of viable crops for small spaces with sources.

### 12. Rural buildings and environmental control expert (agricultural engineering)

- **Why:** the product needs to guide **what to build and with which materials** to set up each environment (greenhouse, semi-buried/underground structure, benches, and hydroponic systems), with sizing and cost compatible with the audience. This is the physical-construction complement to the experts who define the parameters of each environment (7, 8, 9), who alone do not deliver designs or bills of materials.
- **Contributes to:** section 1 (from pots to greenhouses and underground cultivation); box “Knowledge, food, and action in the physical world”; subsection “Scientific guidance for multiple growing environments and systems”; 3.3 (plan with resource requirements and construction materials); 8 (Environment and Growing System); 9 (shelter/production structures for resilience).
- **Deliverables:** reference designs and bills of materials (BOM) by structure type, with sizing, estimated cost, and sources; material selection criteria by climate/environment; ventilation, drainage, insulation, and structural safety requirements; low-cost construction guides for the target audience, including construction content for the resilience module.

---

# Block 3 — Climate, water, space, and instrumentation

### 13. Agrometeorologist / climatologist (climate risk and climate change)

- **Why:** climate is a central input for feasibility, calendars, and alerts; ZARC/MAPA has already been identified as a promising source of planting risk.
- **Contributes to:** 3.2 (climate risk in feasibility); 3.4 (routines that query climate); 5 (ZARC/MAPA, regionalized windows); 6 (climate data contracts); 8 (Alert and Recommendation); 10 (climate via adapter).
- **Deliverables:** model of planting windows and risk by region/crop with sources; definition of climate thresholds for alerts; mapping and validation of official climate sources.

### 14. Irrigation, water management and quality / hydrology expert

- **Why:** water availability and quality condition feasibility, especially in hydroponics and controlled environments.
- **Contributes to:** 3.1 (water availability provided by the user); 3.2/3.3 (feasibility and water requirement in the plan); 3.4 (monitoring); 7 (judicious use of resources).
- **Deliverables:** calculation of water requirements by crop/environment with sources; water-quality criteria by system; prior collection rules when water is limiting.

### 15. Agricultural instrumentation and precision agriculture expert (sensor selection and metrology)

- **Why:** the product recommends low-cost sensors and simulates telemetry; it is necessary to know **what to measure, with which sensor, with what accuracy, and with what limitation**—a domain perspective, not a firmware one.
- **Contributes to:** section 1 (low-cost sensors); 3.4 (sensor suggestions, manual records as an alternative); 8 (Sensor and Reading); 10 (sensor recommendation and simulated telemetry).
- **Deliverables:** catalog of measurable variables and corresponding sensors with accuracy ranges and cost; reading quality/validation criteria; low-cost manual alternatives. _(Bridges to software/IoT engineers in the future document without replacing them.)_

### 16. Geoprocessing and remote sensing expert (GIS)

- **Why:** location, area, administrative divisions, and municipality-level data (as in ZARC) depend on correct spatial processing.
- **Contributes to:** 3.1 (location and area); 5 (country/region/administrative divisions, local coverage package); 8 (Production Unit, Coverage by Country/Region/Crop).
- **Deliverables:** regionalization model and minimum spatial resolution; area calculation and association with regional data; official cartographic sources.

---

# Block 4 — Plant health

### 17. Plant pathologist (plant diseases)

- **Why:** image-based triage deals with disease symptoms; without a plant-pathology foundation, hypotheses become guesses.
- **Contributes to:** 3.5 (image-based triage—hypotheses, limitations, questions); 4 (restrictions: do not turn a photo into a diagnosis/prescription); 8 (Inspection and Occurrence).
- **Deliverables:** symptom/disease library by crop with sources; confidence and human-referral rules; explicit limits of image-based triage.

### 18. Agricultural entomologist and integrated pest management (IPM) specialist

- **Why:** pests are a central part of triage and management; IPM prioritizes lower-risk measures and is scientifically grounded.
- **Contributes to:** 3.4 (pest inspections and alerts); 3.5 (triage); 4 (no automatic prescription of crop-protection products); 11 (outside the MVP: automatic prescription of crop-protection products).
- **Deliverables:** pest identification keys by crop with sources; IPM protocol and action thresholds; policy against automatic pesticide prescription.

---

# Block 5 — Post-harvest, nutrition, and food safety

### 19. Post-harvest technology, storage, and food safety expert

- **Why:** the cycle closes with harvest, losses, and surplus; food conservation and safety are essential, especially for the resilience module.
- **Contributes to:** 3.6 (harvest, losses, surplus); 9 (resilience—continuity and food conservation); 8 (Harvest, Cost, and Surplus).
- **Deliverables:** good practices for harvest, storage, and conservation by crop with sources; post-harvest loss estimates; instructional storage content for the SHTF module.

### 20. Nutritionist / Food and Nutrition Security (SAN) expert

- **Why:** the stated purpose is human food security (and animal food security in the future); connecting production to nutritional needs gives meaning to crop choices.
- **Contributes to:** box “Knowledge, food, and action in the physical world”; section 2 (own consumption); 9 (food security in extreme scenarios); 3.3 (crop prioritization by food goal).
- **Deliverables:** criteria for the diversity and nutritional adequacy of what is grown; food prioritization for own consumption and crisis scenarios, with official SAN sources.

---

# Block 6 — Human, social, and knowledge dimension

### 21. Rural extension, rural sociology, and instructional design expert

- **Why:** the audience is family farming, without assuming technical knowledge; adoption, accessible language, and guide quality depend on this domain.
- **Contributes to:** section 2 (serving beginners and experienced users); 3.1 (onboarding and context); 4 (adapting communication to the user's level); 9 (SHTF instructional guides and checklists—provenance, limits, review).
- **Deliverables:** communication and instructional-material guidelines for non-technical audiences; quality and review standard for guides/checklists; usability validation of the journey with the real audience.

### 22. Ethnobotanist / traditional and ancestral knowledge expert

- **Why:** the vision aims to be a “bridge between ancestral and scientific knowledge”; recording this knowledge respectfully and without confusing it with scientific evidence is a domain of its own.
- **Contributes to:** box “Knowledge, food, and action in the physical world”; section 1 (bringing bodies of knowledge together); cross-cutting rule (distinction between traditional and scientific knowledge).
- **Deliverables:** method for recording traditional knowledge with provenance and consent; criteria for distinguishing it from scientific evidence in the product; bridges where traditional knowledge has scientific support.

### 23. Agroecology and sustainable/organic systems expert

- **Why:** a significant portion of family farming is agroecological/organic; low-input practices align with the audience and with resilience.
- **Contributes to:** section 2 (audience and value proposition); 3.3 (low-input management plans); 9 (judicious use of resources); 4 (alternatives to crop-protection products).
- **Deliverables:** agroecological practices grounded by crop/environment with sources; low-input management criteria; interface with organic certification (connects to Block 7).

### 24. Scientific information curator / information scientist

- **Why:** the entire product relies on traceable official and scientific sources; curating, licensing, and versioning these sources is a domain in itself (library/information science), distinct from RAG engineering.
- **Contributes to:** 4 (knowledge bases and source limits); 5 (registry of authorized official sources, provenance/license/version/date); 6 (contracts based on real sources); 8 (Source, Evidence, and Rule Version); cross-cutting rule (mandatory citation).
- **Deliverables:** curated source registry with provenance, license, version, and date; citation and knowledge-versioning policy; criteria for accepting/rejecting a source.

---

# Block 7 — Economics, public policy, and regulation

### 25. Rural economist / small-scale economic feasibility and public policy expert

- **Why:** the product estimates costs, surplus, and local sales; economic feasibility and access to policies (e.g., PRONAF, PAA, PNAE in Brazil) affect the decision.
- **Contributes to:** 3.1 (budget provided); 3.3 (cost estimate in the plan); 3.6 (costs and surplus); 2 (local sales); 8 (Cost and Surplus).
- **Deliverables:** cost and surplus estimation model by crop/scale with sources; mapping of sales channels and policies for the audience; explicit economic assumptions and their limitations.

### 26. Legal-regulatory expert (agricultural, phytosanitary, pesticide, organic, and data protection legislation)

- **Why:** the draft requires regulatory restrictions by country and responsible conduct; poorly calibrated recommendations can create legal risk.
- **Contributes to:** 4 (regulatory restrictions outside the LLM's judgment); 5 (regulatory restrictions by country in the coverage package); 11 (outside the MVP: automatic prescription of crop-protection products, international regulatory coverage); 7 (auditing and compliance); users' personal data (LGPD in Brazil).
- **Deliverables:** inventory of regulatory restrictions applicable to the MVP scope with official sources; rules for what the product cannot recommend; data-compliance requirements (LGPD) as input for the future technical team.

---

# Block 8 — Resilience and extreme scenarios (SHTF) — long-term vision focus

> In the MVP, this module is **exclusively instructional** (see `00`, section 9). These experts underpin the instructional content now and resilient operation in the future.

### 27. Emergency preparedness and food resilience expert (risk and disaster management)

- **Why:** the SHTF module addresses food continuity and preservation of life during infrastructure disruption; it requires a serious risk-management foundation, not improvisation.
- **Contributes to:** box “Food resilience and extreme scenarios”; section 1 (resilience instructions); 9 (instructional SHTF module); 10 (SHTF limited to instructions/guides/checklists); 11 (open: future resilient operation).
- **Deliverables:** evidence-based food-resilience guides and checklists with explicit limits of application; risk scenarios and life-preservation priorities; requirements for future degraded modes.

### 28. Off-grid energy and renewable sources expert

- **Why:** environments with artificial light, greenhouses, and hydroponics depend on energy; SHTF scenarios assume its absence. Sizing and prioritizing energy is a condition for feasibility.
- **Contributes to:** subsection “Scientific guidance for multiple growing environments and systems” (energy cost of artificial light); 9 (power outages in crises); 11 (open: degraded modes).
- **Deliverables:** energy-demand estimates by environment/system with sources; sized off-grid/renewable options; implications for what the product can promise without power.

---

# Block 9 — Physical operation in the real world (long-term vision)

> The vision mentions humanoids, machines, and robots operating physically, with safety, authorization, supervision, and auditing. These experts underpin that direction; **they do not expand the MVP scope**.

### 29. Agricultural robotics and automation expert (including human-robot interaction)

- **Why:** operating the ecosystem through humanoids/robots requires task requirements, physical protocols, and safety for these systems—a physical-domain perspective, not an application-software one.
- **Contributes to:** box “Knowledge, food, and action in the physical world” (bridge to humanoids/robots); 11 (outside the MVP: autonomous operation of equipment).
- **Deliverables:** definition of physically automatable tasks and their requirements; safety, authorization, supervision, and auditing requirements for physical operation; limits on what must never be autonomous without a human.

### 30. Rural occupational safety, ergonomics, and safe handling of inputs expert

- **Why:** recommendations involving physical work and inputs (including crop-protection products) have human-safety implications—relevant already in the MVP and critical for future physical operation.
- **Contributes to:** 3.3 (plan tasks involving effort and inputs); 3.5/4 (safe handling when crop-protection products are involved); box “Knowledge, food, and action in the physical world” (safety in physical operation).
- **Deliverables:** safety and ergonomics guidelines for recommended tasks with sources (e.g., applicable standards); safe input-handling alerts; human-safety requirements for machine operation.

---

# Traceability: draft section → experts

| Section of `00-product-vision-draft.md`                                      | Experts involved (No.)                              |
| ---------------------------------------------------------------------------- | --------------------------------------------------- |
| Origin and purpose / box “Knowledge, food, and action in the physical world” | 7, 9, 12, 20, 22, 29, 30                            |
| Box “Food resilience and extreme scenarios”                                  | 27 (+ 19, 28)                                       |
| 1. Core idea                                                                 | 1, 2, 6, 11, 12, 15, 22                             |
| 2. Audience and value proposition                                            | 2, 11, 20, 21, 23, 25                               |
| 3.1 Registration and context                                                 | 4, 14, 16, 21, 25                                   |
| 3.2 Feasibility assessment                                                   | 1, 4, 13, 14                                        |
| 3.3 Selection and planning                                                   | 1, 2, 3, 5, 6, 10, 11, 12, 14, 23, 25, 30           |
| 3.4 Monitoring                                                               | 3, 6, 7, 8, 10, 13, 15, 18                          |
| 3.5 Image-based triage                                                       | 17, 18, 30                                          |
| 3.6 Closing the cycle                                                        | 19, 25                                              |
| 4. Where the LLM fits (and multi-environment guidance)                       | 1, 3, 6, 7, 8, 9, 10, 12, 17, 18, 23, 24, 26        |
| 5. Brazil first, prepared for the world                                      | 1, 5, 13, 16, 24, 26                                |
| 6. Real data / mocks                                                         | 13, 15, 24                                          |
| 7. Enterprise and scale concerns                                             | 24, 26 (domain support)                             |
| 8. Core entities                                                             | 1, 3, 4, 5, 6, 7, 8, 12, 13, 15, 16, 17, 19, 24, 25 |
| 9. Resilience / SHTF                                                         | 5, 6, 12, 19, 20, 27, 28                            |
| 10. Conceptual MVP scope                                                     | 1, 2, 7, 13, 15, 17, 26, 27                         |
| 11. Decisions and open points                                                | 1, 13, 26, 27, 28, 29                               |

# Suggested prioritization for the MVP (see `00`, section 10)

The MVP is Brazil, one region, one environment and one system, a few crops, and an end-to-end journey. For this scope, the following are **critical from the outset**:

- **Core agronomic decision:** 1 (agronomy), 2 (olericulture/fruit growing), 3 (physiology), 4 (soil), 6 (nutrition/inputs).
- **Climate and space:** 13 (agrometeorology/ZARC), 16 (GIS/regionalization).
- **Plant health (limited triage):** 17 (plant pathology), 18 (IPM).
- **Sensors and data:** 15 (instrumentation), supporting the recommendation and simulated telemetry.
- **Knowledge and compliance:** 24 (source curation), 26 (regulatory/LGPD).
- **People and content:** 21 (rural extension/instructional design), also for the instructional SHTF module.
- **Economics:** 25 (costs and surplus).
- **Resilience (instructional only in the MVP):** 27, with support from 19 and 20.

**They depend on the environment/system chosen for the MVP** (included if the pilot requires them): 7 (greenhouse), 8 (hydroponics), 9 (underground/mushrooms), 10 (artificial light), 11 (containers/small spaces), 12 (rural buildings/environmental control), 14 (irrigation/water), 28 (energy).

**They support the long-term vision, outside the MVP:** 29 (agricultural robotics) and the physical-operation portion of 30; dynamic resilient operation of 27 and 28.

> Note: choosing the environment, system, and pilot crop (open point in `00`, section 11) is what determines which experts from the environments block join the MVP. It is recommended to decide this scope before activating the conditional experts.
