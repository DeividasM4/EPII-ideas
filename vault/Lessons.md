---
tags: ["lessons"]
aliases: ["Why candidates failed"]
---
# Lessons

Why the 16 candidates failed, grouped by cause. Sections 1 to 6 describe the first run (horizon about 2030) and are taken from the "What the matrix says" section of the [[Evaluation Matrix]] and from the first-run progress log; section 7 covers the re-evaluation under the 2030s horizon. A candidate can appear under more than one cause. Back to [[Home]].

## 1. Already on the market (hard rule 1)

The rule is applied strictly: a product, a foundry option or a paid pilot service all count.

- [[Proton-helium implant of SiC wafers against bipolar degradation]] - a paid proton-[[Ion implantation|implant]] contract service was launched on 30 November 2026 by Tokyo Electron Device, SHI-ATEX and ITES, two weeks before the debate. This is the only candidate that clears the score threshold (3.71, no gating score below 4); it failed solely on this rule.
- [[Perovskite direct-conversion X-ray flat panels]] - CapeSym Imaging lists [[Perovskite|perovskite]] [[Flat-panel detector|flat-panel]] imagers in limited quantities for evaluation. Second in the ranking (2.97), but it would still fall short: parity with the real incumbent on efficiency, small panels, and lead regulation.
- [[Roll-to-roll laser structuring of battery electrodes]] - Suzhou Tianhong Laser sells electrode grooving machines; the research adds only a deeper-channel variant.
- [[All-fibre hollow-core delivery for single-mode kW lasers]] - the fibre is already a catalogue item.
- [[Individually gated multi-beam matrix for ultrashort-pulse machining]] - Schepers lists 8 individually controlled beams as available.

## 2. The advantage did not hold against what a buyer can already get

Per the matrix, these did not fail on a technicality: the advantage did not hold against the product a buyer can already get.

- [[Membrane InP laser-modulator on silicon at 0.5 V]] - the purchasable OpenLight/Tower modulator already runs at 0.6 V; no measured advantage was left.
- [[Stepped-slab all-silicon modulator]] - patented prior art at Ciena and Marvell, and incumbents already meet the need.
- [[Permanent phase trimming by over-driving suspended heaters]] - about 1 mW saved, and Femtum sells [[Phase trimming|laser trimming]] for the same job.
- [[Multipass parametric amplifier with idler rejection]] - a power ceiling of about 5 W of [[Pump laser|pump]], no measured advantage over the existing post-amplifier module, and the [[Signal and idler|idler]] is lost.
- [[Edge splitting against motor-cable overvoltage]] - worst-case peak 1.37 [[Per unit|pu]] against 1.5 pu for a [[T-type inverter|three-level]] drive on sale; the filter is still needed.
- [[Individually gated multi-beam matrix for ultrashort-pulse machining]] - slower than one fast beam at equal power.
- [[All-silica nanostructured UV laser coatings]] - no [[LIDT|multi-shot]] or lifetime advantage; humidity drift unsolved.
- [[Etch-free single-shot through-glass drilling]] - the holes cannot be [[Via metallisation|metal-filled]], and the LPKF etch process already reaches 5 µm vias.
- [[Lead-free InAs quantum-dot SWIR image sensor]] - worse than the incumbents.
- [[All-fibre hollow-core delivery for single-mode kW lasers]] - no measured advantage for the [[Fibre termination|termination]], the only unsold part.

## 3. No believable path to 2030 (hard rule 2)

- [[Double-gate silicon IGBT]] - not on the market, but research-only activity and a gain unproven at equal [[Voltage slew rate|dV/dt]].
- [[Charge-balanced lateral GaN for 3.3-10 kV]] - seven small devices and no industrial programme.
- [[Ge-on-Si single-photon arrays on a 300 mm image-sensor line]] - [[DCR|dark counts]] rise about 2.5x per 10 °C; no usable uncooled application by 2030.
- [[Permanent phase trimming by over-driving suspended heaters]] - no retention data at operating temperature.
- [[Lead-free InAs quantum-dot SWIR image sensor]] and [[Etch-free single-shot through-glass drilling]] also fell on this rule.

## 4. No buyer

- [[All-fibre hollow-core delivery for single-mode kW lasers]] - no civilian demand.
- [[Lead-free InAs quantum-dot SWIR image sensor]] - no buyer for whom lead is disqualifying.
- Criterion 10 (open space) cuts both ways: where nobody was industrialising an idea, the critics usually read it as absence of demand or of an owner, not as opportunity.

## 5. Weak evidence and incumbents that had already moved

- Evidence quality and the incumbent's roadmap are the weakest columns overall.
- Fifteen of sixteen candidates score 2 or lower on the incumbent's roadmap: in almost every case the incumbent had already closed the gap by the time the paper appeared.
- For [[Edge splitting against motor-cable overvoltage]] the recent papers could not be read at all.

## 6. The main finding: the two hard rules pull against each other

Low open-space scores cluster at the top of the ranking. The better the evidence for an idea, the more likely someone was already selling it. The three best-scoring candidates all failed on rule 1; the remaining thirteen all have a gating score of 2 or lower.

## 7. What widening the horizon showed

From the "Result" section of [[Evaluation Matrix 2030s]]. The user widened the horizon to "within the 2030s" and the same 16 findings were re-evaluated without new papers.

- **The wider horizon was not the main constraint.** It lifts criterion 3 (time to industry) for twelve candidates, but only two had failed on time alone, [[Double-gate silicon IGBT]] and [[Charge-balanced lateral GaN for 3.3-10 kV]], and for both the critic still found no owner and no shown advantage.
- **One candidate became plausible and is not on the market:** [[Membrane InP laser-modulator on silicon at 0.5 V]], narrowed to NTT's 64 Gb/s [[Optical IO chiplet|optical I/O chiplet]]. It has a named owner and a dated roadmap, but its advantage over rival link technologies is unmeasured, so it scores low.
- **Three are plausible on merit but already purchasable:** [[Proton-helium implant of SiC wafers against bipolar degradation]] (still the only one above 3.5), [[Perovskite direct-conversion X-ray flat panels]] and [[All-fibre hollow-core delivery for single-mode kW lasers]]. The market rule was not changed, so they stay excluded.
- **Eight are doubtful and four not plausible**, for reasons that have nothing to do with the date: no measured advantage over a product already on sale, or no buyer.
- **Follow-up: a full debate lowered the best score.** After rule 1 was relaxed (written off only if sold for production use), [[Proton-helium implant of SiC wafers against bipolar degradation]] was debated for three rounds and the critic was satisfied on a narrowed claim, the only such outcome among the 16. The same debate lowered its score from 3.71 to 3.34: the advantage over the incumbent buffer process is not demonstrated, the claim rests on a single sponsor, and the window is narrow, because once that maker's chips ship in volume the technique is on the market.
- **No candidate meets the full standard.** The shortlist of what to watch is in [[Most Interesting Findings]].

## What happened to the lanes

In the first run, per the progress log `findings/INDEX.md` as it stood then, integrated photonics, lasers and laser processing, and sensing were each paused after three failures, and power electronics after four. The three optics and beam shaping candidates were all withdrawn.
