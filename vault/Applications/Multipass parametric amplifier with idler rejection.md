---
tags: ["application"]
aliases: ["multipass-opa"]
lane: "Lasers and laser processing"
score: 2.71
verdict: "Withdrawn: no measured advantage over a product, no 2030 path (hard rule 2)"
verdict_2030s: "Doubtful"
score_2030s: 2.82
market_rule: "Passes"
---
# Multipass parametric amplifier with idler rejection

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout after two rounds. Not a recommended innovation.

> [!summary] In one sentence
> [[Multipass cell|Multipass]], [[Signal and idler|idler]]-rejecting [[OPA|parametric amplification]] is a real, replicated laboratory advance in conversion efficiency for pulses of about 150 fs and shorter at [[Pump laser|pump]] powers up to about 5 W; it is not shown to give an industrial advantage by 2030.

**Replaces / complements:** Originally the amplification stages in commercial [[Ultrashort-pulse laser|femtosecond]] OPAs; after round 1 the Stuttgart Instruments Alpha "HP" post-amplifier; after round 2 nothing identified.

**Key number:** 32-43 % conversion efficiency at three sites, but no result above 5.1 W pump; products take 8-80 W.

**Rank:** first run 7 of 16 failed candidates, weighted score 2.71 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 8 of 16, score 2.82, critic "Doubtful", market rule "Passes" - see [[Evaluation Matrix 2030s]]

## How it works
An OPA turns the fixed 1030 nm output of an industrial femtosecond laser into a tunable wavelength: in a nonlinear crystal a pump photon splits into a signal photon (the wanted wavelength) and an idler photon. Efficiency is limited because a strong idler recombines with the signal into pump light, and because pump and signal slide apart in time in the crystal. The usual remedy is a chain of two to four crystal stages. The new approach folds that chain into one crystal inside a multipass cell: at every mirror bounce the idler is removed and pump and signal are brought back into step, so each pass starts with no idler and overlapped pulses. The Stuttgart demonstrator uses a 1 mm [[PPLN]] crystal in a static cell of 11 x 5 x 5 cm ([Nature 2025](https://doi.org/10.1038/s41586-025-09665-w)).

## What it promised and what survived
The promise was 32-43 % efficiency against 9-12 % for commercial OPAs. What survived:
- The efficiency figures: 32 % at 1.7 µm (Stuttgart), 42.9 % at 1500 nm ([DESY / Class 5](https://arxiv.org/abs/2603.11880)), 42 % at 783 nm ([Institut d'Optique / Amplitude](https://arxiv.org/abs/2607.03092)).
- One same-conditions baseline: 2-3 times the signal of same-lab single-pass stages at 145 fs.
- A tunable version exists (1.4-1.85 µm).
- Nothing purchasable was found.

## Why it failed
- **Power.** The PPLN cell is damage-limited at 3.6-5.1 W pump; there is no quantitative scaling argument.
- **Headline.** Restated to about 2 times signal-only against 1030 nm-pumped products and nil in total usable light, because the idler is discarded. When tunable, efficiency falls to about 25-29 %.
- **Against the real incumbent.** The HP module gives up to 2 W from >7 W pump plus an idler; the multipass stage 1.5 W from 5.1 W, and 1.5 W is a damage-limit figure.
- **Buyer.** No unmet need was found for 0.5-1.5 W at 1.4-1.85 µm under 150 fs.
- No price, lifetime (longest run 24 h), tolerance or enclosure evidence.

## What would have to change to reopen it
The findings rank the gaps: the average-power ceiling, no measured advantage against a product, and loss of the idler. Also unexplained is why Light Conversion has held an idler-elimination patent since 2019 without shipping it. The only party positioned to ship is one small company with no stated product plan. The microjoule variants (KTA, LBO) were examined and found to have the same gaps.

## Under the 2030s horizon
The reassessment returns to the microjoule KTA and LBO variants as a signal-only power stage, for example in multiphoton-microscopy sources. Time credit is deserved for packaging, lifetime, tunable coatings and the schedule. Not answered: nothing exists above about 5 W pump, the saving has never been priced, the idler is lost, and the claimed twofold efficiency is a hope, not a carried-over result. The critic adds that the revived variants reopen the patent risk (EP3798723 runs to 2040) and that Light Conversion's silence since 2019 is not a calendar problem. **Critic: doubtful.** Market rule: passes.

From `findings/multipass-opa/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, Nägele et al., Nature 647 (2025)](https://doi.org/10.1038/s41586-025-09665-w)
- [Rajhans et al. (DESY / Class 5)](https://arxiv.org/abs/2603.11880)
- [Fayat et al. (Institut d'Optique / Amplitude)](https://arxiv.org/abs/2607.03092)
- [Thannheimer et al., Opt. Lett. 2026 (tunable)](https://www.pi4.uni-stuttgart.de/publications/files/2026_optlett_thannheimer.pdf)
- [Patent EP3798723](https://patents.google.com/patent/EP3798723B1/en)
- [Stuttgart Instruments Alpha](https://s-instruments.com/products/alpha/)
- [Light Conversion ORPHEUS](https://lightcon.com/product/orpheus-f-hybrid-opa)
- [Light Conversion acquires Class 5](https://www.class5photonics.com/news/light-conversion-acquires-class-5-photonics-gmbh/)
- [Amplitude Mango](https://amplitude-laser.com/add_ons/wavelength/mango/)

Full source list and debate: `findings/multipass-opa/final.md`
