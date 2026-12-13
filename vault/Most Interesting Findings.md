---
tags: ["evaluation"]
aliases: ["What to watch"]
---
# Most Interesting Findings

> [!warning] Not a list of recommended innovations
> No candidate meets the full standard (3.5 or more, no gating score of 2 or lower, passes rule 1, critic finds it plausible). This is the "Most interesting findings, and what to watch" table from [[Evaluation Matrix 2030s]], with each row linked to its application note.

In the reassessment, the [[SiC]] [[Ion implantation|implant]], the [[Perovskite|perovskite]] X-ray panel and [[Hollow-core fibre|hollow-core]] kilowatt delivery were judged plausible on merit but already purchasable, the most interesting findings if "on the market" is read less strictly. The SiC implant has since been debated in full under a relaxed rule (see the update below the table). The [[Membrane device|membrane]] [[InP]] [[EA-DFB|laser-modulator]] is the one candidate that is plausible and not on the market, narrowed to NTT's 64 Gb/s [[Optical IO chiplet|optical I/O chiplet]].

| Finding | Why it is interesting | What would settle it |
|---|---|---|
| [[Proton-helium implant of SiC wafers against bipolar degradation\|SiC proton/helium implant]] | One added implant on standard wafers suppresses [[Bipolar degradation\|bipolar degradation]]; 4,000-chip industrial trial; no device redesign. Update: full debate ended with a satisfied critic on a narrowed claim (one maker, automotive [[Trench MOSFET\|trench MOSFETs]]); score 3.34 | A like-for-like comparison against a modern [[Recombination-enhancing buffer layer\|buffer layer]], and a named device maker using it in volume |
| [[Perovskite direct-conversion X-ray flat panels\|Perovskite X-ray flat panels]] | [[Direct conversion]] at radiography energies on unmodified display [[TFT backplane\|backplanes]]; 100+ detectors with up to 420 days of data | Panels larger than 10 x 10 cm without defects, [[Lag and ghosting\|lag]] and stress data, and the outcome of the lead exemption |
| [[All-fibre hollow-core delivery for single-mode kW lasers\|Hollow-core kW delivery]] | 2 kW [[Single-mode\|single-mode]] over 2.45 km, replicated by four groups, on fibre already made in volume | Lifetime and flexing data on a jacketed cable, and one civilian buyer who needs more than 100 m |
| [[Membrane InP laser-modulator on silicon at 0.5 V\|Membrane InP laser-modulator]] | 0.5 V drive could remove the driver chip; the only candidate with an owner and a dated roadmap | [[Extinction ratio]], output power and reliability at 0.5 V, and a comparison with ring and [[VCSEL]] links |
| [[Double-gate silicon IGBT\|Double-gate IGBT]] | 16% lower [[Switching loss\|switching loss]] shown at 2100 A on standard silicon steps | The saving at equal [[Voltage slew rate\|dV/dt]], and any maker committing to a chip and driver |
| [[Multipass parametric amplifier with idler rejection\|Multipass parametric amplifier]] | Replicated at three sites with company co-authors | A result above 10 W of [[Pump laser\|pump]], and a comparison with the product module it would replace |

**Update after the full debate.** After the reassessment the user relaxed hard rule 1 (a candidate is written off only if sold for production use) and the SiC implant was debated in full. It is now the only candidate whose debate ended with a satisfied critic, on a narrowed claim: production use of a proton-implanted [[Carrier-recombination layer|carrier-recombination layer]] by at least one maker (Mitsubishi Electric) in 750/1200 V automotive trench MOSFETs during the 2030s. Its score fell from 3.71 to 3.34, still under the 3.5 threshold. What the critic still lists as unresolved: the advantage over the incumbent buffer process is not demonstrated, the claim rests on a single sponsor, and the window is narrow, because once Mitsubishi's chips ship in volume the technique is on the market.

PDF briefs for this finding and for the membrane InP finding are in the repo's `briefs/` folder: `sic-proton-implant.pdf` and `membrane-inp-laser-modulator.pdf`.

Back to [[Home]].
