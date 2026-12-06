# MVP — Source landscape (scope input)

> **What this is:** a map, for the MVP's source-driven coverage (decision D9), of which topics the product needs real sources for and which official sources plausibly exist for each. Its job is to show the scope is **feasible**.
>
> **What this is NOT:** instructions to build agents, prompts, or tools. Organizing by topic (climate, soil, water…) mirrors the domains that later phases will formalize; the operational detail here (how to access a source, when to abstain, which prompts/tools) is **illustrative of the implementation phase, not work to do now**.
>
> **Status of each source:** only ZARC is a confirmed fit; everything else is a PM-scouted **candidate** that a domain expert and source curation must validate before use. Content was rephrased for licensing compliance; URLs/figures to be re-verified.

## 1. The registration rule (D9)

```mermaid
flowchart LR
    C[Candidate source\nscouted] --> V1{Domain agent:\nfit for its dimension?}
    V1 -- no --> X[Rejected / abstain on that dimension]
    V1 -- yes --> V2{Source-curation agent:\nprovenance · license · version · date OK?}
    V2 -- no --> X
    V2 -- yes --> R[Registered\nconsumed via adapter/RAG\ncoverage expands]
```

- **Registered at launch:** **ZARC** only (climate-risk / planting-window dimension).
- **Additive during construction:** any candidate below is registered only after domain + curation sign-off; registering it expands coverage **without touching agents or architecture**.
- **Registration record (per source):** name, owner, what it grounds, geographic/crop scope, limits, license/use terms, version/date, access path (portal / dataset / API), and the review points that still need a local human.
- **Abstention is the default.** For any dimension with no registered source grounding the request, the responsible agent states the limit and guides (what to collect, or seek local technical review). Abstention is never a dead end.

## 2. How each topic below is described

Each agent below is specified as a briefing the operator can hand to the agent when creating it:

- **Dimension** it owns.
- **The question** it answers for a user request.
- **Candidate sources** (registered vs candidate) + what reconnaissance shows they offer.
- **Access path** (for engineering).
- **Abstention rule** (when it must decline and guide).
- **Acceptable uncertainty** and **what still needs domain validation**.

## 3. Topics with confirmed sources (these map to future agents — not built now)

### 3.1 Agrometeorologist / climatologist — _the launch-registered dimension_

- **Dimension:** climate risk and planting windows (and, additively, observed weather).
- **Question:** for this crop in this municipality, is there a validated planting-window / climate-risk basis, and what is it?
- **Registered at launch — ZARC/MAPA.** Planting-window risk at 20/30/40% loss levels, by municipality, crop, soil, and season, for ~58 mostly field crops ([ZARC panel](https://mapa-indicadores.agricultura.gov.br/publico/extensions/ZARC/ZARC.html); [MAPA — ZARC program](https://www.gov.br/agricultura/pt-br/assuntos/riscos-seguro/programa-nacional-de-zoneamento-agricola-de-risco-climatico); [Embrapa Agritec](https://www.agritec.cnptia.embrapa.br/)). Scope limit: **open-field** planting risk; vegetables added incrementally (onion, processing tomato), leafy olericulture not evident.
- **Candidate additive — INMET** (official meteorology): historical daily series via BDMEP and an official stations API ([INMET BDMEP](https://portal.inmet.gov.br/servicos/bdmep-dados-hist%C3%B3ricos)). Grounds _observed/historical weather_, not planting-risk verdicts. Limit: station spatial coverage varies.
- **Candidate additive — Agritempo** (Embrapa/Unicamp agrometeorological monitoring): free bulletins and maps on drought, accumulated rainfall, irrigation need, soil-management windows ([Agritempo](https://www.embrapa.br/busca-de-solucoes-tecnologicas/-/produto-servico/10651/agritempo---sistema-de-monitoramento-agrometeorologico)).
- **Access:** ZARC = public panel/SISZARC/app (programmatic path TBD with engineering); INMET = official API; Agritempo = web system.
- **Abstention rule:** no ZARC row for the crop × municipality → no climate-risk verdict; abstain and guide (or trigger guided data collection).
- **Needs validation:** agromet confirms ZARC fit per crop, and whether INMET/Agritempo should be registered additively and for what.

### 3.2 GIS / geoprocessing — _the join key_

- **Dimension:** regionalization, municipality resolution, area, and linking user location to per-municipality data.
- **Question:** which municipality/region is this production unit in, and does its code join to the climate data?
- **Candidate — IBGE.** Official Malha Municipal (administrative divisions) and, usefully, an **official API** for geographic meshes (SVG/GeoJSON/TopoJSON) plus a Localidades API ([IBGE malha municipal](https://www.ibge.gov.br/geociencias/organizacao-do-territorio/malhas-territoriais/15774-malhas.html); [IBGE API de malhas](https://servicodados.ibge.gov.br/api/docs/malhas?versao=4)).
- **Integration insight (traceable):** the IBGE municipality code is the natural **join key** to ZARC's per-municipality data — the two official sources interlock cleanly, which de-risks the GIS↔climate link.
- **Access:** official IBGE REST API (adapter-friendly) + downloadable meshes.
- **Abstention rule:** location cannot be resolved to a covered municipality → cannot ground the request spatially; ask the user to refine location.
- **Needs validation:** GIS confirms resolution matches ZARC's municipality keys and the current administrative-division vintage.

### 3.3 Agronomist / crop scientist — _the integrator_

- **Dimension:** feasibility criteria, crop-cycle structure, and management windows (integrates the others).
- **Question:** given the conditions and a covered crop, what are the cycle, the management windows, and the feasibility criteria, with sources?
- **Candidate — Embrapa technical corpus.** The "Cultivos, criações e sistemas de produção" catalog of production systems, the Ageitec / Árvores do Conhecimento knowledge trees, and the Conteúdos Técnicos repository (pre-production / production / post-production) ([Embrapa — cultivos e sistemas](https://www.embrapa.br/cultivos-criacoes-e-sistemas-de-producao); [Ageitec](https://www.embrapa.br/busca-de-solucoes-tecnologicas/-/produto-servico/47/ageitec---agencia-embrapa-de-informacao-tecnologica); [Embrapa — conteúdos técnicos](https://www.embrapa.br/conteudos-tecnicos)).
- **What it offers:** per-crop production systems with climate, planting season, cultivars, soil, fertilization, spacing, pests, diseases, harvest — the raw material for cycles and management windows.
- **Access:** human-readable web content; **needs curation/structuring for RAG** (no unified API). This is work, not an endpoint swap.
- **Abstention rule:** no Embrapa (or other registered) production system for the crop → no cycle/management grounding; abstain and guide.
- **Needs validation:** agronomist selects which production systems are authoritative and current, and maps them to the feasibility-rule structure.

### 3.4 Olericulture & small-scale fruit — _the audience fit_

- **Dimension:** vegetable and small-fruit specifics for small-scale/family/urban growers.
- **Question:** for this vegetable/fruit, what are the per-species requirements (spacing, cycle, harvest), suitable cultivars, and low-input options for this audience?
- **Candidate — Embrapa Hortaliças.** Olericulture production systems, seed/cultivar technology, and low-input species suited to family and urban farming (including PANC) ([Embrapa Hortaliças — pesquisa](https://www.embrapa.br/web/hortalicas/pesquisa); [Embrapa — hortaliças PANC para agricultor familiar/urbano](https://www.embrapa.br/busca-de-noticias/-/noticia/100591546/sistemas-sustentaveis-e-hortalicas-panc-sao-destaques-da-embrapa-na-agrobrasilia-2025)).
- **Key coupling with ZARC:** many leafy vegetables are **not** in ZARC, so their _climate-risk_ dimension may be ungrounded even when olericulture grounds the _agronomic_ dimension. Consequence under D9: such a crop is partially covered — the olericulture dimension answers, the climate-risk dimension abstains/guides — rather than being faked.
- **Access:** Embrapa Hortaliças web content; curation needed for RAG.
- **Abstention rule:** no registered source for the species → abstain and guide.
- **Needs validation:** olericulture expert confirms authoritative systems and audience fit, and flags which species lack ZARC so the partial-coverage behavior is correct.

### 3.5 Soil science — _the "I don't know my soil" case_

- **Dimension:** soil properties, fertility, and the very common unknown-soil situation.
- **Question:** what does the soil here allow, and if it is unknown, what should be measured first?
- **Candidate — Embrapa soils corpus.** SiBCS (national soil taxonomy), **BD-Solos** (public database of georeferenced soil profiles with morphological, physical, chemical, mineralogical and fertility data), the **PronaSolos** national soils platform (MAPA-coordinated, SIGWeb data portal), and the Mapa de Solos do Brasil ([SiBCS](https://www.embrapa.br/web/solos/sibcs); [BD-Solos](https://www.embrapa.br/busca-de-solucoes-tecnologicas/-/produto-servico/2236/banco-de-dados-de-solos---bd-solos); [PronaSolos](https://www.embrapa.br/en/pronasolos); [PronaSolos SIGWeb portal](https://www.embrapa.br/busca-de-solucoes-tecnologicas/-/produto-servico/9076/portal-de-dados-da-plataforma-tecnologica-pronasolos-em-ambiente-sigweb)).
- **What it offers:** regional and typal soil classification and profile data at **survey/map scale**.
- **Access:** BD-Solos public query; PronaSolos SIGWeb; downloadable maps — GIS/web, curation needed for RAG.
- **Key limit (honest):** this is map-scale, **not the producer's plot**. Plot-level fertility usually needs a **low-cost local soil test** → guided data collection; the unknown-soil case defaults to collect-first or a conservative recommendation.
- **Abstention rule:** no registered soil basis for the plot → abstain on the soil dimension and request a soil test or recommend conservatively.
- **Needs validation:** soil scientist defines the minimum low-cost characterization protocol and the unknown-soil rule.

### 3.6 Water / irrigation (hydrology)

- **Dimension:** regional water context and the plot's water availability and quality.
- **Question:** is water a limiting factor here, and what availability/quality basis exists?
- **Candidate — ANA (national water agency).** The **SNIRH** national water-resources information system and **ANA open data** (river and reservoir levels, flows), plus the **Portal da Qualidade da Água** (RNQA water-quality network); complemented by Agritempo (irrigation need) and Embrapa (crop water requirement) ([SNIRH — o que é](https://www.snirh.gov.br/portal/snirh-1/o-que-e); [ANA dados abertos](https://www.gov.br/ana/pt-br/assuntos/noticias-e-eventos/noticias/ana-disponibiliza-novo-site-com-dados-abertos-do-sobre-recursos-hidricos-1); [ANA — Portal da Qualidade da Água](https://www.gov.br/ana/pt-br/assuntos/noticias-e-eventos/noticias/ana-lanca-portal-da-qualidade-da-agua)).
- **What it offers:** basin/region-scale water-resource status and water-body quality; irrigation-need bulletins.
- **Access:** SNIRH portal; ANA open-data platform; Qualidade da Água portal; Agritempo web.
- **Key limit (honest):** ANA/SNIRH describe **water bodies and basins**, not the producer's on-plot irrigation source. Plot availability/quality usually needs measurement or declaration → guided collection when water is limiting.
- **Abstention rule:** no registered water basis for the plot's source → abstain on the water dimension; collect-first when limiting.
- **Needs validation:** hydrology/irrigation expert sets water-requirement calculation per crop/environment and the collect-first rule.

## 4. Remaining critical-MVP dimensions — candidate sources (to scout deeper and vet)

Named here so the registry is complete and nothing is invented; each still needs a deeper reconnaissance pass and domain + curation sign-off before registration. None is registered at launch (D9: ZARC only). **Soil and water are now promoted to full briefings in §3.5–§3.6** and removed from the table below.

| Dimension / agent                      | Candidate official sources (to vet)                                                                    | Note / caveat                                                                  |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| Plant pathology & IPM                  | Embrapa; MAPA **Agrofit** (registered phytosanitary products)                                          | Agrofit informs, never auto-prescribes (non-goal); triage refers out           |
| Plant nutrition / inputs               | Embrapa; state fertilization-recommendation manuals                                                    | Many are **state-level**, not nationwide — a coverage/region nuance            |
| Rural economics / policy               | **CONAB**; **IBGE** (PAM/SIDRA production & area); CEPEA/ESALQ (prices); MAPA policy (PRONAF/PAA/PNAE) | CEPEA price data has **use restrictions** — curation must check license        |
| Legal-regulatory / LGPD                | MAPA (Agrofit, SIPEAGRO); Planalto legislation; **ANPD** (LGPD)                                        | Feeds what the product must _not_ recommend; data-protection for engineering   |
| Post-harvest / nutrition (SAN)         | Embrapa; official food-composition tables (e.g., TBCA); Ministério da Saúde                            | For surplus/own-consumption and SAN prioritization                             |
| Scientific-source curation             | — (not a data source)                                                                                  | Runs the registration rule §1; accept/reject, license, versioning              |
| Rural extension / instructional design | — (pedagogy, not a data source)                                                                        | Shapes how grounded content is communicated; may reuse Embrapa/EMATER material |
| Agricultural instrumentation           | Metrology/standards (e.g., INMETRO); sensor datasheets                                                 | Spec/accuracy, not agronomic truth; bridges to engineering/IoT                 |
| Resilience (instructional)             | Civil-defense / preparedness guidance; Embrapa storage content                                         | Out of M1; instructional-only in MVP (FR-12)                                   |

## 5. Consolidated status

| Source                               | Dimension                              | Official?             | Status                  | Access                              |
| ------------------------------------ | -------------------------------------- | --------------------- | ----------------------- | ----------------------------------- |
| ZARC/MAPA                            | Climate-risk / planting window         | Yes (MAPA)            | **Registered (launch)** | Panel/SISZARC/app; programmatic TBD |
| IBGE (meshes + Localidades)          | GIS / municipality                     | Yes (IBGE)            | Candidate (strong)      | Official REST API                   |
| INMET (BDMEP)                        | Observed weather                       | Yes (INMET)           | Candidate               | Official API                        |
| Agritempo                            | Agromet monitoring                     | Yes (Embrapa/Unicamp) | Candidate               | Web system                          |
| Embrapa production systems / Ageitec | Agronomy / crop cycles                 | Yes (Embrapa)         | Candidate               | Web (needs curation for RAG)        |
| Embrapa Hortaliças                   | Olericulture                           | Yes (Embrapa)         | Candidate               | Web (needs curation for RAG)        |
| Others in §4                         | Soil, health, water, economics, legal… | Mostly official       | Candidate (to scout)    | Mixed                               |

## 6. What this changes for the build

- **Slice 0 and the agents are unaffected** — they are source-agnostic; registering ZARC first and others later is configuration + curated knowledge, not new agents or architecture (`05` §3, NFR-14).
- **The validation matrix (`03` §6) is populated from the registered sources:** positive cases = what ZARC (and later sources) ground; negative cases = abstain/guide elsewhere. It grows as sources are registered.
- **Partial coverage is explicit:** a crop can be grounded on one dimension (e.g., olericulture) and abstaining on another (e.g., climate-risk) — the agent answers what it can and declines what it cannot, per dimension.

## 7. Sources

- Official/public sources linked inline in §3–§4 (MAPA/ZARC, Embrapa, IBGE, INMET, Agritempo). Public-domain official material, rephrased for licensing compliance; re-verify before registration. These are **PM reconnaissance candidates**, not agronomic or fitness conclusions — domain and source-curation agents validate before any source beyond ZARC is registered (D9).
- Internal: `05` §4 (D9), §5 (M1); `03` §6 (validation matrix); `01-foundation/03` (coverage package); `00-discovery/01-domain-experts.md` (domain roster).
