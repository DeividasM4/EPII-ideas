---
tags: ["application"]
aliases: ["ge-on-si-spad-arrays"]
lane: "Sensing, imaging and displays"
score: 2.71
verdict: "Withdrawn: no usable uncooled application by 2030 (hard rule 2)"
verdict_2030s: "Doubtful"
score_2030s: 2.82
market_rule: "Passes"
---
# Ge-on-Si single-photon arrays on a 300 mm image-sensor line

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout (hard rule 2 in substance). Not a recommended innovation.

> [!summary] In one sentence
> Three sensor manufacturers have built [[Ge-on-Si]] [[SPAD]] arrays on production CMOS image-sensor lines, but no pixel combines a [[DCR|dark count rate]] below 1 Mcps with [[PDE|detection efficiency]] above 20 %, there are no data above 40 °C, and no application was found in which the array is usable and better than existing sensors by 2030.

**Replaces / complements:** Intended to replace [[InGaAs]]/[[InP]] SPAD arrays and to complement silicon SPAD depth sensors at 905/940 nm.

**Key number:** Sony: PDE 33.8 % at 1300 nm and 23.3 % at 1550 nm in 10 µm pixels at about 25 °C, at a DCR of 22.7 Mcps per pixel; DCR rises about 2.5 times per 10 °C.

**Rank:** first run 8 of 16 failed candidates, weighted score 2.71 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 9 of 16, score 2.82, critic "Doubtful", market rule "Passes" - see [[Evaluation Matrix 2030s]]

## How it works
A SPAD is a photodiode biased above [[Breakdown voltage|breakdown]] so that one absorbed photon triggers a detectable pulse; arrays of them are the receivers in [[LiDAR|time-of-flight]] depth sensors and LiDAR. Silicon stops absorbing beyond about 1000 nm, and the only purchasable single-photon arrays in the [[SWIR]] use InGaAs on InP wafers, bump-bonded to a silicon [[ROIC|read-out chip]]. In a Ge-on-Si SPAD a thin germanium layer grown on silicon absorbs the photon and the avalanche happens in silicon. Sony's array is made on 300 mm silicon and joined to the read-out wafer by [[Hybrid bonding|copper-copper]] hybrid bonding.

## What it promised and what survived
The promise was a room-temperature SWIR single-photon array from a mainstream fab. What survived:
- PDE at 1550 nm of 23.3 % against 15 % for a room-temperature InGaAs array (Fraunhofer HHI), at 10 µm against 25 [[Pixel pitch|µm pitch]].
- Fabrication on 300 mm silicon with wafer-level hybrid bonding at two independent industrial fabs.
- A TSMC IEDM 2026 abstract reporting 0.60 Mcps at 300 K with 7.8 % wafer-scale DCR uniformity, with no PDE stated ([programme](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf)).

## Why it failed
- **"Room temperature" means about 25 °C.** The DCR extrapolates to 65-240 times higher by 85 °C. The nearest company programme (Artilux, 2027-2029) plans cooling to -40 °C.
- **Low noise and high efficiency are not shown together:** 12 % at about 3.4 Mcps (Artilux), 33.8 % at 22.7 Mcps (Sony), about 10 % at 0.60 Mcps (TSMC, PDE inferred).
- **Cost advantage** was never measured and, per the scout, does not survive the need for a cooler.
- **Application.** No link-budget comparison against a 940 nm silicon SPAD sensor, no named application, no low-cost emitter at 1300-1550 nm and no demand statement.
- The primary paper (Sony, IEDM 2025) was never opened by scout or critic.
- No product programme, roadmap or reliability data from Sony, TSMC or ST.

## What would have to change to reopen it
The scout suggests a re-check if the TSMC IEDM 2026 paper (presented 14 December 2026, unread) reports PDE above 20 % at 0.60 Mcps or any data at 60 °C or above. The findings also list as missing a named application where the array beats 940 nm silicon SPADs or cooled InGaAs, and a resolution of the market-rule question at Artilux, which lists "GeSi PD/APD/SPAD" with specifications by request only.

## Under the 2030s horizon
On the trend shown (about a factor of 3 in dark counts per 2.5 years, from three points), operation at 60 °C lands about 2033-2034 but 85 °C about 2038-2039, so the automotive temperature range falls outside the horizon and only a consumer-temperature part fits. Manufacturability was never the obstacle. Not answered: no one has named a task that needs single-photon detection at 1300-1550 nm in volume and that silicon at 940 nm or InGaAs cannot serve, and both rivals gain the same years. **Critic: doubtful.** Market rule: passes on the public record, with the Artilux listing unresolved.

From `findings/ge-on-si-spad-arrays/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary (not opened), Sony, IEDM 2025](https://ieeexplore.ieee.org/abstract/document/11353519/)
- [Gu et al., SWIR SPADs on Silicon Platforms, Chips 2026](https://doi.org/10.3390/chips5040042)
- [Artilux, Nature 2024](https://arxiv.org/abs/2407.10379)
- [STMicroelectronics / CEA-Leti, IISW 2023](https://imagesensors.org/Past%20Workshops/2023%20Workshop/2023%20Papers/R85.pdf)
- [IEDM 2026 programme (TSMC abstract)](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf)
- [Fraunhofer HHI InGaAs array](https://imagesensors.org/Past%20Workshops/2024%20ISSW/Posters/P1-03.pdf)
- [EPFL/HHI InGaAs 96 x 96 array](https://infoscience.epfl.ch/entities/publication/6ff8cb91-ab54-41a5-b06e-7800390f2697)
- [Artilux products](https://www.artilux.ai/products/explore)
- [Luminar Chapter 11](https://techcrunch.com/2025/12/15/lidar-maker-luminar-files-for-bankruptcy)

Full source list and debate: `findings/ge-on-si-spad-arrays/final.md`
