---
tags: ["application"]
aliases: ["laser-structured-battery-electrodes"]
lane: "Lasers and laser processing"
score: 2.89
verdict: "Withdrawn: already on the market (hard rule 1)"
verdict_2030s: "Doubtful (unsold deep-channel variant)"
score_2030s: 3.0
market_rule: "Fails"
---
# Roll-to-roll laser structuring of battery electrodes

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout on hard rule 1. Not a recommended innovation.

> [!summary] In one sentence
> Laser-cut channels in the coating of finished lithium-ion electrodes, to speed [[Electrolyte wetting|electrolyte wetting]] and improve rate performance, are already sold as [[Roll-to-roll|roll-fed]] production equipment; the research describes only a deeper-channel, [[Ultrashort-pulse laser|ultrashort-pulse]] variant of that marketed process.

**Replaces / complements:** Would have complemented the standard electrode line (a station between [[Calendering|calendering]] and slitting) and replaced thinner, lower-loading electrodes as the way to buy fast charging.

**Key number:** In 27 Ah [[Coin cell and prismatic cell|prismatic cells]]: more than 30 % more capacity at [[C-rate|6C]] charge and more than 40 % longer cycle life at 0.5C; demonstrated at 0.061-0.091 m/min against a 50 m/min target.

**Rank:** first run 3 of 16 failed candidates, weighted score 2.89 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 5 of 16, score 3.00, critic "Doubtful (unsold deep-channel variant)", market rule "Fails" - see [[Evaluation Matrix 2030s]]

## How it works
A lithium-ion electrode is a porous coating soaked with liquid electrolyte. The thicker and denser the coating, the more energy the cell stores, but the longer the ion path; if ions cannot get in fast enough, [[Lithium plating|lithium plating]] occurs on the anode. Laser structuring removes a small fraction of the coating in a pattern of lines or holes that reach down toward the foil, giving ions straight electrolyte-filled channels. An ultrashort-pulse laser is used because it evaporates material with almost no heat damage. The step sits after calendering and before slitting. What was new in 2023-2026 was scale: roll-to-roll processing of hundreds of metres of electrode and assembly into vehicle-size cells.

## What it promised and what survived
The original headline (3.6 times faster charging, three-fold cycle life, about $1.3/kWh) was not upheld. What survived:
- In 27 Ah prismatic cells from 700 m of structured anode: more than 30 % more capacity at 6C, more than 40 % longer cycle life at 0.5C, soaking time at least 60 % shorter, with an ordinary 3.15 [[Areal capacity|mAh/cm²]] anode and [[NMC111]] cathode ([NREL paper](https://www.osti.gov/pages/servlets/purl/3019342)).
- Coin-cell results, as coin-cell results only: 80 % charge in 24.07 min against 85.57 min ([KIT](https://doi.org/10.3390/batteries10050160)).

## Why it failed
- **Market status (decisive).** Tianhong Laser states it has produced an electrode laser grooving machine since 2021, for electrolyte channels and rate performance, with sample processing and a quotation form ([Tianhong](https://www.tianhonglaser.com/news/206.html)). Yinghe lists a scribing/perforating machine at 15-25 m/min; its purpose is not stated.
- **Throughput.** The gap to 50 m/min is about 550-820 times, not the 150 times first stated.
- **Cost.** The $1.3/kWh model is not shown to pay for the twelve 1 kW femtosecond lasers the same paper derives for one side of a 120 mm web.
- **Headline numbers.** 3.6 times came from coin cells; three-fold life from 2 cells against 3 abnormally fast-fading references.
- Optics fouled after 80 m; no evidence on debris extraction or uptime.

## What would have to change to reopen it
A deeper-channel, ultrashort-pulse variant remains unsold, but the scout judged it an optimisation of a marketed process and did not put it forward. The findings show what it lacks: any published result at 5 m/min or more, an industrial commitment, a comparison with current fast-charge cells, a cost model that covers the derived laser count, and the groove depth and laser type of the Chinese machines, which the debate did not establish.

## Under the 2030s horizon
Grooving in general is already industrial and needs no horizon. For the unsold deep-channel ultrashort-pulse variant, the longer horizon gives full credit for the thin cell-scale evidence, a pure maturity gap. It does not answer cost: the throughput gap is mostly laser power, and time can make such lasers purchasable but does not make them pay. The variant has no measured advantage over shallow grooving already sold or over fast-charge chemistry, which get the same years; if deeper channels prove worthwhile, the existing machine vendors are the likeliest to go deeper. **Critic: doubtful (deep-channel variant).** Market rule: fails.

From `findings/laser-structured-battery-electrodes/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, Tancin et al., EES Batteries 2025](https://pubs.rsc.org/en/content/articlelanding/2025/eb/d5eb00149h)
- [Open copy read by the critic](https://www.osti.gov/pages/servlets/purl/3019342)
- [Sterzl and Pfleging, Batteries 2024](https://doi.org/10.3390/batteries10050160)
- [Meyer et al., Batteries 2023](https://doi.org/10.3390/batteries9110548)
- [Tianhong Laser grooving machine](https://www.tianhonglaser.com/news/206.html)
- [Yinghe YHCC200A](https://www.yhwins.com/EN/productinfo22.html)
- [Fraunhofer ILT NextGenBat](https://ilt.fraunhofer.de/en/press/press-releases/2023/2-3-nextgenbat-mobile-energystoragesystems.html)
- [CATL Shenxing](https://www.electrive.com/2025/04/22/catl-presents-three-new-battery-breakthroughs-at-super-tech-day/)
- [BYD Blade 2](https://techcrunch.com/2026/03/05/byd-rolls-out-ev-batteries-with-5-minute-flash-charging-but-theres-a-catch/)

Full source list and debate: `findings/laser-structured-battery-electrodes/final.md`
