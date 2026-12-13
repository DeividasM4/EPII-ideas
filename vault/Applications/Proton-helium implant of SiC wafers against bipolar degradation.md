---
tags: ["application"]
aliases: ["sic-defect-pinning-implant"]
lane: "Power electronics"
score: 3.71
verdict: "Rejected: already on the market (hard rule 1)"
verdict_2030s: "Satisfied (full debate, narrowed claim)"
score_2030s: 3.34
market_rule: "Passes (relaxed); verification service and samples disclosed"
---
# Proton-helium implant of SiC wafers against bipolar degradation

> [!success] Status after the full debate: critic satisfied on a narrowed claim
> Reopened after the user relaxed hard rule 1 (a candidate is written off only if sold for production use). Three rounds; the critic's last verdict is SATISFIED. Score lowered from 3.71 to 3.34, just under the 3.5 threshold, with no gating score of 2 or lower. It is the only one of the 16 candidates whose debate ended with a satisfied critic. It does not meet the full standard.

> [!summary] In one sentence
> A blanket proton [[Ion implantation|implant]] into the [[SiC]] [[Epitaxy|epitaxial]] wafer before device processing forms a [[Carrier-recombination layer|carrier-recombination layer]] near the substrate; the candidate is production use of this step by at least one maker (Mitsubishi Electric) in 750 / 1200 V automotive [[Trench MOSFET|trench MOSFETs]] during the 2030s, with its margin over a heavier [[Recombination-enhancing buffer layer|buffer layer]], its long-term reliability, its side effects and its cost all open.

**Replaces / complements:** Complements, does not replace, the recombination-enhancing buffer layer: Mitsubishi's structure drawing shows both. It sits beside low-defect substrates with [[Body diode|body-diode]] screening and [[SBD-embedded MOSFET|SBD-embedded MOSFETs]]. The idea that it could remove embedded Schottky diodes at 3.3 kV was dropped.

**Key number:** Early body-diode degraders about 3% of 823 chips at 1x10^14 H+/cm2 after 2 minutes at 420 A/cm², "roughly 1/4th" of an unspecified control; [[Reverse recovery|reverse-recovery charge]] down 58% in one example waveform.

**Rank:** score 3.34 after the full debate (lowest gating score 3) - see the addendum in [[Evaluation Matrix 2030s]]. First run: rank 1 of 16, score 3.71 - see [[Evaluation Matrix]]. Also [[Most Interesting Findings]] and [[Lessons]]. A PDF brief is in the repo at `briefs/sic-proton-implant.pdf`.

## How it works
[[Bipolar degradation]] is the slow rise of [[On-resistance|on-resistance]] and forward voltage when the MOSFET's built-in body diode conducts, caused by [[Stacking fault|stacking faults]] growing from [[Basal plane dislocation|basal plane dislocations]], line defects inherited from the substrate. A buffer layer is a heavily doped epitaxial layer above the substrate in which injected holes recombine before reaching those dislocations.

The step is a blanket, maskless proton implant (about 1 MeV, 10^12 to 10^14 cm-2) after epitaxy and before the 1600 °C-class activation anneal the process already has. It forms a carrier-recombination ("lifetime-killer") layer near the substrate. Implanting after device fabrication degrades the diode, and implanting into the substrate before epitaxy does not work ([JSAP Rev. 2025](https://doi.org/10.11470/jsaprev.250424)).

## What survived the full debate
- **A volume maker chose to add it.** Mitsubishi lists the proton layer as one of three features of its 4th-generation automotive trench chips, "under development, to be released to the market in sequence" ([Giho 2026](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2026/2603104.pdf)).
- **Large-sample screening result.** About 4,000 chips, 1270 of them unimplanted; forward characteristics unaffected ([EEPower 2025](https://eepower.com/technical-articles/next-gen-sic-mosfet-si-rc-igbt-bare-dies-and-transfer-mold-power-modules-high-power-density-high-efficiency-scalability-for-e-mobility/)).
- **Softer reverse recovery.** The one documented benefit that a buffer layer is not reported to give.
- **Fit with manufacturing.** A commercial line handles protons and helium at 260-2400 keV on 6 / 8 / 12-inch wafers.
- **Timing.** Production use by Mitsubishi within the 2030s is believable; no date is published.

## What did not survive
- **"Standard production step across SiC makers"** was withdrawn: no second device maker with implanted MOSFET lots was found.
- **A margin over the incumbent.** The control chips' structure is not public, and about 12% of them degraded in 2 minutes. No buffer-only against buffer-plus-implant comparison exists; a heavier buffer is a real substitute.
- **"Dislocation pinning" and "zero stacking faults".** The originators now think reduced carrier lifetime is "highly probable" the main effect; the zero figure is a small-sample diode result.
- **Elimination of the problem.** About 3% of implanted chips still degrade; screening presumably stays.
- **3.3 kV and above**, the backside route and "any SiC fab could adopt it" were dropped. The patent (JP 7513668 B2, anticipated expiry 2042) is owned by SHI-ATEX alone; helium does not appear in its claims or description.

## What the critic still lists as unresolved
1. Advantage over the incumbent buffer process is not demonstrated.
2. No reliability data beyond a 2-minute stress: nothing public on leakage, [[HTRB]], gate oxide or yield, and a service partner reports new stacking-fault nucleation sites after proton implantation (abstract only).
3. Single sponsor; it is not shown that Mitsubishi's 5th generation keeps the step.
4. Benefit capped in trench cells, where dislocations form at deep implants above the layer.
5. Single licensor to 2042; cost and throughput unpublished.
6. Narrow window: the day Mitsubishi's chips ship in volume, the candidate is on the market. The critic calls it believable for the 2030s and also the least novel kind of finding.
7. The two Mitsubishi papers behind the main result were read by nobody in the debate.

## Market status under the relaxed rule
Not sold for production use, as far as public sources show. Two disclosures: the paid "Zero SSF" verification service launched on 30 November 2026 by Tokyo Electron Device, SHI-ATEX and ITES (no statement about processing production wafers), and Mitsubishi's engineering samples, all marked "under development". Silent use inside parts already shipping cannot be excluded.

## History of earlier outcomes
- **First run (horizon about 2030):** rejected by the critic in round 1 on hard rule 1 as then written, because of the paid service. Score 3.71, the only candidate above the threshold.
- **2030s reassessment:** critic "plausible on merit"; market rule fails; score unchanged at 3.71. Timing was never this candidate's problem.
- **Full debate under the relaxed rule:** three rounds, critic SATISFIED on the narrowed claim above; score 3.34. Improvement, replacement difficulty, evidence quality and supply chain were lowered; open space was raised.

## Sources
- [Mitsubishi Electric Giho Vol. 100 No. 3, 2026 (read in full)](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2026/2603104.pdf)
- [EEPower / Bodo's 2025, Mitsubishi-authored article (read in full)](https://eepower.com/technical-articles/next-gen-sic-mosfet-si-rc-igbt-bare-dies-and-transfer-mold-power-modules-high-power-density-high-efficiency-scalability-for-e-mobility/)
- [Mitsubishi papers (read by nobody in the debate)](https://www.scientific.net/KEM.1021.7)
- [Mitsubishi papers, second (read by nobody in the debate)](https://www.scientific.net/SSP.376.33)
- [JSAP Rev. 2025, originators' review](https://doi.org/10.11470/jsaprev.250424)
- [Sci. Rep. 2022 diode study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9637098/)
- [Micromachines 15, 177: degradation in commercial trench parts](https://pmc.ncbi.nlm.nih.gov/articles/PMC10892601/)
- [Patent JP 2024-018648 A, Google Patents record](https://patents.google.com/patent/JP2024018648A/ja)
- [Mitsubishi product table](https://www.mitsubishielectric.co.jp/semiconductors/powerdevices/products/bare-die/)
- [Mitsubishi release, June 2026](https://www.mitsubishielectric.co.jp/ja/pr/2026/0604_sd/)
- [Tokyo Electron Device release, 30 Nov 2026](https://www.teldevice.co.jp/pro_info/2026/press_261130.php)
- [Verification service page](https://www.inrevium.com/general/sic-latent-defect-visualization)
- [SHI notice on SF-KHII services](https://www.shi.co.jp/english/info/2026/6kgpsq0000003yy1.html)
- [SHI-ATEX business introduction](https://www.shi-atex.com/wp/wp-content/uploads/2025/08/SHI-ATEX_Business_introduction.pdf)
- [Side effects (abstract only)](https://www.scientific.net/MSF.1190.1)
- [SmartSiC](https://eepower.com/technical-articles/fighting-bipolar-degradation-with-high-performance-sic-substrates/)

Full source list and debate: `findings/sic-defect-pinning-implant/final.md`
