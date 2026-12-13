---
tags: ["application"]
aliases: ["stepped-slab-silicon-mzm"]
lane: "Integrated photonics"
score: 2.74
verdict: "Withdrawn: patented prior art, advantage did not survive"
verdict_2030s: "Not plausible"
score_2030s: 2.74
market_rule: "Passes (unverifiable)"
---
# Stepped-slab all-silicon modulator

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout (hard rule 5; hard rule 1 compliance could not be established). Not a recommended innovation.

> [!summary] In one sentence
> A 2 mm all-silicon [[Carrier-depletion modulator|carrier-depletion]] [[MZM]] on a 300 mm line was measured at 94 GHz [[Electro-optic bandwidth|EO bandwidth]], but no claim stands as an innovation: the [[Slab|stepped slab]] is patented prior art at Ciena and Marvell, and its contribution to the bandwidth is unmeasured.

**Replaces / complements:** Proposed as a replacement for the uniform-slab silicon MZM cell in foundry [[PDK|PDKs]] (50-60 GHz published cells) and as an all-silicon alternative to [[TFLN]] and [[Heterogeneous integration|III-V-on-silicon]] modulators for [[400G per lane|400 Gb/s per lane]].

**Key number:** 94 GHz EO bandwidth at -3 V with [[Half-wave voltage|Vπ]] 7.5 V and 4.5 dB on-chip loss; the step's own share is +11 to +13 GHz in the authors' simulation and about 2 GHz in Ciena's.

**Rank:** first run 5 of 16 failed candidates, weighted score 2.74 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 13 of 16, score 2.74, critic "Not plausible", market rule "Passes (unverifiable)" - see [[Evaluation Matrix 2030s]]

## How it works
A Mach-Zehnder modulator splits light into two arms, shifts the phase in each with an electrical signal and recombines them. In silicon the phase shift comes from a reverse-biased p-n junction in the waveguide, the carrier-depletion modulator used in [[Silicon photonics|silicon photonic]] transceivers. Its speed is limited mainly by an RC time constant: the junction capacitance is charged through the resistance of the thin doped slab that connects the junction to the contacts. The paper's observation is that light sits in the rib, so the slab further out can be made thicker and more conductive. The authors use a staircase of 70 nm, 150 nm and 220 nm, formed from etch steps the platform already offers ([primary](https://arxiv.org/abs/2611.35453)).

## What it promised and what survived
The promise was about 100 GHz from a layout change with no added mask. What survived:
- The measurements were confirmed by the critic: 94 GHz at -3 V and 104 GHz at -5 V; one-wafer statistics (mean 92.8 GHz, σ 2.4 GHz); 360 Gb/s [[PAM4]] below the soft-decision [[FEC]] threshold.
- The authors' statement that no mask or process module was added was confirmed as an author statement.

## Why it failed
- **Novelty.** The stepped slab is patented: Ciena US 10,983,369 (priority 2018) and Marvell US 11,428,963 (priority 2020). The proposal missed both.
- **Size of the effect.** No measured uniform-slab control exists.
- **Need.** 400 Gb/s per lane was already demonstrated with >67 GHz silicon MZMs at lower loss (Tower/Coherent; imec/Ghent). No source gives the benefit of the extra bandwidth.
- **Loss.** 4.5 dB against 1.5-2.5 dB for competing silicon devices; the 0.85 dB [[TDECQ]] came from averaged eyes.
- **"Any foundry can adopt it"** was withdrawn pending the unread patent claims.
- The fab is unnamed and no adopter or foundry roadmap was found. The evidence is a single-group preprint from one wafer.

## What would have to change to reopen it
The findings list what is missing: a measured uniform-slab control device to show the step's real contribution; a reading of the Ciena and Marvell claims and the [[Freedom to operate|licence position]] (patents in force to about 2039-2040); a 400 Gb/s PAM4 demonstration with this device; and a named fab or adopter. It could be neither shown nor excluded that the geometry is already inside shipping Ciena or Marvell modulators. The preprint's own table lists better challengers.

## Under the 2030s horizon
The 2030 date was never among the withdrawal reasons, so the wider horizon changes nothing: criterion 3 improves on the calendar only, and a schedule without an owner is not a path. Prior art, the unmeasured contribution of the step, the 4.5 dB loss and the lack of any sourced need for about 100 GHz all stand. The critic's reading: if the step is worth having, the patent holders have had it since 2018 and it enters products silently; if it is not, nobody adopts it. Neither branch yields a candidate. **Critic: not plausible.** Market rule: passes only in the sense that nothing purchasable was found.

From `findings/stepped-slab-silicon-mzm/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary preprint (Fudan / Zhangjiang)](https://arxiv.org/abs/2611.35453)
- [Ciena US 10,983,369](https://patents.google.com/patent/US10983369)
- [Marvell US 11,428,963](https://patents.google.com/patent/US11428963)
- [Tower / Coherent 400 Gb/s per lane](https://towersemi.com/2026/03/23/03232026/)
- [GlobalFoundries 60 GHz MZM, OFC 2026](https://opg.optica.org/abstract.cfm?URI=OFC-2026-W1A.2)
- [UMC / SILITH](https://semiconductor-today.com/news_items/2026/jul/silith-umc-220726.shtml)
- [HyperLight TFLN](https://www.businesswire.com/news/home/20260317190165/en)
- [Han et al. 2023, slow-light MZM](https://doi.org/10.1126/sciadv.adi5339)
- [IEEE P802.3dv](https://www.ieee802.org/3/dv/index.html)

Full source list and debate: `findings/stepped-slab-silicon-mzm/final.md`
