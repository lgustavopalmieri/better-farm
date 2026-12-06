# Principles, non-goals, and glossary

## Principles

These are the rules every downstream decision inherits. They are meant to be enforceable, not decorative — each one can be pointed at when a feature is being argued over.

1. **Evidence over opinion.** The language model runs conversation, orchestration, and explanation. Agronomic truth lives in data, rules, calculations, and curated knowledge — never in the model's free judgment.
2. **Traceability.** Every material recommendation carries provenance, source version, and date. A statement with no source is labeled a hypothesis, not passed off as fact.
3. **Abstention over improvisation.** With no validated basis, the product asks for more data, narrows the recommendation, or states the limit. It does not fill the gap with generic knowledge dressed up as science. A correct refusal is a feature.
4. **Progressive, explicit coverage.** Reach is broad; covered scope is narrow and declared. A place or crop is covered only as a validated package, never by implication.
5. **Collect before advising, when the evidence is thin.** The product may require a measurement period, explaining what, why, how often, and with what limits, and recording the quality of what was gathered.
6. **A human in charge of high-stakes acts.** Diagnoses, pesticide decisions, and physical operation keep a person in authority; triage refers out rather than prescribing.
7. **The right tool for the job.** Use plain computer vision, statistics, or machine learning where they beat a language model; reserve generative AI for interaction, orchestration, and explanation.
8. **Meet the user where they are.** Serve beginners and experienced producers alike, assume no technical training or costly equipment, and keep a low-cost path open (manual records, optional sensors).
9. **Honor both knowledge traditions, distinctly.** Record ancestral and traditional knowledge as such, with provenance and consent; never present it as scientific evidence, and mark where science does support it.
10. **Privacy, isolation, and audit by default.** Tenant isolation, simple roles, auditing of sources, rules, and versions, and data protection (for example, LGPD in Brazil) apply from the start.
11. **Mocks are never truth.** Development data is modeled from real contracts and marked synthetic; a mock is never shown as a current climate condition or an official recommendation.
12. **Calibrated claims.** No promises of yield, no unproven scale, no invented impact. Describe effects at their real size and state the uncertainty.

## Non-goals — what better-farm will never be

A non-goal is a deliberate "no." These are durable: they describe what the product refuses to become, regardless of how it grows. They are distinct from things that simply come later; those are future horizons, not refusals.

- A generic agricultural chatbot that answers from the model's own memory.
- An authority that settles agronomy by opinion.
- A source of yield or harvest **guarantees**.
- A machine that turns a photo into a definitive diagnosis.
- An automatic prescriber of crop-protection products.
- An operator of equipment **autonomously**, without human authorization, supervision, and audit.
- A system that presents mocks, or traditional knowledge, as current scientific fact.

Note what is _not_ on this list: the marketplace, international coverage, broader environments, resilient operation, and physical operation. None of those are refusals — they are parts of the product that arrive in later horizons.

## Glossary

| Term                        | Meaning in this product                                                                                                                                                 |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Copilot**                 | An assistant that conducts a whole journey with tools and data while the person keeps control and authority.                                                            |
| **Self-sustainability**     | Being able both to grow enough food and to sell or trade it — the full goal behind the product's purpose.                                                               |
| **better-farm-marketplace** | The companion application, built later, through which producers sell or trade; a separate app with total data integration with better-farm.                             |
| **Abstention**              | The product declining to answer when it has no validated basis, and saying so.                                                                                          |
| **Feasibility assessment**  | A verdict of _feasible / feasible with restrictions / not recommended_, with reasons, assumptions, missing data, and sources.                                           |
| **Coverage**                | The validated set of country × region × crop × environment the product can actually advise on.                                                                          |
| **Local coverage package**  | The per-place bundle (divisions, language/units, authorized sources, adapters, crops/cultivars, rules, regulations, tests, review points) that makes a place supported. |
| **CEA**                     | Controlled-environment agriculture — greenhouses and other enclosed systems.                                                                                            |
| **IPM**                     | Integrated pest management; lower-risk measures first, with action thresholds.                                                                                          |
| **DLI**                     | Daily light integral; a light-dose measure used in photobiology and artificial-light systems.                                                                           |
| **ENSO / El Niño**          | The El Niño–Southern Oscillation; a recurring Pacific climate pattern that shifts rainfall and temperature and drives extreme weather affecting agriculture.            |
| **ZARC/MAPA**               | Brazil's agricultural climate-risk zoning (Ministry of Agriculture); a planting-risk source.                                                                            |
| **RAG**                     | Retrieval-augmented generation; grounding model answers in curated, cited knowledge.                                                                                    |
| **Tenant**                  | An isolated account space (a producer or organization) with its own data and roles.                                                                                     |
| **Local human review**      | The points where a qualified person must validate before the product advises.                                                                                           |
| **Provenance**              | The traceable origin of a source: who, which version, which date, under which license.                                                                                  |

## Sources

External sources are consolidated here; the files that use them link each one in place. Content from external sources was rephrased for compliance with licensing restrictions, and any figure must be re-verified before external use (FAO figures refresh annually; ENSO status shifts within a season).

- FAO — farms and share of food production: https://www.fao.org/family-farming/detail/ar/c/1394557/ ; https://www.fao.org/family-farming/detail/es/c/1398060/
- FAO — conditions of smallholder family farmers: https://www.fao.org/family-farming/themes/small-family-farmers/en/
- FAO — global hunger figures, _The State of Food Security and Nutrition in the World_: https://www.fao.org/newsroom/detail/global-hunger-declines--but-rises-in-africa-and-western-asia--un-report/en
- WMO — El Niño strength and outlook into 2027: https://wmo.int/media/news/el-nino-set-become-very-strong-raising-risks-of-extreme-weather-2027
- FAO — El Niño risks to agriculture and food security: https://www.fao.org/el-nino/en ; https://www.fao.org/newsroom/detail/el-nino-is-coming-here-is-where-the-risks-to-agriculture-are-highest/en
