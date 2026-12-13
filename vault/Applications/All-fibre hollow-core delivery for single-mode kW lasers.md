---
tags: ["application"]
aliases: ["hollow-core-kw-delivery"]
lane: "Optics and beam shaping for laser systems"
score: 2.58
verdict: "Withdrawn: fibre already on sale, no civilian demand"
verdict_2030s: "Plausible on merit (product class, links well over 100 m)"
score_2030s: 3.0
market_rule: "Fails"
---
# All-fibre hollow-core delivery for single-mode kW lasers

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout (hard rules 1 and 5). Not a recommended innovation.

> [!summary] In one sentence
> [[Hollow-core fibre]] carries about 2 kW of [[Beam quality factor M2|near-diffraction-limited]] [[CW]] light over kilometre lengths, but no claim survives: the fibre is a catalogue item, the unsold kilowatt [[Fibre termination|termination]] has no measured advantage, and no civilian industrial demand was documented.

**Replaces / complements:** Proposed to replace the solid-core feeding fibre of [[Single-mode|single-mode]] kilowatt fibre lasers (limited to metres to about 20 m). It does not replace multimode process fibres.

**Key number:** 2050 W over 2.45 km at 85.3-85.4% transmission, M² 1.29, 0.168-0.175 [[Fibre attenuation|dB/km]] at 1080 nm.

**Rank:** first run 9 of 16 failed candidates, weighted score 2.58 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 4 of 16, score 3.00, critic "Plausible on merit (product class, links well over 100 m)", market rule "Fails" - see [[Evaluation Matrix 2030s]]

## How it works
In a solid-core delivery fibre at kilowatt power, the glass converts the light to a longer wavelength ([[Raman scattering]]) or reflects it ([[SBS]]); both effects grow with length, so power times length is capped. An anti-resonant hollow-core fibre guides light in an air-filled hole surrounded by a ring of thin glass tubes, so only about 10^-5 of the light overlaps glass. What was new in 2025-2026 was not the fibre type but three things: loss low enough at 1 µm, a fusion splice from the laser's solid output fibre followed by a cladding light stripper in place of lens coupling, and a sealed glass end cap on the output ([Shi 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12511546)).

## What it promised and what survived
The promise was a delivery cable for single-mode kilowatts beyond the metres to about 20 m that solid-core fibre allows. What survived:
- The physics: 2 kW over 2.45 km with beam quality preserved (M² 1.26 at source, 1.29 at output), with kilowatt delivery replicated by several groups.
- About 16x in power x length against the best solid-core research fibres (scout's arithmetic).
- SBS relief for narrow-linewidth light: 2.2 kW through 104.5 m, lens-coupled ([CREOL](https://doi.org/10.1364/OPTICA.495806)).

## Why it failed
- **Market.** 1 µm hollow-core fibre for "high-power laser transmission" is a catalogue item at YOFC and Linfiber; catalogue fibre at ≤2 dB/km already suffices for a 100 m link. The scout could not show a kilowatt assembly is unavailable on request.
- **The termination**, the only unsold part: the spliced link gives 85-90% before the end cap against 95% for lens coupling; stability evidence is one 2-hour run.
- **Demand.** No non-defence requirement for single-mode kilowatts beyond about 20 m was found. Fujikura calls 20 m "long enough" for most processing machines. Documented pull is directed energy and beam combining.
- Solid tapered fibre has delivered kilowatt single-mode light over more than 100 m.
- No test of 100 hours or more, and no flexing, connector, price or industrialiser evidence.

## What would have to change to reopen it
The nearest narrower claim is the kilowatt termination alone, and the debate found it has no demonstrated advantage. The findings list what is missing: a documented civilian buyer, lifetime data for the splice and end cap (an earlier study reports end-face failure at 1 kW), control of gas in the sealed core (nitrogen Raman lines appear at about 2 kW), and motion, cabling and connector tests.

## Under the 2030s horizon
The technical obstacles were maturity and qualification, which the horizon covers. The critic notes the claim was quietly broadened to a jacketed, connectorised kilowatt cable that a lens-coupled design would also satisfy: what is plausible is the product class, for links well over 100 m and narrow linewidth, not the spliced termination, which still has no measured advantage. Not answered: demand. No civilian requirement for single-mode kilowatts beyond what solid fibre will deliver is in the folder. **Critic: plausible on merit, for the class only.** Market rule: fails, and a longer horizon makes an orderable kilowatt assembly more likely, not less.

From `findings/hollow-core-kw-delivery/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, Shi et al., Nat. Commun. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12511546)
- [Cooper et al., Optica 2023](https://doi.org/10.1364/OPTICA.495806)
- [Mulvad et al., Nat. Photonics 2022 (not verified in full)](https://www.nature.com/articles/s41566-022-01000-3)
- [YOFC product page](https://en.yofc.com/view/2962.html)
- [Linfiber](https://www.linfiber.com/product/11.html)
- [IPG patent](https://patents.google.com/patent/US10951000B2/en)
- [Tapered solid fibre, HPLSE 2025 (excerpt)](https://www.cambridge.org/core/journals/high-power-laser-science-and-engineering/article/highfidelity-delivery-of-kilowattlevel-singlemode-lasers-through-a-tapered-multimode-fiber-over-one-hundred-meters/D41D9468B46E4DCE1E52D30C6827FE7D)
- [Fujikura 3 kW single-mode paper (excerpt)](https://ebooks.spiedigitallibrary.org/conference-proceedings-of-spie/10083/100830Y/3-kW-single-stage-all-fiber-Yb-doped-single-mode/10.1117/12.2250294.full)
- [Photonic Tools LLK-UKP](https://www.photonic-tools.de/for-ultrafast/llk-ukp/)

Full source list and debate: `findings/hollow-core-kw-delivery/final.md`
