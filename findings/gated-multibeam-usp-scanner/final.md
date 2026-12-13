# Individually gated multi-beam matrix for scanner-based ultrashort-pulse machining of non-periodic structures - final summary

- **Slug:** `gated-multibeam-usp-scanner` | **Lane:** Optics and beam shaping for laser systems (beam splitting, modulators, scanners) | **Debate rounds:** 1 | **Critic's last verdict:** UNSATISFIED | **Outcome: WITHDRAWN** by the scout in the round-1 reply (hard rule 5). Reason: hard rule 1 not passed (Schepers lists up to 8 individually controlled beams as "Currently Available" on its cylinder machines and the scout could not show they exclude ultrashort-pulse sources); hard rule 4 not met (no 2022+ primary paper opened); no throughput advantage per watt at equal power.

## Claim after debate
No claim survives. What stands: individually gated multi-beam optics for ultrashort-pulse (USP) lasers work, and have been built with 8 and 16 beams on a cylinder machine (300-500 W) and with 64 beams on a galvanometer-scanner prototype (640-650 W, MultiFlex, ended June 2023).

## Replaces / complements
Proposed to replace single-beam galvanometer scanning for non-periodic texturing of tools, moulds and embossing plates, and to compete with fixed DOE heads, kilowatt SLMs and polygon scanners. After debate the relevant incumbents for a kilowatt source are polygon scanners and SLM "optical stamping", against which no comparison exists.

## Advantage that survived scrutiny
- Per-beamlet switching at pulse rate (1-3 MHz on eight beams, Bruening et al. 2021), which fixed DOE heads cannot do.
- Finer resolution: the gated comb used 10 µm spots against about 50 µm for the single fast beam.
- "Factor of around 30" against single-beam galvanometer scanning for the 64-beam prototype, as reported by the developers (not peer reviewed).

## Advantage that did not survive
- **30x:** it is against a single beam at about one twentieth of the power, so about 1.5x per watt; the 100x project goal was not reported as met.
- **Baseline misreported:** "about 2 mm³/min per beam" is each gated beam's share. In the same paper one 300 W beam on a 25 m/s cylinder removed 25-27 mm³/min of copper against 16.3 mm³/min for eight gated beams from 300 W; sixteen beams from 500 W gave 27 mm³/min.
- **Efficiency:** 78% for the eight-beam unit; unused pulses go to a beam dump.
- **Switching speed vs SLM:** conceded as not decisive, because stamp-wise SLM exposure does not need pulse-rate switching.
- **Scaling:** the 2021 authors state a ceiling of 16-24 spots; no per-beamlet power, uniformity, extinction or transmission data for the 64-beam unit.

## Path to industry and timeline
None supported. No paper, project, patent filing or product on the 64-beam matrix since 2023; Fraunhofer ILT's 2024-2026 lists of kilowatt-USP strategies (burst with galvanometers, polygon, static multi-beam, liquid-crystal shaping) omit it. No named industrialiser; the proposal's 2027 date was the scout's estimate without basis.

## Remaining risks (ranked)
1. Function already sold on cylinder machines.
2. No equal-power advantage over polygon or SLM stamping.
3. Developer appears to have moved on.
4. Cost of 64 RF channels and dumped laser power; no cost data.
5. Evidence not peer reviewed.

## Market status
Schepers (<https://www.schepers-digilas.de/>) offers up to 8 individually controlled beams as an orderable option, with 16 in development; the page does not state which laser types the option ships with, and neither party could settle this. No scanner-based gated module was found as a product from any supplier (search-level negative). Pulsar Photonics / SCANLAB ran a four-beam switchable head project ("Multiscan", 2021) with no product found. Also on sale: fixed DOE heads, kilowatt SLMs, multi-channel AOM components. ILT's access to the prototype for partners was not counted by the critic as a paid pilot service.

**Nearest surviving narrower claim:** the galvanometer-scanner variant for flat and free-form parts. The debate identified it as the only part not shown to be on sale and found it has no measured advantage of its own; the scout did not carry it forward.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1 Improvement / usefulness | 30x vs single-beam galvo at about 20x the power (about 1.5x per watt); at equal 300 W one fast beam removed 25-27 mm³/min vs 16.3 mm³/min for eight gated beams; gain is resolution, not removal rate |
| 2 Replacement difficulty | Module between laser and galvanometer scanner built from existing component classes; calibration of 64 beam paths and usable multi-beam field (10-20% of objective field per Pulsar/SCANLAB) unquantified for this unit |
| 3 Time to industry | Scout's TRL 6 (prototype in ILT application centre, end 2023); no follow-on work or product in three and a half years |
| 4 Development cost | No evidence in folder (existing parts: DOE, multi-channel quartz AOM, galvo scanner, FPGA) |
| 5 Unit price at volume | No component prices found; 64 RF drivers; more than half the laser power may be dumped, plus 22% optical loss; laser cost of order 1000 EUR/W (critic's cited figure) |
| 6 Manufacturability | Every part is an existing product class (CASTECH AOMs up to 10 channels); 2021 authors' ceiling of 16-24 spots from crystal and optics size |
| 7 Evidence quality | 64-beam results only in a CORDIS report and a one-page annual report; only full paper is 2021 on the cylinder machine; Appl. Opt. 2023 paper unopened; Fraunhofer ILT in both consortia |
| 8 Incumbent's own roadmap | 1 kW polygon scanning at up to 1 km/s (ILT with TRUMPF source); 1 kW SLMs (Santec); ILT reports optical stamping speeds processing "by a factor of five" in some cases |
| 9 Market size and pull | Target buyers named (mould texturing, embossing; Matthews International, LASEA as project partners); no stated customer requirement or order |
| 10 Open space | No scanner-based product from anyone; cylinder version sold by Schepers; absence reads as developers judging it not worth pursuing (critic's assessment) |
| 11 Supply chain and regulation | No evidence in folder |

## Sources
- MultiFlex CORDIS report: <https://cordis.europa.eu/project/id/825201/reporting>
- Fraunhofer ILT Annual Report 2023, p. 35: <https://www.ilt.fraunhofer.de/content/dam/ilt/en/documents/annual_reports/ar23/ab2-oberflächentechnik-und-formabtrag-vedder/ar23_p35_en_MultiFlex%20%20Multi-beam%20processing%20of%20non-periodic%20structures.pdf>
- Bruening, Gillner, Du, *Adv. Opt. Technol.* 10, 315 (2021): <https://www.frontiersin.org/journals/advanced-optical-technologies/articles/10.1515/aot-2021-0025/pdf>
- Cascaded-AOM paper, *Appl. Opt.* 62, 2740 (2023), not verified: <https://pubmed.ncbi.nlm.nih.gov/37133114/>
- ILT MultiSurf press release (2020): <https://ilt.fraunhofer.de/en/press/press-releases/2020/10-9-awarding-stifterverbandspreis-multisurf.html>
- Thoss and Finger, *Laser Focus World* (2020): <https://www.laserfocusworld.com/industrial-laser-solutions/article/14221591/high-throughput-ultrashort-pulse-laser-micromachining>
- Kobliha and Hauschwitz review: <https://arxiv.org/abs/2608.11861>
- Schepers vendor page: <https://www.schepers-digilas.de/>; <https://www.heliograph-holding.com/company/brands/schepers/?lang=en>; <https://www.verpackungsdruck.com/?p=25544>; <https://www.verpackungsdruck.com/?p=32649>
- Schepers/ILT 2022 abstract (excerpt): <https://publica.fraunhofer.de/entities/publication/4427239e-d92d-42a2-b570-43ddc09d8a97>
- Pulsar Photonics / SCANLAB: <https://www.scanlab.de/sites/default/files/2021-06/10-15-Mikroproduktion_3_21_Pulsar_Scanlab-online.pdf>; <https://laserfocusworld.com/lasers-sources/article/14201504/variable-multibeam-tool-enables-high-accuracy-and-throughput>; <https://www.laserfocusworld.com/directory/product/14051200/pulsar-photonics-gmbh-multibeamscanner>
- ILT kilowatt-USP strategy releases: <https://ilt.fraunhofer.de/content/dam/ilt/en/documents/Publication-and-Press/press_release/2024/pr-1kw-laser-trumpf-english.pdf>; <https://www.ilt.fraunhofer.de/en/press/press-releases/2025/5-13-report-ukp-workshop-2025.html>; <https://www.ilt.fraunhofer.de/en/press/press-releases/2026/3-26-high-power-lasers-at-akl26.html>
- Santec SLM-310: <https://www.laserfocusworld.com/optics/article/55311045/santec-lcos-spatial-light-modulators-enable-next-gen-laser-processing>
- Cailabs / LASEA static splitter: <https://www.cailabs.com/en/case-study/lasea-belgium/>
- Multi-channel AOMs: <https://www.globalspec.com/FeaturedProducts/Detail/CastechCrystals/369763/MultiChannel_AcoustoOptic_Modulators>; <https://www.l3harris.com/resources/multi-channel-acousto-optic-modulator-aom-illumination-module-spec-sheet>
- Patents: <https://patents.google.com/patent/US10183318>; <https://patents.google.com/patent/US7826130>; <https://patents.google.com/patent/US5963569>; <https://patents.google.com/patent/WO2015107044A1/en>
