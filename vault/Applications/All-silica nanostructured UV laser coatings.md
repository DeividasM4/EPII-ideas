---
tags: ["application"]
aliases: ["all-silica-glad-coatings"]
lane: "Optics and beam shaping for laser systems"
score: 2.39
verdict: "Withdrawn: no multi-shot or lifetime advantage"
---
# All-silica nanostructured UV laser coatings

> [!failure] Did not pass the debate
> Withdrawn by the scout (hard rule 5; hard rule 1 was not triggered). Not a recommended innovation.

> [!summary] In one sentence
> An all-[[Fused silica|silica]] [[GLAD]] mirror showed no damage up to 65 J/cm² against 16.7 J/cm² for an [[IBS]] [[Hafnia|hafnia/silica]] mirror in [[LIDT|1-on-1]] tests at 355 nm, but no claim survives: the multi-shot comparison favours the incumbent and humidity drift is unsolved.

**Replaces / complements:** Proposed to replace hafnia/silica UV mirror and polariser coatings and to complement or replace crystalline-quartz [[Waveplate|waveplates]]. After debate the scout could name no industrial optic that the mirror would beneficially replace.

**Key number:** Roughly 4x single-shot LIDT (>65 vs 16.7 J/cm²), but 1000-on-1 is worse (4.6 vs 6.0 J/cm²).

**Rank:** 13 of 16 failed candidates, weighted score 2.39 - see [[Evaluation Matrix]] and [[Lessons]]

## How it works
A laser mirror coating is a stack of thin layers with alternating high and low refractive index. For the ultraviolet the high-index layer is usually hafnia, which is where laser damage starts. In glancing-angle deposition the substrate is tilted so steeply that the arriving vapour shadows itself and grows as separated nano-columns, giving porous silica with a lower index than dense silica. Alternating dense and porous silica layers gives an interference stack made only of silica. If the substrate is not rotated, the tilted columns make the layer birefringent, so a few layers act as a waveplate that is simply a coating ([Tolenis 2017](https://doi.org/10.1038/s41598-017-11275-0)).

## What it promised and what survived
The promise was UV optics with several times the damage threshold. What survived:
- Roughly 4x single-shot nanosecond LIDT over IBS hafnia/silica at 355 nm, confirmed by the critic from the full text on one laboratory sample (2017). The critic judged the IBS benchmark fair.
- The process uses an ordinary [[Electron-beam evaporation|e-beam evaporator]] with a tilting holder and no new material.
- No all-silica GLAD mirror or UV waveplate coating was found on sale.

## Why it failed
- **Multi-shot.** The only verified same-bench comparison favours the incumbent, with 55 against 15 nodules per mm².
- **200 J/cm² after laser conditioning** is known from the abstract only; neither scout nor critic could read the full text.
- **Stability.** LLE measured retardance +17% at one month and +24% at five months, not stabilised ([MacNally 2020](https://doi.org/10.1364/AO.59.00A155)). The originating groups have moved to other materials.
- **Optical quality.** Reflectivity 98.6% (catalogue IBS >99.8%), 28 nm bandwidth, 10x scatter.
- **System value.** Sources name the harmonic crystal, its coating and contamination as lifetime limiters in 355 nm lasers, not the high reflector.
- No industrial co-author, licence or named coating house; the realistic users are fusion-class facility lasers, outside the project goal.

## What would have to change to reopen it
The findings rank what is missing: a multi-shot or lifetime advantage, a solution to humidity drift of tens of percent in silica, evidence that the mirror is the limiting optic, and more than a single hero sample (the largest GLAD optic in any source is 100 mm). For a replacement scout only, the scout suggested the FTMC LaF3 thin-film waveplate for 266 nm, which was not verified and needs its own market check.

## Sources
- [Ramalis et al., Results in Optics 2024 (abstract only)](https://doi.org/10.1016/j.rio.2024.100616)
- [Tolenis et al., Sci. Rep. 2017](https://doi.org/10.1038/s41598-017-11275-0)
- [MacNally et al. (LLE), Appl. Opt. 2020](https://doi.org/10.1364/AO.59.00A155)
- [FTMC technology offer](https://ftmc.lt/true-zero-order-waveplates-based-on-all-silica-thin-films/)
- [Bertet et al., all-alumina GLAD waveplate](https://doi.org/10.1016/j.apsusc.2025.163957)
- [Dexerials inorganic waveplate](https://www.dexerials.jp/en/products/inorganic-optical-components/wave.html)
- [Catalogue IBS mirror (excerpt)](https://www.eksmaoptics.com/v/042-0350uhhr-i0/1929)
- [Lifetime limiters in 355 nm lasers (excerpt)](https://rp-photonics.com/frequency_tripling.html)

Full source list and debate: `findings/all-silica-glad-coatings/final.md`
