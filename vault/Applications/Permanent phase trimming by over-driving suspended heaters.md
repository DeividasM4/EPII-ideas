---
tags: ["application"]
aliases: ["suspended-heater-thermal-trimming"]
lane: "Integrated photonics"
score: 2.79
verdict: "Withdrawn: advantage did not survive, no 2030 path (hard rule 2)"
verdict_2030s: "Doubtful"
score_2030s: 3.0
market_rule: "Passes"
---
# Permanent phase trimming by over-driving suspended heaters

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout (hard rules 2 and 5). Not a recommended innovation.

> [!summary] In one sentence
> Driving a suspended TiN heater at 30-40 mW permanently lowers the [[Effective index|effective index]] of [[Silicon nitride|silicon-nitride]] waveguides, but no claim stands as a [[Phase trimming|trimming]] process: it saves about a milliwatt per element, retention at operating temperature is unmeasured, and laser trimming for the same job is already sold.

**Replaces / complements:** Proposed as a complement to always-on [[Thermo-optic phase shifter|thermo-optic]] bias in interferometer meshes and switches, and as an alternative to trimming methods needing an [[Ion implantation|implant]], dopant diffusion or an external laser.

**Key number:** 2π of permanent phase in 111 s at 40 mW; bias power reduced from 0.29-2.32 mW to 0.10-0.16 mW per switch on five dies.

**Rank:** first run 4 of 16 failed candidates, weighted score 2.79 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 6 of 16, score 3.00, critic "Doubtful", market rule "Passes" - see [[Evaluation Matrix 2030s]]

## How it works
Fabrication variations give every interferometer on a photonic chip a random phase error. Today it is cancelled by a thermo-optic phase shifter that stays powered for the life of the product; trimming means correcting the error once, permanently. Many foundry processes offer a [[Suspended heater|suspended heater]], in which the substrate under the waveguide is removed so that heater and waveguide sit on a thermally isolated oxide bridge. The observation is that this isolation lets the waveguide reach 300-400 °C at only 30-40 mW, and at those temperatures the waveguide's effective index changes permanently. The authors' hypothesis is that hydrogen leaves the [[PECVD oxide]] cladding ([primary](https://arxiv.org/abs/2506.13578)).

## What it promised and what survived
The promise was trimming with no added mask, implant, material or external tool. What survived:
- The silicon-nitride numbers were confirmed, including one switch set within 0.013 rad of target and no measurable added loss ([visible-light paper](https://arxiv.org/abs/2504.21262)).
- The undercut module is part of the AMF [[Multi-project wafer|multi-project process]].
- No product or service using the method was found; Intel's patent claims require a Ge-implanted section and do not cover heater-only annealing.

## Why it failed
- **Retention.** All retention data are room-temperature storage. The authors' model predicts -0.19 rad over 5 years at 100 °C and -3.27 rad at 150 °C; moisture-related recovery was omitted from the proposal. The heater, driver channel and monitor loop must stay, so only setpoint power is removed.
- **System value.** The saving is 0.2-2.3 mW per element, only where holding power is already small.
- **Silicon waveguides.** Reviewed evidence is two samples; large numbers rest on one unrepeated preprint.
- **Speed.** Minutes per device against milliseconds claimed for laser trimming.
- **Alternative already commercial.** Femtum sells wafer-level laser trimming; the proposal missed it.
- No foundry roadmap, patent filing, industrial follow-up or owner was found.

## What would have to change to reopen it
The findings name the gaps: drift at 85-125 °C and in damp heat is unmeasured; the effect depends on PECVD oxide hydrogen content, which no foundry controls (wafer 2 trimmed 20-30 % less than wafer 1); and the remaining differentiators, zero capital cost and use on diced or packaged chips, have no named use case and are not demonstrated on a packaged part. The scout's more durable message is a reliability design rule: waveguides in PECVD oxide are predicted to drift by more than 1 rad over years at 150 °C or more.

## Under the 2030s horizon
The timing objection is largely answered: no new tool, material, fab or standard is needed, and the missing retention test takes months. The critic adds that retention below about 100 °C is probably not what kills the method. What is left does not depend on the date: 0.2-2.3 mW saved per element with no hardware removed, laser trimming already on sale, and undercut heaters spreading, which shrinks the saving per element. A fabless user could apply it tomorrow, and in 18 months the folder records nobody doing so: technically possible, commercially unowned. **Critic: doubtful.** Market rule: passes.

From `findings/suspended-heater-thermal-trimming/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, Opt. Express 33, 43542](https://doi.org/10.1364/OE.570940)
- [Primary, preprint](https://arxiv.org/abs/2506.13578)
- [Visible-light SiN paper with AMF co-authors](https://arxiv.org/abs/2504.21262)
- [Zhejiang preprint](https://arxiv.org/abs/2506.18633)
- [Intel Ge-implant trimming patent](https://patents.google.com/patent/US11175451)
- [Femtum laser trimming](https://femtum.com/high-precision-laser-trimming-solutions-photonics-wafers/)
- [Femtum Series A](https://www.optica.org/about/newsroom/corporate_member_news/2026/femtum_closes_usd16m_oversubscribed_series_a_to_scale_laser_solutions_for_advanced_semiconductor_ma/)

Full source list and debate: `findings/suspended-heater-thermal-trimming/final.md`
