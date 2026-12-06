# Domains

## Why this map matters

The commitment to evidence over opinion only means something if there is actual evidence behind each recommendation. That evidence does not come from the language model; it comes from real disciplines — agronomy, plant physiology, plant pathology, agrometeorology, economics, and more — each with its own methods, sources, and limits. Naming those disciplines, and being specific about what each must deliver, is how the product stays honest about what it is claiming and where the claim comes from.

Two rules govern every domain below, without exception:

1. **Domain truth comes from domain experts and official or scientific sources**, carrying provenance, version, and date. The language model never decides a domain fact.
2. **A domain appearing here describes the product's _reach_, not its current _coverage_.** Listing a domain states what the product must eventually stand on, not that it already does.

Each entry gives the posture, a short reason it belongs, and — most usefully — what it has to **produce** for the product. Those deliverables are the concrete handoff from a discipline into the system.

## The three postures

| Posture         | Meaning                                                                                         |
| --------------- | ----------------------------------------------------------------------------------------------- |
| **Core**        | Part of the product's base capability; needed for the complete journey in any scope it covers.  |
| **Conditional** | Relevant only when a particular growing environment or system is in play.                       |
| **Long-term**   | Belongs to the product's later maturation; shapes the architecture now without being built now. |

Which **Conditional** domains apply depends entirely on the growing environment and system in question. Posture is a product-direction signal, nothing more.

## The domain map

### A. Core agronomy and crop science

The backbone: what a plant needs, and whether a given plant can succeed in a given place.

**General agronomist / crop scientist** · _Core_
The spine of the product's agronomic truth, integrating the other specialties into recommendations that hold together.
_Produces:_ feasibility criteria by crop, region, and system; the structure of crop cycles and their management windows; the rationale and sources behind the set of crops the product covers.

**Olericulture and small-scale fruit growing** · _Core_
The audience mostly grows vegetables, fruits, and food plants on a small scale, so this is the product's likeliest everyday ground.
_Produces:_ a catalog of high-value, low-barrier candidate crops; per-species requirements (spacing, cycle length, harvest); a recommended pilot crop with its reasoning.

**Plant physiology** · _Core_
Establishes what a plant actually needs — light, temperature, water, nutrients, photoperiod — in any environment, which is the basis for everything from soil to hydroponics to lamps.
_Produces:_ physiological reference ranges by crop and growth stage; the variables that justify a measurement period before planning, and how often to read them; the uncertainty limits around those ranges.

**Soil science (fertility, microbiology)** · _Core_
Feasibility in soil depends on the soil's properties, fertility, and microbial life, and the product must handle the very common "I don't know my soil yet."
_Produces:_ a minimum, low-cost soil-characterization protocol (what to measure, and how); rules for the unknown-soil case (collect first, or recommend conservatively); the official soil-data sources to draw on.

**Plant genetic resources and seed systems** · _Core_
Choosing adapted cultivars, getting seed (including creole/landrace), and conserving it are decisive for smallholders and for resilience.
_Produces:_ cultivar-selection criteria by region and environment, with sources; a map of legal seed sources; seed-saving and conservation guidance for the resilience content.

**Plant nutrition, fertility, and input sizing** · _Core_
Consolidates the consumables of a cycle — substrate, mineral and organic fertilization, amendments, biologicals — with dose per area or volume, provenance, and cost.
_Produces:_ substrate specifications per environment (composition, source, reuse, sterilization, cost); fertilization and nutrition plans by crop and stage, balancing mineral and organic, with dose and source; an input list with quantities, costs, and low-cost local alternatives, plus guidance on making inputs at home (compost, bokashi, biofertilizer) for the resilience content.

### B. Growing environments and systems

The same crop behaves differently in soil, in a greenhouse, in water, or under lamps. Each environment is its own body of knowledge, and each one adds the parameters and the things to build.

**Protected cultivation / CEA (greenhouses, enclosed)** · _Conditional_
Enclosed environments require control of climate, ventilation, and light, and are an explicit axis of the product's reach.
_Produces:_ control parameters by structure type; the variables that must be measured before a plan; criteria for extending coverage progressively, with scientific sources.

**Hydroponics, aeroponics, aquaponics** · _Conditional_
Soilless systems have their own management of nutrient solution, pH, and conductivity, and their own health risks.
_Produces:_ nutrient-solution recipes and reference ranges by crop, with sources; the monitoring variables that are mandatory, not optional; water-health limits.

**Underground cultivation and mushrooms (applied mycology)** · _Conditional_
Low-light, high-humidity production and semi-buried structures are a distinct domain, with real toxicity risks.
_Produces:_ a realistic definition of what "underground cultivation" covers (e.g., mushrooms, semi-buried structures); humidity, temperature, and sterility requirements; biosafety and toxicity alerts, with sources.

**Artificial-light photobiology (DLI, photoperiod, spectrum)** · _Conditional_
Lamp-driven systems depend on daily light integral, spectrum, and photoperiod — and carry a real energy cost.
_Produces:_ light targets (DLI, photoperiod, spectrum) by crop, with sources; a protocol for measuring light before planning; the energy-consumption implications (which connect to off-grid energy, below).

**Urban horticulture, containers, and small spaces** · _Core / Conditional_
The product supports growing from a single pot upward, where substrate volume, drainage, and microclimate are tight constraints.
_Produces:_ container-growing rules (minimum volume, substrate, irrigation); a list of crops viable in small spaces, with sources.

**Rural buildings and environmental control (agricultural engineering)** · _Conditional_
Someone has to say _what to build and from which materials_ to set up each environment, sized and priced for this audience.
_Produces:_ reference designs and bills of materials by structure type (sizing, estimated cost, sources); material-selection criteria by climate and environment; ventilation, drainage, insulation, and structural-safety requirements; low-cost construction guides, including shelter and production structures for the resilience content.

### C. Climate, water, space, and instrumentation

What surrounds the plant, and how it is measured.

**Agrometeorology / climate risk** · _Core_
Climate is a central input to feasibility, calendars, and alerts; Brazil's ZARC/MAPA, which maps planting risk, is a strong candidate source.
_Produces:_ a model of planting windows and risk by region and crop, with sources; the climate thresholds that trigger alerts; a mapping and validation of official climate sources.

**Irrigation, water management, and quality / hydrology** · _Core / Conditional_
Water availability and quality decide feasibility, especially in soilless and controlled environments.
_Produces:_ water-requirement calculations by crop and environment, with sources; water-quality criteria by system; rules for collecting data first when water is the limiting factor.

**Agricultural instrumentation and metrology** · _Core_
The product recommends low-cost sensors and simulates telemetry, so it needs a domain view of _what to measure, with which sensor, at what accuracy, and with what limitation_ — not a firmware view.
_Produces:_ a catalog of measurable variables and matching sensors, with accuracy ranges and cost; reading quality and validation criteria; low-cost manual alternatives to sensors.

**Geoprocessing and remote sensing (GIS)** · _Core_
Location, area, administrative divisions, and municipality-level data depend on correct spatial processing.
_Produces:_ a regionalization model and minimum spatial resolution; area calculation and the link to regional data; the official cartographic sources to use.

### D. Plant health

Where a wrong answer does the most damage, so the standard of evidence is highest.

**Plant pathology (diseases)** · _Core_
Image triage deals with disease symptoms; without a pathology foundation, hypotheses are just guesses.
_Produces:_ a symptom-and-disease library by crop, with sources; confidence and human-referral rules; the explicit limits of image triage.

**Entomology and integrated pest management (IPM)** · _Core_
Pests are central to triage and management, and IPM puts lower-risk, scientifically grounded measures first.
_Produces:_ pest-identification keys by crop, with sources; an IPM protocol with action thresholds; the policy against prescribing crop-protection products automatically.

### E. Post-harvest, nutrition, and food safety

The cycle does not end at harvest, and neither does the risk.

**Post-harvest technology, storage, and food safety** · _Core_
The cycle closes with harvest, losses, and surplus, and conservation and safety matter especially for resilience.
_Produces:_ good practices for harvest, storage, and conservation by crop, with sources; post-harvest loss estimates; instructional storage content for the resilience module.

**Nutrition / Food and Nutrition Security (SAN)** · _Core_
The stated purpose is human food security, so crop choice has to connect to nutritional need.
_Produces:_ criteria for the diversity and nutritional adequacy of what is grown; food prioritization for own consumption and for crisis scenarios, with official SAN sources.

### F. Human, social, and knowledge dimension

The product is only useful if the person on the other side can understand and act on it — and if its knowledge is curated with care.

**Rural extension, rural sociology, and instructional design** · _Core_
The audience is family farming, with no assumed technical training, so adoption and accessible language depend on this domain.
_Produces:_ communication and instructional-material guidelines for non-technical audiences; a quality and review standard for guides and checklists; usability validation of the journey with the real audience.

**Ethnobotany / traditional and ancestral knowledge** · _Core_
The product aims to bridge ancestral and scientific knowledge, which means recording the former respectfully without passing it off as the latter.
_Produces:_ a method for recording traditional knowledge with provenance and consent; criteria for distinguishing it from scientific evidence inside the product; the places where traditional knowledge does have scientific support.

**Agroecology and sustainable/organic systems** · _Core_
Much of family farming is agroecological or organic, and low-input practice aligns with both the audience and resilience.
_Produces:_ agroecological practices by crop and environment, with sources; low-input management criteria; the interface with organic certification.

**Scientific information curation / information science** · _Core_
The whole product rests on traceable official and scientific sources, and curating, licensing, and versioning them is its own discipline — distinct from the engineering of retrieval.
_Produces:_ a curated source registry with provenance, license, version, and date; a citation and knowledge-versioning policy; criteria for accepting or rejecting a source.

### G. Economics, markets, policy, and regulation

Self-sustainability is an economic claim as much as an agronomic one, so the product has to stand on economic knowledge too.

**Rural economics and public policy** · _Core_
The product estimates cost, surplus, and local sale, and access to public policy affects the decision.
_Produces:_ a cost-and-surplus estimation model by crop and scale, with sources; a map of sales channels and policies relevant to the audience; the explicit economic assumptions and their limits.

**Legal-regulatory (phytosanitary, pesticide, organic, data protection)** · _Core_
Regulatory restrictions vary by country, and a poorly calibrated recommendation can create real legal risk.
_Produces:_ an inventory of the regulatory restrictions that apply, with official sources; rules for what the product must not recommend; data-protection requirements (e.g., LGPD in Brazil).

**Market data and marketplace intelligence** · _Long-term_
The selling half of self-sustainability — essential to the product, realized through the marketplace over time. It is a product direction underpinned by rural economics and source curation, above.
_Produces:_ regional price, demand, and trade/barter datasets with provenance; demand models by region and product type; the path from official regional sources toward the platform's own, self-sufficient market data.

### H. Resilience and extreme scenarios

Food continuity and the preservation of life when infrastructure breaks down.

**Emergency preparedness and food resilience** · _Core as instructional content; resilient operation is Long-term_
The resilience module addresses continuity and the preservation of life under disruption, which demands a serious risk-management foundation rather than improvisation.
_Produces:_ evidence-based food-resilience guides and checklists with explicit limits of application; risk scenarios and life-preservation priorities; the requirements for future degraded modes.

**Off-grid energy and renewable sources** · _Long-term (informs honest limits now)_
Artificial light, greenhouses, and hydroponics depend on energy, and extreme scenarios assume its absence, so sizing and prioritizing energy conditions what the product can promise.
_Produces:_ energy-demand estimates by environment and system, with sources; sized off-grid and renewable options; the implications for what the product can and cannot promise without power.

### I. Physical operation in the real world

The product's farthest reach: acting in the physical world, not only advising about it.

**Agricultural robotics and human-robot interaction** · _Long-term_
Operating the ecosystem through machines, robots, and humanoids needs task requirements, physical protocols, and safety — a physical-domain view, not an application-software one.
_Produces:_ a definition of the physically automatable tasks and their requirements; safety, authorization, supervision, and auditing requirements for physical operation; the limits on what must never be autonomous without a human.

**Rural occupational safety, ergonomics, and safe input handling** · _Core (task safety) + Long-term (machine operation)_
Any recommendation that involves physical work or inputs carries human-safety implications now, and these become critical once machines operate.
_Produces:_ safety and ergonomics guidelines for recommended tasks, with sources; safe input-handling alerts; the human-safety requirements for future machine operation.

## Coverage: broad reach, narrow guarantees

The domain map is wide on purpose, but the product's actual coverage is deliberately narrow, and the two must never be confused. The rule that keeps them apart is a single sentence:

> Global architecture from the start; official, validated coverage only where it is actually supported.

Concretely, a place becomes "supported" only through a **local coverage package** — a bundle that includes the region's administrative divisions; its language, currency, units, time zone, and calendar; a registry of authorized official and scientific sources with provenance, license, version, and date; adapters to those sources; the covered crops, cultivars, and cycles; the regionalized rules and management windows; the applicable regulatory restrictions; the test cases specific to that context; and the points that require a local human to review. Building one is real work, not an endpoint swap. As an illustration of what such a package draws on, Brazil's **ZARC/MAPA** maps climate-related planting risk, with data by municipality, crop, cycle, soil, and ten-day period; its details should be re-verified against the official source before a coverage package is built on it.

International expansion is a confirmed direction for the product, and the coverage-package idea exists precisely so each new place is added as a validated whole rather than implied. Until a given country × region × crop × environment is covered, the honest answer is:

> "I do not yet have a validated basis for recommending this crop in this location."
