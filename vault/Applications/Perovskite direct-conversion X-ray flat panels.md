---
tags: ["application"]
aliases: ["perovskite-direct-xray-fpd"]
lane: "Sensing, imaging and displays"
score: 2.97
verdict: "Rejected: already offered for evaluation (hard rule 1)"
verdict_2030s: "Plausible on merit (static, non-medical, small panels)"
score_2030s: 3.08
market_rule: "Fails"
---
# Perovskite direct-conversion X-ray flat panels

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Rejected by the critic on hard rule 1. Not a recommended innovation.

> [!summary] In one sentence
> A thick [[Perovskite|lead-halide perovskite]] layer coated directly on an ordinary [[TFT backplane]] gives a [[Direct conversion|direct-conversion]] X-ray panel about 1000 times more sensitive than [[Amorphous selenium|amorphous selenium]] and at parity with [[CsI scintillator|caesium-iodide]] panels on [[DQE]]; the numbers were confirmed, but a company already offers such panels for evaluation.

**Replaces / complements:** Would replace amorphous-selenium direct panels and compete with CsI indirect panels in dynamic, dental and industrial imaging; complements [[CdTe and CZT|CdTe/CZT]] detectors. Backplane and readout are unchanged.

**Key number:** [[X-ray sensitivity|Charge sensitivity]] 2.24 x 10^4 µC Gy⁻¹ cm⁻² against about 20 for amorphous selenium; DQE(0) 75.3 % against 78-80 % for commercial CsI panels.

**Rank:** first run 2 of 16 failed candidates, weighted score 2.97 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 3 of 16, score 3.08, critic "Plausible on merit (static, non-medical, small panels)", market rule "Fails" - see [[Evaluation Matrix 2030s]]

## How it works
A [[Flat-panel detector|flat-panel detector]] is a glass plate carrying a matrix of thin-film transistors, covered by a layer that turns X-rays into charge. Today's mainstream is indirect conversion: a scintillator turns X-rays into light, which spreads sideways and blurs the image. In direct conversion a thick semiconductor absorbs the X-ray and a field drives the charge straight to the pixel electrode.

Lead-halide perovskites contain heavy atoms, so they stop X-rays well, and they transport charge well even as polycrystalline films made from solution. The idea is the manufacturing route: a layer a few hundred micrometres thick made by blade coating, spraying or soft sintering directly on an unmodified amorphous-silicon or IGZO TFT array.

## What it promised and what survived
What survived the critic's check:
- Sensitivity about 1000 times amorphous selenium at radiography tube voltages ([Song 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10611698/)).
- Resolution near the pixel limit: 0.51 [[Line pairs per millimetre|line pairs]] per pixel at 150 [[Pixel pitch|µm pitch]]; 4.3 lp/mm at 100 µm pitch (BOE); 6 lp/mm at 508 ppi (Siemens/TNO).
- Panels made by a display maker (BOE, 1024 x 1024) and on a detector maker's backplane (iRay).

## Why it failed
- **Already offered.** CapeSym Imaging's Products page says it "currently offers perovskite-based panel X-ray imagers in limited quantities for evaluation", with a sales contact; its own paper reports more than 100 detectors made. Price and whether evaluation units are paid were not established.
- **DQE against CsI is parity, not a gain;** the 87.6 % figure is calculated for a single device.
- **21.8 lp/mm** is an object-plane figure at 5x magnification; the detector's sampling limit is about 4 lp/mm.
- **Dynamic imaging:** no panel-level [[Lag and ghosting|lag]], ghosting or [[Dark current|dark-current]] data.
- **[[RoHS]]:** consultants declined to recommend renewing the exemption for lead in perovskite detectors, and a revocation request was in consultation in 2026.
- The largest panel found is about 10 x 10 cm against 35 x 43 cm needed.

The debate stopped at the REJECT, so these points were not answered. The critic's fallback view, had the market rule not applied, was UNSATISFIED.

## What would have to change to reopen it
The deciding point is the market rule, and the matrix says the candidate would still fall short without it. The findings list what is missing: a ruling on whether evaluation units count as on the market, the legal status of lead in perovskite detectors in the EU for 2028-2030, lag, ghosting and stress data at panel level, and area scaling without cracking and film defects.

## Under the 2030s horizon
On merit, time was a main obstacle and the credit is deserved: area scaling, stress qualification and medical clearance are what years address, with movement shown (fracture rate 83 % to 9 %). The claim is narrowed to static, high-resolution, non-medical and small-area panels; dynamic uses are removed. Not answered: against CsI the only measured gain is resolution, lag is unmeasured (the critic reads it as unknown), and no file shows that industrial inspection equipment escapes the lead restriction. **Critic: plausible on merit, for that narrowed use only.** Market rule: fails (CapeSym offers panels for evaluation).

From `findings/perovskite-direct-xray-fpd/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, Han et al., Nature Communications 2026](https://doi.org/10.1038/s41467-026-79831-9)
- [Song et al., Nature Communications 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10611698/)
- [BOE, SID 2025 Digest](https://sid.org/Portals/sid/Files/SID-Digest/docs/99-3.pdf)
- [Holst Centre (Siemens Healthineers / TNO)](https://holstcentre.com/insights/news/next-generation-x-ray-technology/)
- [CapeSym Imaging products page](https://www.capesymimaging.com/products)
- [CapeSym paper, Dec 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC13290278/)
- [RoHS consultant report (Pack 21)](https://www.scycle.info/wp-content/uploads/2023/05/RoHS-26_Pack-21_Final-Report_amended-low.pdf)
- [Öko-Institut 2026 consultation](https://rohs.exemptions.oeko.info/exemption-consultations/2026-consultation-1)
- [PEROXIS project](https://cordis.europa.eu/project/id/871336/reporting)

Full source list and debate: `findings/perovskite-direct-xray-fpd/final.md`
