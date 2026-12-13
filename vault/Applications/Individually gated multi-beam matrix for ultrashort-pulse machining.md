---
tags: ["application"]
aliases: ["gated-multibeam-usp-scanner"]
lane: "Optics and beam shaping for laser systems"
score: 2.74
verdict: "Withdrawn: market rule not passed, no advantage at equal power"
verdict_2030s: "Doubtful"
score_2030s: 2.84
market_rule: "Fails"
---
# Individually gated multi-beam matrix for ultrashort-pulse machining

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout (hard rules 1, 4 and 5). Not a recommended innovation.

> [!summary] In one sentence
> Individually gated multi-beam optics for [[Ultrashort-pulse laser|ultrashort-pulse lasers]] work and have been built with 8, 16 and 64 beams, but no claim survives: 8 gated beams are listed as available on cylinder machines, and at equal power one fast beam removed more material.

**Replaces / complements:** Proposed to replace single-beam [[Galvanometer scanner|galvanometer]] scanning for non-periodic texturing of tools, moulds and embossing plates, and to compete with fixed [[DOE]] heads, kilowatt [[SLM|SLMs]] and [[Polygon scanner|polygon scanners]].

**Key number:** The reported "factor of around 30" is against a single beam at about one twentieth of the power, so about 1.5x per watt.

**Rank:** first run 6 of 16 failed candidates, weighted score 2.74 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 7 of 16, score 2.84, critic "Doubtful", market rule "Fails" - see [[Evaluation Matrix 2030s]]

## How it works
An ultrashort-pulse laser removes material with almost no melt only when each pulse carries modest energy, so a 1 kW source has to be spread over many spots or one very fast spot. A DOE splits one beam into many copies that all do the same thing; an SLM can change the pattern, but slowly; a polygon scanner sweeps one spot very fast along straight lines. The idea combines a DOE with one [[AOM]] channel per beamlet, which either sends its pulse to a beam dump or lets it through to the scanner, so the matrix works like a dot-matrix printer. The MultiFlex project built an 8 x 8 arrangement relayed through a galvanometer scanner ([ILT Annual Report 2023](https://www.ilt.fraunhofer.de/content/dam/ilt/en/documents/annual_reports/ar23/ab2-oberflächentechnik-und-formabtrag-vedder/ar23_p35_en_MultiFlex%20%20Multi-beam%20processing%20of%20non-periodic%20structures.pdf)).

## What it promised and what survived
The promise was 30x the throughput of single-beam scanning. What survived:
- Per-beamlet switching at pulse rate (1-3 MHz on eight beams), which fixed DOE heads cannot do ([Bruening 2021](https://www.frontiersin.org/journals/advanced-optical-technologies/articles/10.1515/aot-2021-0025/pdf)).
- Finer resolution: 10 µm spots against about 50 µm for the single fast beam.
- The factor of around 30 for the 64-beam prototype, as reported by the developers and not peer reviewed.

## Why it failed
- **Market.** Schepers lists up to 8 individually controlled beams as "Currently Available" on its cylinder machines, with 16 in development; the scout could not show they exclude ultrashort-pulse sources ([Schepers](https://www.schepers-digilas.de/)).
- **Equal power.** In the same paper one 300 W beam on a 25 m/s cylinder removed 25-27 mm³/min of copper against 16.3 mm³/min for eight gated beams from 300 W.
- **Efficiency.** 78% for the eight-beam unit; unused pulses go to a beam dump.
- **Scaling.** The 2021 authors state a ceiling of 16-24 spots; no per-beamlet data exist for the 64-beam unit.
- **Recency.** No 2022 or later primary paper was opened; 64-beam results exist only in project reports.
- No paper, project, patent filing or product on the 64-beam matrix since 2023.

## What would have to change to reopen it
The only part not shown to be on sale is the galvanometer-scanner variant for flat and free-form parts, and the debate found it has no measured advantage of its own. The findings list what would be needed: a comparison at equal power against polygon scanning and SLM "optical stamping", peer-reviewed data for the 64-beam unit, cost data for 64 RF channels and dumped laser power, and a named industrialiser.

## Under the 2030s horizon
Time was never the obstacle: a prototype existed in 2023 and silence followed, not a qualification queue. The only form not shown to be on sale, the galvanometer-scanner variant, has no measured advantage. The critic finds one point slightly harsh: the equal-power test compared 10 µm gated spots with a spot of about 50 µm, so a fine-feature window is untested, not refuted. But the institute holding the only 64-beam prototype has omitted it from its kilowatt strategy lists since 2024 and backs polygon scanning and SLM stamping instead. **Critic: doubtful.** Market rule: fails, unchanged (Schepers).

From `findings/gated-multibeam-usp-scanner/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [MultiFlex CORDIS report](https://cordis.europa.eu/project/id/825201/reporting)
- [Fraunhofer ILT Annual Report 2023, p. 35](https://www.ilt.fraunhofer.de/content/dam/ilt/en/documents/annual_reports/ar23/ab2-oberflächentechnik-und-formabtrag-vedder/ar23_p35_en_MultiFlex%20%20Multi-beam%20processing%20of%20non-periodic%20structures.pdf)
- [Bruening, Gillner, Du, Adv. Opt. Technol. 2021](https://www.frontiersin.org/journals/advanced-optical-technologies/articles/10.1515/aot-2021-0025/pdf)
- [Cascaded-AOM paper, Appl. Opt. 2023 (not verified)](https://pubmed.ncbi.nlm.nih.gov/37133114/)
- [Schepers vendor page](https://www.schepers-digilas.de/)
- [Pulsar Photonics / SCANLAB](https://www.scanlab.de/sites/default/files/2021-06/10-15-Mikroproduktion_3_21_Pulsar_Scanlab-online.pdf)
- [ILT 1 kW release, 2024](https://ilt.fraunhofer.de/content/dam/ilt/en/documents/Publication-and-Press/press_release/2024/pr-1kw-laser-trumpf-english.pdf)
- [Santec SLM-310](https://www.laserfocusworld.com/optics/article/55311045/santec-lcos-spatial-light-modulators-enable-next-gen-laser-processing)

Full source list and debate: `findings/gated-multibeam-usp-scanner/final.md`
