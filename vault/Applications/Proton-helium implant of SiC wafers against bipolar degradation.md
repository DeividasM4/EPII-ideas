---
tags: ["application"]
aliases: ["sic-defect-pinning-implant"]
lane: "Power electronics"
score: 3.71
verdict: "Rejected: already on the market (hard rule 1)"
verdict_2030s: "Plausible on merit"
score_2030s: 3.71
market_rule: "Fails"
---
# Proton-helium implant of SiC wafers against bipolar degradation

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Rejected by the critic on hard rule 1. Not a recommended innovation.

> [!summary] In one sentence
> One MeV-class proton or helium [[Ion implantation|implant]] into a standard [[SiC]] [[Epitaxy|epitaxial]] wafer, before device processing, suppresses the [[Stacking fault|stacking-fault]] growth behind [[Bipolar degradation|bipolar degradation]]; the claim was not faulted technically, but the implant is already sold as a paid contract service, so it was rejected.

**Replaces / complements:** Would complement [[Recombination-enhancing buffer layer|recombination-enhancing buffer layers]] and low-defect substrates plus [[Body diode|body-diode]] screening, and could remove the need for [[SBD-embedded MOSFET]] cells in new designs.

**Key number:** Expanded stacking-fault density reaching zero under some conditions after 425 A/cm² pulsed stress for 2 h; up to -85% forward-voltage drift at 800 A/cm².

**Rank:** first run 1 of 16 failed candidates, weighted score 3.71 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 2 of 16, score 3.71, critic "Plausible on merit", market rule "Fails" - see [[Evaluation Matrix 2030s]]

## How it works
Every SiC MOSFET contains a body diode that conducts when current flows in reverse. Electron-hole recombination at a basal plane dislocation inherited from the substrate lets that defect spread into a stacking fault, which raises [[On-resistance|on-resistance]] and forward voltage. This slow drift is bipolar degradation.

Before any device processing, the finished epi wafer is implanted with light ions at high energy so that they stop near the interface between epitaxial layer and substrate: about 0.96 MeV for protons or 3.6 MeV for helium for a 10 µm layer. The 1600 °C anneal that every SiC process already uses repairs most of the implant damage, but the suppression of stacking-fault growth survives ([JSAP Rev. 2025](https://doi.org/10.11470/jsaprev.250424)). The originators call it SF-KHII.

## What it promised and what survived
The promise was a blanket, maskless step on the incoming wafer with no device redesign.

What survived:
- The critic confirmed the 2022 diode result against the full text: 4-inch wafer, doses 10^12 to 10^16 cm-2, 212.5 A/cm² for 2 h, current-voltage curve almost unchanged at 10^12 cm-2, cost expected "similar to" aluminium implantation ([Sci. Rep. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9637098/)).
- An existing SHI-ATEX implant line handles 6 / 8 / 12-inch wafers.
- The critic stated the candidate "does not fail on technical grounds". It is the only candidate above the 3.5 threshold, with no gating score below 4.

## Why it failed
- **On the market.** On 30 November 2026 Tokyo Electron Device, SHI-ATEX and ITES began providing the "Zero SSF contract platform service", built on SHI-ATEX's proton implantation, with paid sample evaluation and a quotation form ([TED release](https://www.teldevice.co.jp/pro_info/2026/press_261130.php)). SHI had advertised SF-KHII irradiation services since February 2026.
- **"Any SiC fab could adopt it"** did not hold: SHI-ATEX lists patent JP 2024-018648 A under SF-KHII; claim scope was not checked.
- **Depth of evidence.** The 2022 result rests on three stressed diodes per condition; the Mitsubishi study of about 4,000 MOSFET chips was not opened by scout or critic.

## What would have to change to reopen it
The matrix notes that if recent pilot services did not count as "on the market", this would be the one satisfactory finding; that is a ruling on hard rule 1, which the user fixed as strict. Beyond that, the critic recorded open questions: the mechanism is unresolved (dislocation pinning, carrier-lifetime reduction or carbon vacancies), there are no qualification-style reliability data on implanted product-grade die, Soitec SmartSiC is a rival route, and the [[Freedom to operate|licence position]] is unknown.

## Under the 2030s horizon
Timing was never this candidate's problem: the scout's own date was 2029-2030, so the wider horizon only adds margin. Not answered: the margin over a modern buffer layer (if the mechanism is lifetime reduction, the step may add little over what is in production), no customer is named, and adoption depends on a single supplier's patent. The critic notes that a supplier offering a service is evidence of supply, not of demand, but judges adoption by one device maker during the 2030s believable. **Critic: plausible on merit only.** Market rule: fails, so the candidate remains excluded.

From `findings/sic-defect-pinning-implant/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, JSAP Rev. 2025](https://doi.org/10.11470/jsaprev.250424)
- [Sci. Rep. 2022 diode study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9637098/)
- [Tokyo Electron Device release, 30 Nov 2026](https://www.teldevice.co.jp/pro_info/2026/press_261130.php)
- [Service page](https://www.inrevium.com/general/sic-latent-defect-visualization)
- [SHI notice on SF-KHII services](https://www.shi.co.jp/english/info/2026/6kgpsq0000003yy1.html)
- [SHI-ATEX business introduction](https://www.shi-atex.com/wp/wp-content/uploads/2025/08/SHI-ATEX_Business_introduction.pdf)
- [SHI-ATEX patent list](https://www.shi-atex.com/research/)
- [Mitsubishi Electric study (not opened)](https://www.scientific.net/KEM.1021.7)
- [SmartSiC](https://eepower.com/technical-articles/fighting-bipolar-degradation-with-high-performance-sic-substrates/)

Full source list and debate: `findings/sic-defect-pinning-implant/final.md`
