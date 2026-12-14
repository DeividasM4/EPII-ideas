---
tags: ["application"]
aliases: ["membrane-inp-eadfb-on-si"]
lane: "Integrated photonics"
score: 2.16
verdict: "Withdrawn: no measured advantage over the purchasable incumbent"
verdict_2030s: "Plausible (64 Gb/s optical I/O chiplet only)"
score_2030s: 2.45
market_rule: "Passes"
---
# Membrane InP laser-modulator on silicon at 0.5 V

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout (hard rules 5 and 2). Not a recommended innovation.

> [!summary] In one sentence
> NTT reported, in an abstract only, a four-channel [[Membrane device|membrane]] [[EA-DFB]] array on silicon at 400 and 448 Gb/s [[PAM4]] per channel with a 0.5 V swing, but no claim stands as an innovation: the purchasable OpenLight/Tower modulator already runs at 0.6 V with integrated lasers.

**Replaces / complements:** Proposed as a replacement for vertical-junction [[Heterogeneous integration|heterogeneous]] [[InP]] [[EAM]]-plus-laser on silicon (OpenLight / Tower), silicon [[Microring modulator|microring modulators]] with external lasers, and discrete InP EMLs in [[CPO|co-packaged]] and [[400G per lane|400G-per-lane]] transmitters.

**Key number:** 0.5 V swing ([[Extinction ratio|extinction]] unknown) against the incumbent's 0.6 Vpp at >3.5 dB extinction; 26 fF against 67 fF capacitance is the one measured difference left.

**Rank:** first run 14 of 16 failed candidates, weighted score 2.16 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 1 of 16, score 2.45, critic "Plausible (64 Gb/s [[Optical IO chiplet|optical I/O chiplet]] only)", market rule "Passes" - see [[Evaluation Matrix 2030s]]

## How it works
An EAM is a short piece of semiconductor whose optical absorption changes with applied voltage; put after a [[DFB laser]] it makes an EA-DFB, the standard high-speed transmitter of data-centre optics. In conventional devices the diode is vertical, in a mesa roughly 2 µm tall. In NTT's version an InP quantum-well layer is directly bonded above a finished silicon waveguide, etched into islands, and InP is then [[Regrowth|regrown]] around them and doped sideways, giving a lateral diode in a film about 230 nm thick ([NTT](https://www.rd.ntt/e/research/JN202206_18502.html)). The junction area is small and the light tightly confined, which is what allows a low drive voltage.

## What it promised and what survived
The promise was a 4.5-fold lower drive swing with no external laser. What survived:
- Junction capacitance of 26 fF (150 µm membrane EAM) against 67 fF for the OpenLight device; the scout conceded this is not by itself something a buyer pays for.
- The abstract's figures (line rate, 0.5 V, 3.2 Tb/s per mm) were confirmed against the abstract page ([OFC Th4A.1](https://opg.optica.org/abstract.cfm?uri=OFC-2026-Th4A.1)); neither side could open the full paper.
- No membrane lateral-junction EA-DFB on silicon is offered for sale.

## Why it failed
- **4.5-fold lower swing: withdrawn.** The proposal used 2.25 Vpp from a panel report; OpenLight/Tower's own March 2025 release states 0.6 Vpp with >3.5 dB extinction at 400G per lane. The membrane device's extinction ratio, [[TDECQ]], temperature and output power at 0.5 V are unknown.
- **"No external laser."** The packaged chiplet is described as fed by a 13 dBm [[CW]] laser through a splitter; the incumbent already integrates DFB lasers with 448G EAMs.
- **Output power.** About 2 mW at 25 °C and 1 mW at 80 °C in fibre; link closure at 400G not shown.
- **Product path.** NTT's PEC-3 is a 64 Gb/s chip-to-chip chiplet: samples Q4 2028, scale-up around 2031. No statement ties a 400G membrane device to a product.

## What would have to change to reopen it
The findings rank what is missing: reliability data for regrown lateral-junction membrane lasers and EAMs on silicon, the full primary paper, and wafer diameter, yield and regrowth site. Whether NTT's PEC-2 engine (samples 2026) contains a membrane modulator is not settled, which bears on the market rule.

## Under the 2030s horizon
Narrowed to the product NTT is actually building: membrane modulators and lasers in its PEC-3 optical chiplet for 64 Gb/s-class package-to-package links (samples Q4 2028, scale-up around 2031, output by about 2033). The longer horizon answers the timing objection: there is a named owner and a dated roadmap. It does not answer the advantage: nothing is measured against rings, [[VCSEL|VCSELs]] or copper, the programme evidence is thin (the NEDO release does not name the membrane structure), and no ageing data exist for regrown membrane devices. The 400G claim stays withdrawn. **Critic: plausible, for the 64 Gb/s optical I/O chiplet only.** Market rule: passes, with the PEC-2 modulator type unsettled.

From `findings/membrane-inp-eadfb-on-si/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Added source (14 December 2026)

After the review, one paper was added and read in full: Hiraki et al., "50-GHz-Bandwidth Membrane InGaAsP Electro-Absorption Modulator on Si Platform", *J. Lightwave Technol.* 39 (16), 5300-5306 (2021), [doi:10.1109/JLT.2021.3082710](https://doi.org/10.1109/JLT.2021.3082710). It is the only full-text paper on the membrane device in the record. It verifies the structure (600 nm quantum-well core buried in a 230 nm InP layer, lateral p-i-n junction, 100 nm above a 220 x 440 nm silicon waveguide) and the bond-then-regrow process, and reports about 50 GHz bandwidth and 112 Gb/s PAM4 at 25 to 50 °C. It is a modulator only, needed about 2 V of swing, and is not the 0.5 V result, so the verdict and score are unchanged. Notes: `findings/membrane-inp-eadfb-on-si/20-added-source-hiraki-2021.md`.

## Sources
- [Primary, OFC 2026 Th4A.1 (abstract only)](https://opg.optica.org/abstract.cfm?uri=OFC-2026-Th4A.1)
- [VLSI 2026 paper, third-party summary](https://www.simpletechtrend.com/en/post/ntt-membrane-iii-v-eam-silicon-photonics-vlsi2026-en)
- [NTT process description](https://www.rd.ntt/e/research/JN202206_18502.html)
- [OFC 2026 400G modulator panel report](https://www.simpletechtrend.com/en/post/ofc2026-400g-lane-optical-modulators-siph-inp-panel-en)
- [OpenLight / Tower 400G chip](https://www.eenewseurope.com/en/openlight-tower-show-400g-photonic-chip/)
- [OpenLight 3.2T DR8](https://www.laserfocusworld.com/directory/finished-optics-coatings-components/optics/press-release/55363665/openlight-photonics-inc-openlight-introduces-32t-dr8-silicon-photonics-pics-as-well-as-16t-dr8-lro-and-lpo-variants)
- [NTT roadmap](https://xenospectrum.com/en/ntt-pec-staged-roadmap/)
- [NEDO programme](https://group.ntt/en/newsrelease/2026/10/20/261020a.html)
- [InP shortage](https://xenospectrum.com/en/lumentum-inp-ai-optics-shortage/)

Full source list and debate: `findings/membrane-inp-eadfb-on-si/final.md`
