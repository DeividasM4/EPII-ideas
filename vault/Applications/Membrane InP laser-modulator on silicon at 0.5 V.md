---
tags: ["application"]
aliases: ["membrane-inp-eadfb-on-si"]
lane: "Integrated photonics"
score: 2.16
verdict: "Withdrawn: no measured advantage over the purchasable incumbent"
---
# Membrane InP laser-modulator on silicon at 0.5 V

> [!failure] Did not pass the debate
> Withdrawn by the scout (hard rules 5 and 2). Not a recommended innovation.

> [!summary] In one sentence
> NTT reported, in an abstract only, a four-channel [[Membrane device|membrane]] [[EA-DFB]] array on silicon at 400 and 448 Gb/s [[PAM4]] per channel with a 0.5 V swing, but no claim stands as an innovation: the purchasable OpenLight/Tower modulator already runs at 0.6 V with integrated lasers.

**Replaces / complements:** Proposed as a replacement for vertical-junction [[Heterogeneous integration|heterogeneous]] [[InP]] [[EAM]]-plus-laser on silicon (OpenLight / Tower), silicon [[Microring modulator|microring modulators]] with external lasers, and discrete InP EMLs in [[CPO|co-packaged]] and [[400G per lane|400G-per-lane]] transmitters.

**Key number:** 0.5 V swing ([[Extinction ratio|extinction]] unknown) against the incumbent's 0.6 Vpp at >3.5 dB extinction; 26 fF against 67 fF capacitance is the one measured difference left.

**Rank:** 14 of 16 failed candidates, weighted score 2.16 - see [[Evaluation Matrix]] and [[Lessons]]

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
