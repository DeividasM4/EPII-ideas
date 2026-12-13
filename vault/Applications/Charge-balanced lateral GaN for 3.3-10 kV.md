---
tags: ["application"]
aliases: ["multi-kv-resurf-gan"]
lane: "Power electronics"
score: 2.13
verdict: "Withdrawn: too early, no 2030 path (hard rule 2)"
verdict_2030s: "Doubtful"
score_2030s: 2.24
market_rule: "Passes"
---
# Charge-balanced lateral GaN for 3.3-10 kV

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout on hard rule 2. Not a recommended innovation.

> [!summary] In one sentence
> A [[Normally-off|normally-off]] lateral [[GaN]] [[HEMT]] on standard [[p-GaN gate|p-GaN-gate]] [[Epitaxy|epitaxy]], with the p-GaN thinned to about 17 nm in the drift region, blocks more than 10 kV, but this is a research result on seven small devices from one 2-inch wafer with no believable path to industry by 2030.

**Replaces / complements:** Was aimed at 3.3 kV and 10 kV [[SiC]] MOSFETs and silicon [[IGBT|IGBTs]] up to 6.5 kV in rail, medium-voltage drives, grid converters and [[Solid-state transformer|solid-state transformers]], and at extending GaN beyond the 1700 V parts sold today.

**Key number:** More than 10 kV (instrument limit) at 69 [[On-resistance|mΩ·cm²]], counted on cell-pitch area, in devices carrying up to 200 mA.

**Rank:** first run 15 of 16 failed candidates, weighted score 2.13 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 12 of 16, score 2.24, critic "Doubtful", market rule "Passes" - see [[Evaluation Matrix 2030s]]

## How it works
A GaN HEMT is a lateral device: source, gate and drain sit on the top surface and the blocked voltage drops along the surface between gate and drain. In a conventional HEMT the field piles up at the gate edge, which caps the [[Breakdown voltage|breakdown voltage]]. [[Charge balance|RESURF]] and its relatives place a sheet of fixed negative charge above the electron sheet over the whole gate-drain region; when the device blocks, the two sheets deplete each other, the field becomes nearly flat, and breakdown scales with gate-drain length. The paper does this with the standard commercial stack: the p-GaN is kept at full thickness under the gate and etched back in the drift region, where it becomes the charge-balancing layer ([write-up](https://semiconductor-today.com/news_items/2025/aug/uhk-280825.shtml)).

## What it promised and what survived
The promise was GaN beyond 3.3 kV from standard epitaxy. What survived:
- The static figures: breakdown 810 V / 5086 V / >10 kV at gate-drain lengths of 10 / 35 / 100 µm; leakage below 1 µA/mm at 10 kV.
- The critic agreed the physics is real and found no GaN device for sale at 3.3 kV or above.

## Why it failed
- **Die-level advantage over SiC.** Figures count cell pitch only; the one large-area charge-balanced data point (POWDEC, rated 1200 V) is unfavourable.
- **Advantage over simpler GaN at 3.3 kV.** No like-for-like comparison; field-plate HEMTs on sapphire already reach 3-5.5 kV.
- **Manufacturability.** The residual thickness is set by a timed etch with no etch stop (works at 21 nm or less, fails at 26 nm); the devices were passivated with photoresist.
- **Dynamic behaviour and reliability.** No switching data on the primary device; [[HTRB]] conditions are unknown.
- **Timeline.** [[TRL]] revised to 3. No company or funded programme naming a 3.3 kV lateral GaN target was found; 3.3 kV SiC is multi-vendor and a 10 kV SiC die is sampling.
- Scoped more broadly, the principle is heading to market at 1200-1700 V (Sanken), which runs against hard rule 1.

## What would have to change to reopen it
The findings rank what is missing: an ampere-class, multi-finger, dielectric-passivated device above 3.3 kV; switching, surge and short-circuit data; and an explanation of why POWDEC's same principle stayed in contracted development for a decade. The debate noted that the case for charge balance strengthens at 6.5-10 kV, outside the 2030 horizon, and that the EPFL structure, which sets charge balance by epitaxy instead of an etch, is the more manufacturable route but a different device.

## Under the 2030s horizon
Withdrawn on time, and time is no longer the obstacle; the reassessment narrows the claim to the 6.5-10 kV class and multi-kilovolt bidirectional switches, with products by the late 2030s. The critic notes that the claim moves to where the evidence is thinnest (devices of at most 200 mA) and that the bidirectional switch belongs with the conceded 3.3 kV claim. Not answered: no die-level advantage over a 10 kV SiC MOSFET, no avalanche capability, and nobody is building it; the three cheapest milestones have not been done since January 2025. **Critic: doubtful.** Market rule: passes at 3.3 kV and above.

From `findings/multi-kv-resurf-gan/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, Guo et al., APL 2025 (full text not opened)](https://doi.org/10.1063/5.0279059)
- [Trade write-up](https://semiconductor-today.com/news_items/2025/aug/uhk-280825.shtml)
- [Thesis](https://vtechworks.lib.vt.edu/items/bd04a1fa-b2c9-4205-b522-42abca929c29)
- [ORNL bidirectional switch](https://www.ornl.gov/publication/enhancement-mode-gan-monolithic-bidirectional-switch-breakdown-voltage-over-33-kv)
- [EPFL release](https://www.eurekalert.org/news-releases/1140970)
- [POWDEC paper](https://www.mdpi.com/2079-9292/14/3/624)
- [Sanken roadmap (EE Times Japan)](https://eetimes.itmedia.co.jp/ee/spv/2607/01/news059.html)
- [Power Integrations 2200 V](https://www.eeworldonline.com/a-cascode-architecture-gets-gan-switching-to-2200-v/)
- [Wolfspeed 10 kV SiC MOSFET](https://www.wolfspeed.com/company/news-events/news/wolfspeed-introduces-industrys-first-commercially-available-10000v-silicon-carbide-power-mosfet/)

Full source list and debate: `findings/multi-kv-resurf-gan/final.md`
