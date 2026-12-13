---
tags: ["home"]
aliases: ["Start", "Index"]
---
# Home

> [!failure] Result: no candidate meets the full standard, under either horizon
> First run (horizon about 2030): all 16 candidates were withdrawn by their scouts or rejected by their critics. Re-evaluation (horizon "within the 2030s", same findings, no new papers): still none meets the full standard. One was plausible and off the market (the [[Membrane device|membrane]] [[InP]] [[EA-DFB|laser-modulator]], narrowed to a 64 Gb/s [[Optical IO chiplet|optical I/O chiplet]]) but scores low; three were plausible on merit but could already be bought. Follow-up, after rule 1 was relaxed: the [[SiC]] [[Ion implantation|implant]] was debated in full and is the only candidate whose debate ended with a satisfied critic, on a narrowed claim, at 3.34, still under the 3.5 threshold. This vault is not a list of recommended innovations.

The project set out to find about five photonics or electronics innovations from the research literature that could be implemented in industry by about 2030: not revolutionary, only advantageous enough to justify replacing or complementing a current technology or process. Scouts proposed candidates in five lanes, a critic challenged each one in a debate of up to five rounds, and the survivors were to be scored against eleven weighted criteria. Two hard rules did most of the work: the innovation must not already be purchasable in any form (rule 1), and there must be a believable path to industrial use by about 2030 (rule 2). Sixteen candidates were examined and none survived; four of the five lanes were paused after three or four failures.

On 13 December 2026 the user widened the horizon from about 2030 to "within the 2030s" and asked for the same 16 findings to be re-evaluated without new papers. Each candidate got an author-side reassessment and a critic's check. The market rule was not changed.

- [[Evaluation Matrix 2030s]] - the re-evaluation: ranking, changed scores and justifications
- [[Most Interesting Findings]] - six findings worth watching, and what would settle each
- [[Evaluation Matrix]] - the first-run scores with one-line justifications
- [[Lessons]] - why the candidates failed, grouped by cause, and what widening the horizon showed

## Result under the 2030s horizon

- **The wider horizon was not the main constraint.** It lifts criterion 3 for twelve candidates, but only two of the sixteen (the double-gate [[IGBT]] and the multi-kV [[GaN]] transistor) had failed on time alone, and for both the critic still found no owner and no shown advantage.
- **One candidate is now plausible and not on the market: the membrane InP laser-modulator**, narrowed to NTT's 64 Gb/s optical I/O chiplet. It has a named owner and a dated roadmap, but its advantage over rival link technologies is unmeasured, so it scores low (gating score 2 on improvement).
- **Three are plausible on merit but already purchasable:** the SiC implant (still the only one above 3.5), the [[Perovskite|perovskite]] X-ray panel and [[Hollow-core fibre|hollow-core]] kilowatt delivery. These are the most interesting findings if "on the market" is read less strictly.
- **Eight are doubtful and four not plausible**, for reasons that have nothing to do with the date: no measured advantage over a product already on sale, or no buyer.
- **No candidate meets the full standard** (3.5 or more, no gating score of 2 or lower, passes rule 1, critic finds it plausible).

**Follow-up after the reassessment.** The user relaxed hard rule 1 (a candidate is written off only if sold for production use) and asked for the SiC implant to be debated in full, with no new candidates. The debate ran three rounds and ended with the critic satisfied on a narrowed claim: production use of a proton-implanted [[Carrier-recombination layer|carrier-recombination layer]] by at least one maker (Mitsubishi Electric) in 750/1200 V automotive [[Trench MOSFET|trench MOSFETs]] during the 2030s. The debate also lowered the score from 3.71 to 3.34, with no gating score of 2 or lower. This supersedes the bullets above where they mention the SiC implant. No further scouting is planned.

Stated plainly:
- **No candidate meets the full standard.** The SiC implant is under the 3.5 threshold after its debate.
- **One finished a debate with a satisfied critic:** [[Proton-helium implant of SiC wafers against bipolar degradation]], on the narrowed claim, score 3.34. It is not sold for production use; a paid verification service and sample shipments are disclosed.
- **One is plausible and off the market:** [[Membrane InP laser-modulator on silicon at 0.5 V]], narrowed to NTT's 64 Gb/s optical I/O chiplet. Its gating score on improvement is 2.
- **Two were judged plausible on merit but purchasable** in the reassessment and were not re-examined under the relaxed rule: [[Perovskite direct-conversion X-ray flat panels]] and [[All-fibre hollow-core delivery for single-mode kW lasers]].
- PDF briefs for the two findings taken further are in the repo's `briefs/` folder: `sic-proton-implant.pdf` and `membrane-inp-laser-modulator.pdf`.

### Ranking under the 2030s horizon

Ordered as in the reassessment: by the critic's verdict first, then by weighted score. The SiC row shows the values after its full debate (the addendum in [[Evaluation Matrix 2030s]]); its position in the table was not changed.

| Rank | Candidate | Lane | Critic, 2030s | Market rule | Score 2030s | Score first run | Lowest gating | Deciding reason |
|---|---|---|---|---|---|---|---|---|
| 1 | [[Membrane InP laser-modulator on silicon at 0.5 V]] | Integrated photonics | Plausible (64 Gb/s optical I/O chiplet only) | Passes | **2.45** | 2.16 | 2 | Named owner with a dated roadmap; advantage over rings, [[VCSEL\|VCSELs]] and copper still unmeasured |
| 2 | [[Proton-helium implant of SiC wafers against bipolar degradation]] | Power electronics | Satisfied (full debate, narrowed claim) | Passes (relaxed); verification service and samples disclosed | **3.34** | 3.71 | 3 | Addendum: one maker has the step in automotive trench chips at sample stage; advantage over the incumbent buffer process not demonstrated; single sponsor |
| 3 | [[Perovskite direct-conversion X-ray flat panels]] | Sensing | Plausible on merit (static, non-medical, small panels) | Fails | **3.08** | 2.97 | 3 | Time was the main obstacle on merit; against [[CsI scintillator\|CsI]] the only measured gain is resolution; lead exemption unproven |
| 4 | [[All-fibre hollow-core delivery for single-mode kW lasers]] | Optics and beam shaping | Plausible on merit (product class, links well over 100 m) | Fails | **3.00** | 2.58 | 2 | Qualification time was the obstacle; the spliced [[Fibre termination\|termination]] still has no measured advantage and civilian demand is undocumented |
| 5 | [[Roll-to-roll laser structuring of battery electrodes]] | Lasers and processing | Doubtful (unsold deep-channel variant) | Fails | **3.00** | 2.89 | 3 | No measured advantage over grooving already sold or over fast-charge chemistry |
| 6 | [[Permanent phase trimming by over-driving suspended heaters]] | Integrated photonics | Doubtful | Passes | **3.00** | 2.79 | 1 | Timing answered; still saves 0.2-2.3 mW per element with [[Phase trimming\|laser trimming]] already on sale |
| 7 | [[Individually gated multi-beam matrix for ultrashort-pulse machining]] | Optics and beam shaping | Doubtful | Fails | **2.84** | 2.74 | 2 | Time was never the obstacle; developer moved to [[Polygon scanner\|polygon]] scanning and [[SLM]] stamping |
| 8 | [[Multipass parametric amplifier with idler rejection]] | Lasers and processing | Doubtful | Passes | **2.82** | 2.71 | 2 | Unpriced saving, lost [[Signal and idler\|idler]] and a patent to 2040 are not time problems |
| 9 | [[Ge-on-Si single-photon arrays on a 300 mm image-sensor line]] | Sensing | Doubtful | Passes | **2.82** | 2.71 | 2 | No application where it beats 940 nm silicon or [[InGaAs]], which gain the same years |
| 10 | [[Lead-free InAs quantum-dot SWIR image sensor]] | Sensing | Doubtful | Passes | **2.58** | 2.47 | 1 | Efficiency gap at 1.4 um reopened; a lead-free Ge/CMOS sensor already ships |
| 11 | [[Double-gate silicon IGBT]] | Power electronics | Doubtful | Passes | **2.55** | 2.45 | 2 | Rejected on time alone, but the gain over single-gate drive is small and nobody owns it after nine years |
| 12 | [[Charge-balanced lateral GaN for 3.3-10 kV]] | Power electronics | Doubtful | Passes | **2.24** | 2.13 | 1 | No die-level advantage over 10 kV SiC, which is ten years ahead |
| 13 | [[Stepped-slab all-silicon modulator]] | Integrated photonics | Not plausible | Passes (unverifiable) | **2.74** | 2.74 | 2 | Never a timing failure: patented prior art with an unmeasured contribution |
| 14 | [[Edge splitting against motor-cable overvoltage]] | Power electronics | Not plausible | Passes | **2.66** | 2.55 | 2 | Filter cannot be removed; negligible margin over [[T-type inverter\|three-level]] drives on sale |
| 15 | [[All-silica nanostructured UV laser coatings]] | Optics and beam shaping | Not plausible | Passes | **2.39** | 2.39 | 2 | No industrial buyer for the one verified advantage; originators left [[Fused silica\|silica]] |
| 16 | [[Etch-free single-shot through-glass drilling]] | Lasers and processing | Not plausible | Passes | **2.03** | 2.03 | 1 | Incumbent sells the same via range; no work since June 2025 |

## First-run result (horizon about 2030)

None of the 16 candidates passed the debate: every one was withdrawn by its scout or rejected by its critic. The table ranks the failed candidates by how close they came. A candidate would be satisfactory only at 3.5 or more overall, with no gating score of 2 or lower, and only if it also passed the hard rules.

| Rank | Candidate | Lane | Weighted | Lowest gating score | Outcome | Main reason |
|---|---|---|---|---|---|---|
| 1 | [[Proton-helium implant of SiC wafers against bipolar degradation]] | Power electronics | **3.71** | 4 | Rejected, rule 1 (on the market) | Strongest technically; out only because the service went on sale two weeks before the debate. |
| 2 | [[Perovskite direct-conversion X-ray flat panels]] | Sensing | **2.97** | 3 | Rejected, rule 1 (evaluation units offered) | Real and well evidenced, but already offered for evaluation and exposed to the lead rules. |
| 3 | [[Roll-to-roll laser structuring of battery electrodes]] | Lasers and processing | **2.89** | 3 | Withdrawn, rule 1 (on the market) | Chinese equipment makers already sell the process; the research adds only a deeper-channel variant. |
| 4 | [[Permanent phase trimming by over-driving suspended heaters]] | Integrated photonics | **2.79** | 1 | Withdrawn (advantage, rule 2) | Almost free to adopt, but it saves about a milliwatt and drifts at operating temperature. |
| 5 | [[Stepped-slab all-silicon modulator]] | Integrated photonics | **2.74** | 2 | Withdrawn (prior art, advantage) | Easy to make, but incumbents patented it years ago and already meet the need. |
| 6 | [[Individually gated multi-beam matrix for ultrashort-pulse machining]] | Optics and beam shaping | **2.74** | 2 | Withdrawn (rule 1 unclear, advantage) | The 30x was mostly a 20x difference in laser power. |
| 7 | [[Multipass parametric amplifier with idler rejection]] | Lasers and processing | **2.71** | 2 | Withdrawn (advantage) | Best replicated of all, but capped at about 5 W of [[Pump laser\|pump]] with no gain over the product it would replace. |
| 8 | [[Ge-on-Si single-photon arrays on a 300 mm image-sensor line]] | Sensing | **2.71** | 2 | Withdrawn (rule 2) | Manufacturable on a mainstream line, but [[DCR\|dark counts]] rise 2.5x per 10 C. |
| 9 | [[All-fibre hollow-core delivery for single-mode kW lasers]] | Optics and beam shaping | **2.58** | 2 | Withdrawn (rule 1, demand) | Impressive physics with no civilian demand, and the fibre is already for sale. |
| 10 | [[Edge splitting against motor-cable overvoltage]] | Power electronics | **2.55** | 2 | Withdrawn (advantage) | Thin margin over a drive you can already buy, and the filter stays. |
| 11 | [[Lead-free InAs quantum-dot SWIR image sensor]] | Sensing | **2.47** | 1 | Withdrawn (rule 2) | Worse than what it replaces, with no buyer blocked by lead. |
| 12 | [[Double-gate silicon IGBT]] | Power electronics | **2.45** | 1 | Rejected, rule 2 (no 2030 path) | Nobody sells it, but nobody is committed to building it either. |
| 13 | [[All-silica nanostructured UV laser coatings]] | Optics and beam shaping | **2.39** | 2 | Withdrawn (advantage) | Wins a [[LIDT\|single-shot]] test and loses the multi-shot one that matters. |
| 14 | [[Membrane InP laser-modulator on silicon at 0.5 V]] | Integrated photonics | **2.16** | 2 | Withdrawn (advantage) | The purchasable incumbent already runs at 0.6 V with integrated lasers. |
| 15 | [[Charge-balanced lateral GaN for 3.3-10 kV]] | Power electronics | **2.13** | 1 | Withdrawn, rule 2 (too early) | A good physics result a decade from a product. |
| 16 | [[Etch-free single-shot through-glass drilling]] | Lasers and processing | **2.03** | 1 | Withdrawn (advantage, rule 2) | The holes it makes cannot be used by the next process step. |

## Application notes by lane

**Power electronics**
- [[Proton-helium implant of SiC wafers against bipolar degradation]] - first run: Rejected: already on the market (hard rule 1); 2030s: Satisfied (full debate, narrowed claim), market rule passes (relaxed); verification service and samples disclosed
- [[Edge splitting against motor-cable overvoltage]] - first run: Withdrawn: no demonstrated advantage over products on sale; 2030s: Not plausible, market rule passes
- [[Double-gate silicon IGBT]] - first run: Rejected: no believable path to 2030 (hard rule 2); 2030s: Doubtful, market rule passes
- [[Charge-balanced lateral GaN for 3.3-10 kV]] - first run: Withdrawn: too early, no 2030 path (hard rule 2); 2030s: Doubtful, market rule passes

**Sensing, imaging and displays**
- [[Perovskite direct-conversion X-ray flat panels]] - first run: Rejected: already offered for evaluation (hard rule 1); 2030s: Plausible on merit (static, non-medical, small panels), market rule fails
- [[Ge-on-Si single-photon arrays on a 300 mm image-sensor line]] - first run: Withdrawn: no usable uncooled application by 2030 (hard rule 2); 2030s: Doubtful, market rule passes
- [[Lead-free InAs quantum-dot SWIR image sensor]] - first run: Withdrawn: worse than incumbents, no 2030 path (hard rule 2); 2030s: Doubtful, market rule passes

**Lasers and laser processing**
- [[Roll-to-roll laser structuring of battery electrodes]] - first run: Withdrawn: already on the market (hard rule 1); 2030s: Doubtful (unsold deep-channel variant), market rule fails
- [[Multipass parametric amplifier with idler rejection]] - first run: Withdrawn: no measured advantage over a product, no 2030 path (hard rule 2); 2030s: Doubtful, market rule passes
- [[Etch-free single-shot through-glass drilling]] - first run: Withdrawn: holes cannot be [[Via metallisation|metal-filled]], no 2030 path (hard rule 2); 2030s: Not plausible, market rule passes

**Integrated photonics**
- [[Permanent phase trimming by over-driving suspended heaters]] - first run: Withdrawn: advantage did not survive, no 2030 path (hard rule 2); 2030s: Doubtful, market rule passes
- [[Stepped-slab all-silicon modulator]] - first run: Withdrawn: patented prior art, advantage did not survive; 2030s: Not plausible, market rule passes (unverifiable)
- [[Membrane InP laser-modulator on silicon at 0.5 V]] - first run: Withdrawn: no measured advantage over the purchasable incumbent; 2030s: Plausible (64 Gb/s optical I/O chiplet only), market rule passes

**Optics and beam shaping for laser systems**
- [[Individually gated multi-beam matrix for ultrashort-pulse machining]] - first run: Withdrawn: market rule not passed, no advantage at equal power; 2030s: Doubtful, market rule fails
- [[All-fibre hollow-core delivery for single-mode kW lasers]] - first run: Withdrawn: fibre already on sale, no civilian demand; 2030s: Plausible on merit (product class, links well over 100 m), market rule fails
- [[All-silica nanostructured UV laser coatings]] - first run: Withdrawn: no multi-shot or lifetime advantage; 2030s: Not plausible, market rule passes

## Glossary

Technical terms are linked the first time they appear in each note; the notes are in the `Glossary` folder.
