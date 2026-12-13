# Reassessment under the 2030s horizon: Individually gated multi-beam matrix for scanner-based ultrashort-pulse machining of non-periodic structures

- **Slug:** `gated-multibeam-usp-scanner` | **First-run outcome:** WITHDRAWN by the scout after round 1 (critic's verdict UNSATISFIED). Reason: hard rule 1 not passed (Schepers lists up to 8 individually controlled beams as "Currently Available" on its cylinder machines and the scout could not show they exclude ultrashort-pulse sources); hard rule 4 not met (no 2022+ primary paper opened); no throughput advantage per watt at equal power.

Worked only from the files in this folder. No new sources or searches. Dates in the milestone table are my back-calculation from a 2039 deadline, not sourced forecasts.

## Claim under the wider horizon
The only form not shown to be on sale is the galvanometer-scanner variant: a module that gates 16-64 ultrashort-pulse beamlets individually for non-periodic texturing of flat and free-form tools, offered by a machine builder some time in the 2030s. The folder gives no measured advantage for that variant over the methods a kilowatt source would otherwise use, so the wider horizon leaves the claim without a reason for anyone to build it.

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| Function already sold on cylinders: Schepers lists "up to 8 individually controlled laser beams" as "Currently Available" (<https://www.schepers-digilas.de/>); the scout could not show the option excludes USP sources | No | Market rule, unrelated to time. |
| No gain at equal power: one 300 W beam on the fast cylinder removed 25-27 mm³/min of copper against 16.3 mm³/min for eight gated beams from the same 300 W (<https://www.frontiersin.org/journals/advanced-optical-technologies/articles/10.1515/aot-2021-0025/pdf>). The gated comb bought resolution (10 µm vs about 50 µm spots), not removal per watt | No | A measured result about the method, not about its maturity. |
| The 30x figure is against a single beam at about one twentieth of the power, about 1.5x per watt; no comparison with polygon scanning or SLM stamping exists (<https://cordis.europa.eu/project/id/825201/reporting>) | Partly | The missing comparison could be run in the extra years. Nothing in the folder indicates it would favour gating, and nobody is reported to be running it. |
| Developer has moved on: no paper, project, patent or product on the 64-beam matrix since 2023; Fraunhofer ILT's 2024-2026 kilowatt-USP strategy lists omit it (<https://www.ilt.fraunhofer.de/en/press/press-releases/2026/3-26-high-power-lasers-at-akl26.html>) | No | A longer horizon gives time for a restart but supplies no reason for one. The scout conceded it had no explanation that favours the candidate; I do not reverse that. |
| No named industrialiser; three MultiFlex companies announced nothing in three and a half years; the 2027 date had no basis | No | The prototype reached the scout's TRL 6 in 2023. What followed was not a qualification delay but silence, so the obstacle was never the calendar. |
| Scaling: 2021 authors state a ceiling of 16-24 spots from crystal and optics size; no per-beamlet power, uniformity, extinction or transmission data for the 64-beam unit | Partly | Component progress over a decade could lift the ceiling, and the data could be published. No evidence of either. |
| SLM "optical stamping" does not need pulse-rate switching, so switching speed does not decide the comparison; no texture class identified where only gating works | No | Not time-related, and the SLM side improves with time. |
| Cost and dumped power: unused pulses go to a beam dump on top of 22% optical loss; 64 RF channels; no cost data | Partly | Laser cost per watt may fall over the horizon, which makes dumped power cheaper. It makes the rival uses of the same watts cheaper by the same amount. |
| No 2022+ peer-reviewed primary paper opened (hard rule 4) | No | Cannot be answered without new sources, which this reassessment does not fetch. Rule 4 stays unmet. |

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| Equal-power comparison against a polygon scanner and against stamp-wise processing on a kilowatt SLM, showing a texture class where gating wins | about 2029 | Fraunhofer ILT (holds the prototype) | None. ILT presents polygon and optical stamping as its kilowatt routes. |
| Per-beamlet power, uniformity, extinction and transmission of a 64-beam unit at 640 W or more, peer reviewed | about 2029 | ILT, AA Opto-Electronic | None since the one-page 2023 annual-report item. |
| A machine builder or scan-head maker commits to a product | about 2031 | LASEA, Amplitude, Schepers, Pulsar Photonics / SCANLAB | None. Schepers develops 16 beams for cylinders; the Pulsar/SCANLAB four-beam switchable head (2021) led to no product found. |
| Pilot use at a tool-texturing shop; catalogue option | about 2034 | Same | None. |

The schedule itself is easy: every part is an existing product class and a prototype exists. What is missing is the first row, and it is missing because the available evidence points the other way.

## What the longer horizon makes worse
- **Polygon scanning.** Already demonstrated at 1 kW and up to 1 km/s (ILT with a TRUMPF source, <https://ilt.fraunhofer.de/content/dam/ilt/en/documents/Publication-and-Press/press_release/2024/pr-1kw-laser-trumpf-english.pdf>). The 2021 paper's own lesson is that fast motion of one beam matches or beats the gated comb per watt.
- **SLM stamping.** 1 kW-rated modulators are on sale (Santec, <https://www.laserfocusworld.com/optics/article/55311045/santec-lcos-spatial-light-modulators-enable-next-gen-laser-processing>) and ILT reports stamping speeds processing "by a factor of five" in some cases. Frame rate and power handling have a decade to improve, and stamping wastes no pulses to a dump.
- **Cylinder gated multi-beam** is already sold with 8 beams and 16 in development, covering the parts that can be spun.
- **The developing institute** has had since 2023 to continue and has advertised other routes. More years extend that record rather than repair it.

## Market rule
Unchanged. As the folder stands the candidate **fails** hard rule 1: individually controlled multi-beam is an orderable option on Schepers cylinder machines and the scout could not show that it is not delivered with ultrashort-pulse sources. No scanner-based gated module was found as a product from any supplier (search-level negative), and the critic did not count ILT's partner access to the prototype as a paid pilot service. The candidate stays flagged as on the market; the assessment above is on merit only.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1 Improvement / usefulness | About 1.5x per watt vs slow single-beam galvo; worse than one fast beam at equal power; gain is resolution | Unchanged. |
| 2 Replacement difficulty | Module of existing component classes; calibration of 64 paths and usable field unquantified | Unchanged. |
| 3 Time to industry | Scout's TRL 6 in 2023; nothing since | Better on the calendar only: a TRL 6 module could reach a catalogue well before 2039 if anyone chose to build it. No one has. |
| 4 Development cost | No evidence; existing parts | Unchanged. |
| 5 Unit price at volume | 64 RF drivers; dumped power plus 22% loss; laser of order 1000 EUR/W (critic's cited figure) | Slightly better if laser cost per watt falls; no figure in folder, and rivals benefit equally. |
| 6 Manufacturability | Existing product classes; 16-24 spot ceiling per 2021 authors | Unchanged. |
| 7 Evidence quality | CORDIS report and one-page annual report; only full paper is 2021 on the cylinder machine | Unchanged; rule 4 still unmet. |
| 8 Incumbent's own roadmap | 1 kW polygon at up to 1 km/s; 1 kW SLMs; stamping up to 5x | Worse: both get the extra decade and are the developer's own preferred routes. |
| 9 Market size and pull | Buyers named as project partners; no stated requirement or order | Unchanged. |
| 10 Open space | No scanner-based product; absence read as developers judging it not worth pursuing | Unchanged. |
| 11 Supply chain and regulation | No evidence in folder | Unchanged. |

**Status:** STILL-FAILS (time was never the obstacle: the prototype existed in 2023, but the only full measurement shows no removal-rate gain per watt over one fast-scanned beam, the developer has since backed polygon and SLM stamping, which gain most from the extra years, and the function is already sold on cylinder machines so hard rule 1 fails as well)
