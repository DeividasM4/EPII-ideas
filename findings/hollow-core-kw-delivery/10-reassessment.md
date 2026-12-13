# Reassessment under the 2030s horizon: All-fibre hollow-core delivery cable for single-mode kilowatt continuous-wave lasers

- **Slug:** `hollow-core-kw-delivery` | **First-run outcome:** WITHDRAWN by the scout after round 1 (critic's verdict UNSATISFIED). Reason: hard rule 1 not passed for the fibre (1 um hollow-core fibre for "high-power laser transmission" is a catalogue item at YOFC and Linfiber, and the scout could not show a kilowatt assembly is unavailable on request); the unsold part (the kilowatt termination) has no measured advantage; no civilian industrial demand documented.

Worked only from the files in this folder. No new sources or searches. Dates in the milestone table are my back-calculation from a 2039 deadline, not sourced forecasts.

## Claim under the wider horizon
By the early-to-mid 2030s a laser or fibre maker offers a jacketed, connectorised, kilowatt-rated hollow-core feeding cable for single-mode and narrow-linewidth CW fibre lasers, used where the laser must stand tens to hundreds of metres from the work or where the delivery fibre's SBS limit caps the source. This is narrower than the proposal: it is a product for specific long-reach and narrow-linewidth cases, not a general replacement of the 3-20 m solid feeding fibre.

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| The fibre is already a catalogue item (YOFC HCF-235/370-1μm, ≤2 dB/km, <https://en.yofc.com/view/2962.html>; Linfiber DTF-IR 1064-S, <https://www.linfiber.com/product/11.html>); a kilowatt assembly may be orderable on request | No | Market rule, unrelated to time. More years make it more likely, not less, that the assembly is simply sold. See "Market rule" below. |
| The termination (AR-coated splice, cladding light stripper, end cap), the only unsold part, has no measured advantage: 85-90% spliced vs 95% lens-coupled (<https://api.creol.ucf.edu/Publications/17079.pdf>); stability evidence is one 2-hour run | Partly | The efficiency deficit is a measured fact today and not a timing matter. The claimed benefit of splicing is long-term stability in a moving environment, which can only be shown by long tests; that part is a maturity gap that a decade can close. Whether it closes in favour of the spliced version is open. |
| No non-defence requirement for single-mode kilowatts beyond about 20 m; Fujikura calls 20 m "long enough" for most machines | No, with one exception | Demand is not created by waiting. The exception is the one place where the scout's concession rested on the date: Saudi Aramco's downhole programme (co-owner of the Southampton patent for multi-kW delivery to subsurface tools, <https://patents.google.com/patent/US11555958B2/en>) was set aside as "not a 2030 manufacturing use". Under a 2030s horizon the date no longer excludes it. The rest of that concession stands: no single-mode specification was found in it, and Foro Energy served the same application with multimode solid fibre. |
| Solid tapered fibre has delivered kilowatt single-mode light over more than 100 m (<https://www.cambridge.org/core/journals/high-power-laser-science-and-engineering/article/highfidelity-delivery-of-kilowattlevel-singlemode-lasers-through-a-tapered-multimode-fiber-over-one-hundred-meters/D41D9468B46E4DCE1E52D30C6827FE7D>, excerpt) | No | Extra years help this incumbent in the 50-100 m factory case. The hollow-core advantage holds only at lengths or linewidths where glass nonlinearity is the cap: about 16x in power x length against the best solid research fibres (scout's arithmetic), and the SBS relief measured by CREOL (2.2 kW at 86 GHz through 104.5 m against a calculated 9.9 m limit for comparable solid fibre). |
| Lifetime: longest test 2 hours; coupling loss rises from 0.17 dB to 0.27-0.29 dB at full power; an earlier study reports end-face failure at 1 kW (excerpt) | Yes | A qualification matter. Thousand-hour tests, then field years, fit comfortably before 2039. Nobody is reported to be running them. |
| Sealed core and gas (nitrogen Raman lines at about 2 kW; no purging or evacuation data) | Yes | Engineering work for which the horizon gives time; telecom hollow-core cabling faces the same sealing question at volume (YOFC reports more than 10,000 core-km delivered, <https://tech.ifeng.com/c/8wPLgfuiHZt>, excerpt). |
| Motion and cabling: static drums only; no jacketed CW cable, standard connector or interlock | Yes | Product engineering. Hollow-core cables with launch systems are already built for ultrafast lasers at 2-20 m (<https://www.photonic-tools.de/for-ultrafast/llk-ukp/>), so the cable form is not new, only the CW kilowatt rating. |
| Power ceiling 2.2 kW single-mode against 10 kW single-mode lasers on sale; 10 kW in simulation only | Partly | Time allows larger-core fibres to be drawn and tested; the authors' own model says a larger core makes splice mode-match and bend loss harder, so this is not time alone. |
| No price; hollow-core pricing "not yet stable" (<https://sns.sseinfo.com/resources/images/upload/202509/2025091216530091165935804.pdf>, excerpt) | Yes | Telecom volume, not this application, sets the cost curve, and it has years to run. |
| No laser maker names CW kilowatt hollow-core delivery as a development target | Partly | No statement exists. The folder does show the structural step that would precede one: Han's Laser announced in June 2026 that it would buy 51% of Linfiber (<https://m.jiemian.com/article/14660292.html>, excerpt), YOFC's affiliate Everfoton co-authored the primary paper, and Coherent co-authored the CREOL paper. Ownership is not a roadmap, and I do not present it as one. |

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| A named civilian requirement: length, power, beam quality | about 2029 | A laser maker, integrator or end user (Aramco is the only civilian name in the folder) | None beyond the Aramco patent. This is the gating item. |
| 1000-hour test at kilowatt level on a spliced, end-capped link, with loss and M² before and after | about 2029 | YOFC/Everfoton, Linfiber/Han's Laser, NUDT, CREOL/Coherent | None reported. Longest run is 2 hours (<https://arxiv.org/pdf/2505.01852>). |
| Gas control in the sealed core; end-cap survival | about 2030 | Same | None. |
| Jacketed cable with standard connector and interlock, tested under flexing at power | about 2031 | Laser makers; ultrafast hollow-core cable makers (Photonic Tools, TRUMPF, GLOphotonics) | Cable form exists for ultrafast only. A 2 m, 14 um-mode-field, 1.3 kW spliced variant with no bend loss down to 13 cm diameter is reported (<https://opg.optica.org/abstract.cfm?URI=ol-51-19-5637>, abstract only). |
| Single-mode 3 kW or more through tens of metres | about 2032 | Same groups | Simulation only (core above 35 um for 10 kW). |
| Laser option or cable on a price list; field use | about 2034 | Han's Laser/Linfiber, Everfoton, Coherent | None announced. |

The technical milestones are the kind a decade resolves, and the supply chain exists. The first row does not depend on time.

## What the longer horizon makes worse
- **Solid-core delivery keeps improving.** IPG's bottleneck fibre already gives 10-20 m at 1 kW (<https://patents.google.com/patent/US10951000B2/en>); tapered solid fibre has reached more than 100 m at kilowatt single-mode (excerpt). By the 2030s the factory-floor case (up to about 100 m) is likely to be met in solid glass, with standard connectors and no gas or Raman-stripping grating. The hollow-core case shrinks to lengths well beyond 100 m and to narrow-linewidth sources.
- **Lens-coupled hollow-core cables** are an existing product class for ultrafast lasers. Extending them to CW kilowatts would take the application without the spliced termination, which is the only unsold element.
- **The market rule tightens with time.** With fibre on two catalogues and a laser maker buying one of the suppliers, the likeliest path is that a kilowatt assembly becomes orderable early in the horizon. That is industrial use, but it removes the candidate from the project's scope.
- **Compact lasers at the machine.** The critic's point that a rack laser can sit at the tool and be fed electrically does not weaken with time.

## Market rule
Unchanged. As the folder stands the candidate **fails** hard rule 1 for the fibre: 1 um hollow-core fibre for "high-power laser transmission" is listed by YOFC and Linfiber with custom length and cables, and the scout conceded it could not show that a kilowatt assembly is refused. Neither party found a cable, laser option or service actually rated for CW kilowatt single-mode delivery, and no vendor statement was obtained. The candidate stays flagged as on the market; the assessment above is on merit only.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1 Improvement / usefulness | 2 kW over 2.45 km at M² 1.29; no named civilian buyer beyond about 20 m | Physics unchanged. Usefulness narrows to links well over 100 m and narrow-linewidth delivery; the Aramco downhole case is no longer excluded by date but still lacks a single-mode requirement. |
| 2 Replacement difficulty | Splices to a 20/250 um output; no cable, connector or interlock; Raman-stripping grating per laser | Better: cabling and connectors are engineering that fits the horizon. The per-laser grating remains. |
| 3 Time to industry | TRL 4-5; 2-hour test; no developer | Clearly better. The obstacles here were maturity and qualification, and the fibre supply chain is in volume production for telecom. |
| 4 Development cost | Existing draw towers, splicers, standard parts | Unchanged. |
| 5 Unit price at volume | No price; pricing not stable | Likely better as telecom volume grows; no figure in folder. |
| 6 Manufacturability | Stack-and-draw; >10,000 core-km for telecom; splice shown in five trials | Unchanged to better. |
| 7 Evidence quality | Four groups, three countries, two with industrial co-authors; no lifetime, flexing or gas data | Unchanged; no new sources allowed. |
| 8 Incumbent's own roadmap | Bottleneck fibre 10-20 m; tapered solid fibre >100 m; 10 kW single-mode lasers | Worse for the short-link case: the incumbent has until 2039 to productise 100 m-class solid delivery. Glass nonlinearity still caps it at long length and narrow linewidth. |
| 9 Market size and pull | Documented pull is defence and Aramco downhole | Unchanged, except that the downhole case now falls inside the horizon. |
| 10 Open space | No CW kilowatt product; absence read as lack of civilian demand | Narrower: Han's Laser/Linfiber and YOFC/Everfoton are positioned to ship, which is also why rule 1 is at risk. |
| 11 Supply chain and regulation | Defence-oriented motivation and funding noted | Unchanged. |

**Status:** STANDS-NARROWED (on merit only: the replicated physics, an existing volume fibre supply chain and obstacles that were mostly qualification time give a believable 2030s path for long-reach and narrow-linewidth single-mode delivery; it still fails hard rule 1 for the fibre, and civilian demand, which time does not supply, remains undocumented)
