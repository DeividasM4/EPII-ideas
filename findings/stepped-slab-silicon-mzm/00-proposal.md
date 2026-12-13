# Stepped-slab all-silicon Mach-Zehnder modulator with ~100 GHz bandwidth for 400 Gb/s-per-lane optical links

- **Slug:** `stepped-slab-silicon-mzm`
- **Lane:** Integrated photonics (optical interconnects, modulators, on-chip lasers, photonic packaging)
- **Primary paper:** X. Liu, F. Yu, X. Hu, Z. Cai, H. Zhao, H. Cai, W. Chu (Fudan University / Zhangjiang Laboratory), "Beyond 100 GHz Silicon Mach-Zehnder Modulators Enabled by Spatially Selective Optimization", arXiv:2611.35453, submitted 26 Nov 2026. <https://arxiv.org/abs/2611.35453> (full text read; **preprint, not yet peer reviewed**, no journal reference listed).
- **Supporting sources:**
  - GlobalFoundries 60 GHz foundry MZM for 200G/λ, OFC 2026 W1A.2: <https://opg.optica.org/abstract.cfm?URI=OFC-2026-W1A.2> (abstract read)
  - Han et al., "Slow-light silicon modulator with 110-GHz bandwidth", Sci. Adv. 9, eadi5339 (2023): <https://doi.org/10.1126/sciadv.adi5339> (read via PMC, <https://pmc.ncbi.nlm.nih.gov/articles/PMC10588946>) - background, all-silicon 110 GHz by a different route
  - Yue et al., "Silicon modulator exceeding 110 GHz using tunable time-frequency equalization", Optica 12, 203 (2025), preprint <https://arxiv.org/abs/2410.09816> (abstract read; device numbers taken from the comparison table of the primary paper)
  - Hu et al., "400-Gbps/λ ultrafast silicon microring modulator...", same lab, same 300 mm platform: <https://arxiv.org/abs/2509.01555> (abstract read)
  - Tower Semiconductor / Coherent press release, 23 Mar 2026, 400 Gb/s/lane with a silicon MZM: <https://towersemi.com/2026/03/23/03232026/> (read)
  - IEEE P802.3dv 400 Gb/s/Lane Signaling Task Force page: <https://www.ieee802.org/3/dv/index.html> (read)

## One-sentence claim
Thickening the silicon slab in two steps (70 -> 150 -> 220 nm) between the waveguide and its electrical contacts lowers the series resistance of a standard carrier-depletion silicon modulator enough to raise its measured electro-optic bandwidth to 94 GHz at -3 V and 104 GHz at -5 V (against ~60 GHz for today's foundry devices) at an unchanged drive voltage (Vπ = 7.5 V for 2 mm), using only the etch and implant steps a 300 mm silicon photonics line already has.

## What it is
A **Mach-Zehnder modulator (MZM)** splits light into two waveguide arms, shifts the optical phase in each arm with an electrical signal, and recombines them so the phase difference becomes an intensity change. In silicon the phase shift comes from the *plasma-dispersion effect*: a reverse-biased p-n junction built into the waveguide is depleted of carriers by the drive voltage, which changes the refractive index. This is the "carrier-depletion" modulator used in essentially all silicon photonic transceivers.

Its speed is limited mainly by an RC time constant: the junction capacitance C, charged through the series resistance R of the thin doped silicon "slab" that connects the junction to the metal contacts about 1 µm away. The usual way to cut R is heavier doping, but doping near the optical mode absorbs light and changes the modulation efficiency.

The primary paper's observation is that light and current use different parts of the cross-section. By its simulation 99.99% of the optical power sits in the rib and its immediate vicinity, so the slab further out can be made thicker (more conductive cross-section) without the light noticing much. The authors approximate an ideal graded slab with a staircase: 70 nm next to the rib, then 150 nm, then the full 220 nm at the contacts, with the step starting 500 nm from the rib edge. They state the structure "was formed by combining the 70 nm and 150 nm etch steps" that the platform already offers for grating couplers and rib waveguides, i.e. no added mask or process module ([paper, Fabrication section](https://arxiv.org/abs/2611.35453)).

What the paper measured (all from <https://arxiv.org/abs/2611.35453>):

- 2 mm travelling-wave, series push-pull MZM, O-band (1310 nm), on a 300 mm silicon photonics platform described as "a commercial standard CMOS silicon-photonic platform" (the foundry is not named).
- 3 dB electro-optic (EO) bandwidth: 94 GHz at -3 V bias, 104 GHz at -5 V.
- Vπ (voltage for a π phase shift; lower is better) = 7.5 V; Vπ·L = 1.5 V·cm.
- On-chip insertion loss 4.5 dB.
- Wafer-level statistics across the 300 mm wafer: mean bandwidth 92.8 GHz (σ 2.4 GHz) at -3 V and 100.8 GHz (σ 1.6 GHz) at -5 V; mean Vπ·L 1.5 V·cm (σ 0.053 V·cm).
- Data: 224 Gb/s PAM4 (112 GBaud) with TDECQ 0.85 dB; PAM4 bit-error rate below the hard-decision FEC threshold at 300 Gb/s and below the soft-decision FEC threshold at 360 Gb/s; open eyes at 170 GBaud PAM8 (510 Gb/s) with a 30-tap feed-forward equaliser. All driven directly from an arbitrary waveform generator, without a driver amplifier.
- Simulated counterpart without the stepped slab, same doping: 67 GHz (-3 V) and 79 GHz (-5 V) versus 78 / 92 GHz with it (matched termination). Part of the measured bandwidth therefore comes from a deliberate 40 Ω termination mismatch (~1 dB peaking), which the authors separate out themselves.

My inference, not the paper's measurement: the stepped slab itself is worth roughly +11 to +13 GHz (about 16%) on a 2 mm device; the remainder of the gap to ordinary foundry devices comes from doping, electrode and termination design that accompanies it.

## What it replaces or complements
- **Replaces** the standard uniform-slab carrier-depletion MZM cell in silicon photonics process design kits (PDKs, the device libraries foundries give designers). Published reference points for today's foundry devices: GlobalFoundries reports a 60 GHz MZM for 200 Gb/s per wavelength in its 300 mm foundry ([OFC 2026 W1A.2](https://opg.optica.org/abstract.cfm?URI=OFC-2026-W1A.2)); STMicroelectronics quotes 50 GHz MZM bandwidth for its PIC100 platform ([ST blog](https://blog.st.com/pic100); figure taken from a search-result excerpt, page itself not opened, as are the HyperLight and OpenLight/Tower releases cited below). These are the modulators in today's 100G and 200G-per-lane pluggable transceivers and co-packaged optics.
- **Competes with** the non-silicon options being adopted for 400 Gb/s per lane: thin-film lithium niobate (TFLN) chips, which HyperLight announced as available 400G-per-lane PICs in March 2026 ([Business Wire](https://www.businesswire.com/news/home/20260317190165/en)), and III-V-on-silicon modulators such as the OpenLight/Tower 400G/lane device on Tower's PH18DA platform ([Nasdaq press release](https://www.nasdaq.com/press-release/openlight-and-tower-semiconductor-demonstrate-400g-lane-modulators-built-silicon-0)). Both need extra materials and bonding steps on top of a silicon line; the Tower/OpenLight release itself says pure-silicon modulators cannot support 400G, which is the assumption this candidate challenges.

## Advantage
| Metric | Incumbent today | This innovation (as measured) | Conditions | Source |
|---|---|---|---|---|
| 3 dB EO bandwidth, foundry all-silicon MZM | 60 GHz (GlobalFoundries, 300 mm); 50 GHz (ST PIC100) | 94 GHz at -3 V; 104 GHz at -5 V | 2 mm device, O-band, de-embedded to RF probe plane, 40 Ω termination | [GF](https://opg.optica.org/abstract.cfm?URI=OFC-2026-W1A.2), [ST](https://blog.st.com/pic100), [primary](https://arxiv.org/abs/2611.35453) |
| Same design without stepped slab | 67 GHz (-3 V), 79 GHz (-5 V) | 78 GHz, 92 GHz | **Simulation**, matched termination, same doping | [primary](https://arxiv.org/abs/2611.35453) |
| Drive voltage Vπ at ~100 GHz, all-silicon | 54 V (equalised MZM, 110 GHz, Optica 2025); 77.4 V (124 µm slow-light MZM, 110 GHz, Sci. Adv. 2023) | 7.5 V | Values as tabulated in the primary paper's Table 1 | [primary](https://arxiv.org/abs/2611.35453), [Yue 2025](https://arxiv.org/abs/2410.09816), [Han 2023](https://doi.org/10.1126/sciadv.adi5339) |
| Within-wafer bandwidth spread | not published for the 110 GHz research devices above (not found) | σ = 1.6 GHz on mean 100.8 GHz (-5 V) | 300 mm wafer map | [primary](https://arxiv.org/abs/2611.35453) |
| Added process steps vs. standard silicon photonics flow | TFLN / III-V: wafer or die bonding of a second material | none claimed (reuses existing 70 nm and 150 nm etches) | Authors' statement | [primary](https://arxiv.org/abs/2611.35453) |
| Insertion loss (worse) | 2.45 dB (2.25 mm doping-engineered MZM, 59.5 GHz, 2026) | 4.5 dB | On-chip, 0 V | [primary, Table 1](https://arxiv.org/abs/2611.35453) |

The insertion-loss row is a disadvantage and is included deliberately: the stepped slab costs about 2 dB of optical power relative to comparable-length devices, according to the authors.

## Why it matters
400 Gb/s per lane with PAM4 (four-level signalling) needs about 200 GBaud, i.e. a Nyquist frequency near 100 GHz ([primary paper, introduction](https://arxiv.org/abs/2611.35453)). An IEEE task force, P802.3dv "400 Gb/s/Lane Signaling", exists for this rate ([IEEE](https://www.ieee802.org/3/dv/index.html)), and Tower/Coherent name 3.2 Tb/s transceivers as the target product ([Tower](https://towersemi.com/2026/03/23/03232026/)).

Buyers are transceiver and co-packaged-optics makers that already design on silicon photonics foundry processes. Their choice for the 400G generation is either to move the modulator to a second material (TFLN, III-V, electro-optic polymer), with a new supply chain and bonding yield, or to stay in silicon and make up the missing bandwidth with driver peaking and digital equalisation, which costs power and noise margin. A silicon MZM whose intrinsic bandwidth is already ~100 GHz narrows that gap without changing the wafer flow. The primary paper makes the same argument: a wider intrinsic bandwidth "reduces the degree of frequency compensation required from surrounding electrical and optoelectronic components". How many dB of equalisation or how many mW that saves in a real transmitter is **not** quantified in any source I found; it is an inference.

## Path to industry by ~2030
- **Current maturity (TRL estimate and why):** TRL 4-5. Devices were made on a 300 mm platform with wafer-level statistics, but characterised on a probe station with instrument-grade drive; no packaged transmitter, no driver co-integration, no reliability data.
- **What still has to be shown:**
  1. 400 Gb/s PAM4 itself. The authors state their setup "did not permit 400 Gbit/s PAM4 testing"; the best PAM4 result is 360 Gb/s below the soft-decision FEC threshold.
  2. Operation with a real differential SiGe or CMOS driver and realistic swing (the outer extinction ratio at 224 Gb/s was only 1.16 dB with single-ended drive).
  3. Link budget with the 4.5 dB insertion loss, or a lower-loss variant (authors propose a 1 mm device, simulated >120 GHz).
  4. Peer review, and reproduction on a second foundry's process, including wafer-to-wafer and lot-to-lot spread of the 500 nm step-to-rib distance, to which loss is sensitive below ~500 nm.
  5. Standard reliability qualification (not expected to differ from existing silicon modulators since materials are unchanged; this is my inference).
- **Who could industrialise it:** any silicon photonics foundry with at least two partial-etch depths (GlobalFoundries, Tower, TSMC, STMicroelectronics, AMF, imec's iSiPP line) or a fabless transceiver house doing a custom cell on such a process. Not tied to one company.
- **Fit with existing manufacturing:** this is the main argument. It is a layout and doping-recipe change within an existing 300 mm flow: same wafers, same etch depths, three existing implant levels, three-metal back end. No new material, tool or bonding step.
- **Rough timeline (my estimate):** 2027 second-source reproduction and driver co-design; 2028 PDK cell and transmitter prototypes; 2029-2030 qualification in 3.2T-class modules, in step with 400G/lane deployments. A layout-only change normally needs one or two mask iterations rather than a process development programme.

## Market check
| Searched for | Found | Purchasable today? | Link |
|---|---|---|---|
| "stepped-slab" silicon MZM / 100 GHz all-silicon MZM in a foundry PDK or MPW (imec, AMF, Tower, GlobalFoundries, ST) | Only the preprint itself and research papers. Published foundry cells are 50-60 GHz. | No product found | [GF OFC 2026](https://opg.optica.org/abstract.cfm?URI=OFC-2026-W1A.2), [ST PIC100](https://blog.st.com/pic100) |
| Zhangjiang Laboratory 300 mm platform as a commercial MPW/foundry service | Research publications only; no foundry offering found. The paper does not name the fab. | Not found (cannot exclude) | [primary](https://arxiv.org/abs/2611.35453) |
| Tower Semiconductor 400G/lane silicon MZM | Demonstration (420 Gb/s PAM4 eye) with Coherent in a "production-ready" SiPho process; release states no bandwidth, PDK or availability. The primary paper's Table 1 lists the corresponding OFC paper (Th4A.4) at ">67 GHz", Vπ ≈ 7 V, with a commercial SiGe driver. | Demonstrated, availability not stated. **Closest threat to the market rule** - see below. | [Tower PR](https://towersemi.com/2026/03/23/03232026/) |
| OpenLight / Tower 400G/lane modulator on PH18DA | III-V heterogeneous modulator, "immediately ready for customer prototyping" (2025). Different technology. | Yes, but not this innovation | [Nasdaq PR](https://www.nasdaq.com/press-release/openlight-and-tower-semiconductor-demonstrate-400g-lane-modulators-built-silicon-0) |
| HyperLight TFLN 400G-per-lane PICs, 110 GHz modulators | Announced as available, March 2026. Different material. | Yes, but not this innovation | [Business Wire](https://www.businesswire.com/news/home/20260317190165/en) |
| Other all-silicon ~100 GHz research devices | Slow-light MZM (Peking Univ., 2023), equalised MZM (Zhejiang Univ., 2025), 300 mm microring (Zhangjiang, 2025); imec/Ghent 212.5 GBaud PAM4 with a 1 mm silicon MZM at ECOC 2026 (as cited in the primary paper; **not verified**, paper not opened) | Research only | [Han](https://doi.org/10.1126/sciadv.adi5339), [Yue](https://arxiv.org/abs/2410.09816), [Hu](https://arxiv.org/abs/2509.01555) |

**Conclusion:** I found no purchasable device, PDK cell or MPW option implementing a stepped-slab junction-access silicon MZM, nor any all-silicon foundry MZM offered at ~100 GHz. The nearest things on the market are (a) 50-60 GHz silicon MZM PDK cells and (b) TFLN and III-V 400G modulators, which reach the bandwidth with a different material. The disclosure that matters: Tower and Coherent have shown 400 Gb/s per lane from a conventional silicon MZM (>67 GHz, per the primary paper's table) plus a commercial SiGe driver in a process they call production-ready. If that modulator turns out to be orderable, the *function* "silicon MZM for 400G/lane" is on the market and this candidate shrinks to a bandwidth-margin improvement (104 vs >67 GHz at similar Vπ) rather than an enabling one. I could not open the convergedigest article on that demo (HTTP 403) and did not find the OFC paper text.

## Known weaknesses
1. **Incremental, and the incumbent is closing the gap on its own.** 400G/lane has already been demonstrated with a ~67 GHz silicon MZM and driver peaking (Tower/Coherent). The benefit of 104 GHz over that is margin and lower equalisation, which no source quantifies in dB or mW.
2. **Preprint only, single group, single wafer shown.** Submitted 26 Nov 2026, not peer reviewed; the fab is unnamed.
3. **Headline bandwidth includes termination peaking.** With matched termination the simulated figures are 78 / 92 GHz; the stepped slab alone contributes roughly +11 to +13 GHz in simulation. No measured side-by-side with a uniform-slab control on the same wafer is reported in the main text.
4. **Higher insertion loss:** 4.5 dB versus ~2-2.5 dB for comparable silicon MZMs, attributed by the authors to the stepped slab. This costs laser power, the scarce resource in co-packaged optics.
5. **400 Gb/s PAM4 not demonstrated**; PAM4 result is 360 Gb/s at soft-decision FEC, using an optical amplifier and 30-tap equaliser. The 104 GHz figure needs -5 V bias.
6. **Standards dependence of the market.** The device needs no standard, but its main market follows IEEE P802.3dv and the 3.2T module generation; if 400G/lane slips, so does demand.
7. **Strong alternatives already shipping** (TFLN, III-V on silicon) with much lower Vπ (HyperLight quotes 1.4 V at >110 GHz for a packaged TFLN modulator, [Business Wire 2025](https://businesswire.com/news/home/20250325461709/en/HyperLight-Launches-110GHz-Intensity-Modulator-with-Record-low-V-Leveraging-Its-TFLN-Chiplet-Platform)); silicon wins only on cost, integration and supply chain, not on raw performance.
8. **Little to protect.** A geometry change within a standard flow is easy for every foundry to copy; good for industry adoption, weak for any single adopter's advantage.

## Candidates considered and dropped
| Candidate | Reason dropped | Link |
|---|---|---|
| Thin-film lithium tantalate (LTOI) modulators | A Luxtelligence page advertises scheduled MPW runs with an `ltoi300` PDK on its "LT-PRO" platform - fails market rule (page on a non-primary domain, so not fully verified, but too risky) | <https://luxtelligence.backtik.ch/?p=303> |
| Erbium-implanted silicon nitride waveguide amplifiers / lasers (EPFL) | EPFL states spin-off EDWATEC "can now offer" rare-earth-doped PIC amplifiers and lasers - fails market rule as written | <https://actu.epfl.ch/news/miniaturizing-a-laser-on-a-photonic-chip-5> |
| GaAs nano-ridge lasers grown monolithically on 300 mm silicon (imec, Nature 2025) | Not on market, but emits ~1020 nm, operation only shown to 55 °C, and imec itself calls it the longer-term route - 2030 not believable | <https://doi.org/10.1038/s41586-024-08364-2> |
| Non-volatile trimming by over-driving existing undercut heaters (Zhejiang Univ., 2025) | No extra process and not on market (good reserve candidate), but single group, shown on 15 MZIs only, and saves just a few mW per element since undercut heaters are already efficient | <https://arxiv.org/abs/2506.18633> |
| Ge-implant wafer-scale ring trimming (Intel, 300 mm, ±32 pm) | Oldest allowed vintage (arXiv Mar 2022) with no visible adoption since; needs an added Ge implant; rings still need live thermal locking | <https://arxiv.org/abs/2203.03503> |
| Sb2Se3 / phase-change non-volatile phase shifters in foundry back end | No PDK offering found, but new chalcogenide material in the fab and retention/endurance open - weaker 2030 path | <https://doi.org/10.1038/s41467-024-47206-7> |
| Slow-light all-silicon MZM, 110 GHz in 124 µm (Peking Univ., 2023) | ~8 nm optical passband and Vπ of 77 V (per primary paper's table); the stepped-slab device is the more manufacturable route to the same goal | <https://doi.org/10.1126/sciadv.adi5339> |
| Equalised all-silicon MZM, 110 GHz (Zhejiang Univ., Optica 2025) | Bandwidth bought by suppressing low-frequency response: Vπ = 54 V | <https://arxiv.org/abs/2410.09816> |
| 400 Gb/s microring modulator on 300 mm (Zhangjiang, 2025) | Strong reserve candidate; dropped because resonant devices add wavelength-locking overhead and 400 Gb/s needed PAM6 | <https://arxiv.org/abs/2509.01555> |
