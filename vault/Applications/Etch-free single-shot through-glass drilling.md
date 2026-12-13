---
tags: ["application"]
aliases: ["bessel-tsl-glass-drilling"]
lane: "Lasers and laser processing"
score: 2.03
verdict: "Withdrawn: holes cannot be metal-filled, no 2030 path (hard rule 2)"
verdict_2030s: "Not plausible"
score_2030s: 2.03
market_rule: "Passes"
---
# Etch-free single-shot through-glass drilling

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout (hard rule 1 passed, hard rule 2 not met). Not a recommended innovation.

> [!summary] In one sentence
> One group can open a 3-15 µm hole through 0.5-1 mm of [[Fused silica|fused silica]] in tens of microseconds with no etch, but this is a laboratory result: the holes are beyond any demonstrated [[Via metallisation|copper fill]], and the incumbent etch process already reaches 5 µm vias on full panels.

**Replaces / complements:** Would have replaced laser-modification-plus-wet-etch (LPKF [[LIDE]] and equivalents) for fine, high-[[Aspect ratio|aspect-ratio]] [[TGV|through-glass vias]], and complemented CO2 direct drilling (50-90 µm holes).

**Key number:** 3.1 µm hole through 1 mm silica (aspect ratio about 320) in about 20 µs; demonstrated copper fill stops near 10:1 to 12:1.

**Rank:** first run 16 of 16 failed candidates, weighted score 2.03 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 16 of 16, score 2.03, critic "Not plausible", market rule "Passes" - see [[Evaluation Matrix 2030s]]

## How it works
Glass is transparent to near-infrared laser light. The method uses two pulses within one shot. A 5 ps pulse shaped into a [[Bessel beam]], whose focus is a long thin line through the full glass thickness, frees electrons along that line. A 20 µs pulse from an ordinary fibre laser, also shaped into a line, is absorbed only where the electrons are and heats that thread until it evaporates. The authors call this Bessel TSL (transient and selective laser absorption); nothing is etched afterwards. The intended use is the TGV for [[Glass-core substrate|glass-core substrates]] ([primary](https://pmc.ncbi.nlm.nih.gov/articles/PMC12153975)).

## What it promised and what survived
The promise was to remove the wet-etch step from TGV drilling. What survived:
- The measurements were confirmed against the paper: 3.1 µm through 1 mm, 1.3 µm through 0.5 mm, diameter ceiling 13.5 / 15.5 µm, 1000 holes/s on the fly, no etch step.
- No machine, service or panel using this method was found for sale, including in Korea and China.

## Why it failed
- **Usable geometry.** The best case in 1 mm glass is aspect ratio about 74, far beyond demonstrated copper fill ([Corning patent](https://patents.google.com/patent/US12200875)). There are no data in thin glass where the holes could be filled.
- **Exclusive geometry.** LPKF now offers 5 µm vias at up to 1:50 on full panels ([LPKF](https://lide.lpkf.com/en/systems/system-overview)); the proposal used an out-of-date page.
- **Value of removing the etch.** No cost or yield figure was found.
- **Panel glass.** Headline results are in fused silica only; alkali-free glass only at 0.5 mm without hole metrics.
- **Throughput.** The stage moves about 2 µm during a 20 µs shot at 100 mm/s; no mitigation published.
- **Statistics.** Three holes per condition, from one group and one paper.
- **Continuity.** No development found since June 2025; AGC says only "in the future".

## What would have to change to reopen it
The findings rank what is missing: a demonstrated process to metallise the holes, quantitative results on alkali-free panel glass, and a machine prototype. Other etch-free routes are nearer to hardware, and a CNRS patent (estimated expiry 2035) reads on the apparatus. The scout found one geometry match without metal fill, microchannel plates, but called it "a possible niche, not a supported claim".

## Under the 2030s horizon
Time is credited for the timeline, the panel-glass data gap, the missing statistics and the CNRS patent (expiry about 2035). It does not help elsewhere: a better copper-fill tool helps the incumbent's 5 µm vias just as much, the throughput gap to LIDE is structural because the long heater pulse is the method itself, and etch lines will be installed and qualified by the early 2030s, a case of the longer horizon making things worse. The single remaining benefit, no etch bath, has no cost figure and no buyer, and no one has worked on the method since June 2025. **Critic: not plausible.** Market rule: passes.

From `findings/bessel-tsl-glass-drilling/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, Zhang et al., Science Advances 2025](https://doi.org/10.1126/sciadv.adv4436)
- [Copy read](https://pmc.ncbi.nlm.nih.gov/articles/PMC12153975)
- [University of Tokyo release](https://www.t.u-tokyo.ac.jp/en/press/pr2025-06-12-001)
- [AGC release](https://www.agc.com/en/news/detail/1209204_2814.html)
- [LPKF LIDE system overview](https://lide.lpkf.com/en/systems/system-overview)
- [Corning fill patent](https://patents.google.com/patent/US12200875)
- [CNRS patent US 10,131,017 B2](https://patents.google.com/patent/US10131017B2/en)
- [Koukyo](https://prtimes.jp/main/html/rd/p/000000278.000049537.html)
- [Glass-substrate roadmap](https://www.tomshardware.com/tech-industry/manufacturing/glass-substrate-roadmap-examined)

Full source list and debate: `findings/bessel-tsl-glass-drilling/final.md`
