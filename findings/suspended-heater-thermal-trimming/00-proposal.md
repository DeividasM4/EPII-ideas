# In-situ permanent phase trimming of silicon photonic circuits by over-driving existing suspended heaters

- **Slug:** `suspended-heater-thermal-trimming`
- **Lane:** Integrated photonics (tuning / trimming)
- **Primary paper:** T. Xue, H. Wahn, A. Stalmashonak, J. K. S. Poon, W. D. Sacher (Max Planck Institute of Microstructure Physics, Halle; University of Toronto), "In situ thermal trimming of waveguides in a standard active silicon photonics platform", Optics Express 33, 43542-43560 (2025). <https://doi.org/10.1364/OE.570940>, open text <https://arxiv.org/abs/2506.13578>. I read the arXiv v1 full text, not the journal version.
- **Supporting sources:**
  - Same group with foundry co-authors (Advanced Micro Foundry, Singapore): H. Chen et al., "Thermally induced refractive index trimming of visible-light silicon nitride waveguides using suspended heaters", Optics Express 33, 48925-48944 (2025). <https://doi.org/10.1364/OE.567610>, <https://arxiv.org/abs/2504.21262> (arXiv v1 read in full).
  - Independent group (Zhejiang University), **preprint, not peer reviewed as far as I could find**: Y. Wu et al., "Lossless, non-volatile post-fabrication trimming of PICs via on-chip high-temperature annealing of undercut waveguides", <https://arxiv.org/abs/2506.18633> (v2 read in full; supplement not read).
  - Incumbent trimming method (Intel): H. Jayatilleka et al., "Post-fabrication trimming of silicon photonic ring resonators at wafer-scale", J. Lightwave Technol. 2021, <https://arxiv.org/abs/2203.03503>.
  - Laser-trimming comparison (MIT): C. Luan et al., <https://arxiv.org/abs/2508.11146> (abstract page only).

## One-sentence claim
The suspended (substrate-undercut) thermo-optic heaters that foundries already offer can be driven at 30-40 mW instead of their normal ~2-3 mW to permanently shift the waveguide effective index (measured: up to -5.2e-3 in silicon nitride and -7.9e-4 in silicon at 1550 nm), which sets an interferometer's bias point to within 0.013 rad and removes a static bias power that was 2.3 mW (heater) or 4.6 mW (PIN) on the same device, with no added mask, implant, material or external tool.

## What it is
Nanometre-scale variations in waveguide width and thickness give every interferometer or resonator on a photonic chip a random phase error. Today that error is cancelled by a *thermo-optic phase shifter*: a resistive heater (usually titanium nitride, TiN) above the waveguide that is kept powered for the life of the product. *Trimming* means correcting the error once, permanently, after fabrication, so that no holding power is needed.

Many foundry processes include a *suspended* or *undercut* heater: trenches are etched beside the waveguide and the silicon substrate beneath is removed, so the heater and waveguide sit on a thermally isolated oxide bridge. This is done to make the phase shifter efficient (the primary paper measures 1.7 mW per π phase shift). The innovation is the observation that the same thermal isolation lets the waveguide reach 300-400 °C at only 30-40 mW, with the TiN heater just 5 °C hotter than the waveguide (simulation), so the heater survives. Without the undercut, the same waveguide temperature would need about 700 mW and the heater would be 146 °C hotter than the waveguide (authors' simulation, <https://arxiv.org/abs/2506.13578>, section 2).

At those temperatures the effective refractive index of the waveguide changes permanently. The authors' hypothesis, supported by infrared spectroscopy of annealed films and by the fact that silicon-core and nitride-core waveguides trim in the same direction, is that hydrogen leaves Si-OH bonds in the plasma-deposited (PECVD) oxide cladding, lowering its index (<https://arxiv.org/abs/2506.13578>, section 4; <https://arxiv.org/abs/2504.21262>, section 4). The heater therefore has two regimes: below about 5 mW it is an ordinary reversible phase shifter (index change below 4e-6 after 181 minutes at 3.2 mW); at 30-40 mW it is a trimming tool.

What was measured (primary paper, devices from a CMC Microsystems / AMF multi-project 200 mm wafer run):
- Silicon nitride waveguides, 1550 nm: 2π of permanent phase in 111 s at 40 mW, or 239 min at 30 mW; index change saturating near -5.18e-3 after 5245 min at 40 mW.
- Silicon waveguides: -3.3e-4 after 800 min at 27.6 mW; maximum reported -7.9e-4 at "moderate" power.
- A Mach-Zehnder switch trimmed to a target bias within 0.013 rad, then operated as a carrier-injection switch at 10 MHz with no bias signal and more than 20 dB extinction; re-measured after 91-92 days.
- Drift after trimming: below 0.13 rad over 23 days in air and 29 days in vacuum at room temperature.
- Above 55 mW (about 510 °C) the nitride core itself changes and the sign reverses (up to about +0.02), so nitride waveguides can be trimmed in both directions.

The Zhejiang preprint reports the same procedure on silicon waveguides in AMF undercut heaters at much higher temperature (simulated above 1000 K): index change up to -0.0173 (4.43π in a 230 µm section), total output power constant within ±0.15 dB, 15 interferometers on one wafer set to bar, cross or quadrature states, one device stable within ±0.7 % over 218 days in dry storage (<https://arxiv.org/abs/2506.18633>). Its explanation (a lattice expansion of the silicon core seen by electron microscopy) differs from the Max Planck one and I do not rely on it; see weaknesses.

## What it replaces or complements
1. **Always-on thermal bias** of Mach-Zehnder switches, modulators, filters and interferometer meshes. This is the default in every silicon photonics platform; the phase shifters are standard cells in foundry kits such as AMF's. Trimming complements it: the heater stays, but its static setpoint goes to near zero.
2. **Other trimming methods that need extra process or tools:**
   - Germanium implantation plus a tungsten heater (Intel; 300 mm wafer-scale, ±32 pm; needs an implant step and 350-550 mW anneal power; <https://arxiv.org/abs/2203.03503>). Patented: Intel US 11,175,451 (<https://patents.google.com/patent/US11175451>).
   - Boron implantation defects annealed by a heater (McMaster, US 11,808,978, <https://patents.google.com/patent/US11808978>).
   - Dopant diffusion from a doped heater (Ranovus, US 9,946,027, <https://patents.google.com/patent/US9946027>).
   - External laser trimming (MIT, <https://arxiv.org/abs/2508.11146>; Glasgow, <https://opg.optica.org/oe/fulltext.cfm?uri=oe-28-8-11156&id=429629>), which needs an optical tool and line of sight, so not after packaging.
   - Phase-change materials such as Sb2Se3, which add a non-standard material.

## Advantage
| Metric | Incumbent today | This innovation (as measured) | Conditions | Source |
|---|---|---|---|---|
| Static power to hold one MZI at its bias point | 2.3 mW (suspended heater) or 4.6 mW (PIN injection) for the same device before trimming | ~0 (bias within 0.013 rad of target, switch run with no bias signal) | One device, SiN arm, 1550 nm, AMF MPW | <https://arxiv.org/abs/2506.13578> sec. 3 |
| Static bias power across a wafer | 0.29-2.32 mW per switch | 0.10-0.16 mW per switch | 5 dies from one 200 mm wafer, 561 nm, SiN | <https://arxiv.org/abs/2504.21262> sec. 3.2 |
| Added process steps / tools | Ge implant + W heater (Intel); external laser (MIT) | None: standard MPW run, electrical probes only | - | <https://arxiv.org/abs/2506.13578>; <https://arxiv.org/abs/2203.03503> |
| Electrical power needed during trimming | 350-550 mW per heater (Ge-implant method, non-undercut) | 30-40 mW; 700-950 mW would be needed without undercut (simulated) | - | <https://arxiv.org/abs/2203.03503>; <https://arxiv.org/abs/2506.13578>; <https://arxiv.org/abs/2504.21262> |
| Excess optical loss from the trimmable section | about 0.3 dB equivalent from the Ge section (ring Q reduction) | Insertion loss unchanged or slightly lower: 6.3→6.1, 6.0→6.0, 6.4→6.1, 4.0→3.5, 6.3→6.3 dB; Zhejiang: ±0.15 dB | 5 MZIs at 561 nm; Si MZI at 1550 nm (preprint) | <https://arxiv.org/abs/2203.03503>; <https://arxiv.org/abs/2504.21262>; <https://arxiv.org/abs/2506.18633> |
| Trim range | Full free spectral range for rings (Intel) | SiN: >2π, saturating at -5.18e-3; Si: -7.9e-4 at ≤40 mW; Si: -0.0173 (4.43π) at much higher drive (preprint) | 1550 nm | as above |
| Retention at room temperature | not compared | <0.13 rad over 23-29 days; 91-92 days (one device); 97 days (11 dies, relaxation ≤41°, near measurement error); 218 days (one device, preprint) | storage, not operation | as above |
| Works on packaged dies | Laser methods: no | Yes in principle (electrical only); **not demonstrated on a packaged part** | - | inference from <https://arxiv.org/abs/2506.13578> |

Wafer-to-wafer evidence: in the visible-light paper, dies from two wafers were trimmed; within a wafer the phase change at 40 mW was -2705° to -2420°, and the difference between wafers was larger than within a wafer (<https://arxiv.org/abs/2504.21262>, sec. 3.3). This means a closed-loop trim (measure, pulse, re-measure) is required rather than a fixed recipe.

## Why it matters
- **Large interferometer meshes and switch fabrics** (optical switches, photonic computing and quantum processors, optical phased arrays): static power scales with the number of phase shifters. With the measured pre-trim range of 0.29-2.32 mW per switch, a 1000-element circuit carries of order 1 W of bias heat that trimming would remove (my arithmetic from the measured range, not a measured system result). Fewer always-on heaters also means less thermal crosstalk and fewer DAC channels held at a setpoint.
- **Carrier-injection switches and modulators**: the primary paper shows a trimmed switch running with zero bias, removing 4.6 mW of injection bias and its free-carrier loss.
- **Visible-light circuits** (displays, neural probes, ion-trap and atom control), where phase errors are about three times larger than at telecom wavelengths for the same dimensional error.
- **Foundries and test houses**: trimming at wafer-sort with the existing probe card turns it into a yield and binning step. A foundry can offer it as a design-kit recipe without changing the process.
- For ring resonators the Intel group states that correcting fabrication error by heaters consumes "a significant portion of the system's power budget" (<https://arxiv.org/abs/2203.03503>), but **no ring trimming by this method has been published**; see weaknesses.

## Path to industry by ~2030
- **Current maturity (TRL estimate and why):** TRL 3-4. Demonstrated on foundry-fabricated devices from standard multi-project runs, on dies from two wafers, by two independent groups; no automated wafer-level run, no reliability qualification, no product circuit.
- **What still has to be shown:** (1) retention under operating conditions (85-125 °C, damp heat, thermal cycling), not only room-temperature storage; (2) that the trimmed heater can afterwards be used as a normal phase shifter for years without further drift; (3) ring-resonator trimming with picometre-level accuracy; (4) lot-to-lot repeatability of the cladding chemistry, which the authors flag as unknown; (5) an automated closed-loop wafer-sort flow with acceptable time per device (111 s for 2π at 40 mW is too slow for millions of devices unless pulsed at higher power or run in parallel); (6) behaviour after packaging (underfill, hermeticity, moisture uptake of the released bridge).
- **Who could industrialise it:** any foundry already offering undercut heaters; AMF is the obvious first (its staff co-authored the visible-light paper and both groups used its process). Fabless users with large meshes could adopt it unilaterally since it needs only electrical access.
- **Fit with existing manufacturing:** no process change. It needs a design-kit cell rated for the trim current, a characterised recipe per process, and test-program time.
- **Rough timeline:** 2026-27 reliability and ring results from the research groups; 2027-28 foundry characterisation and a kit recipe; 2028-30 use in switch, sensing or computing products. This is my estimate; no foundry roadmap mentioning it was found.

## Market check
| Searched for | Found | Purchasable today? | Link |
|---|---|---|---|
| Foundry "post-fabrication trimming" service or PDK option (AMF, CORNERSTONE, GlobalFoundries, Tower, imec) | Only papers and patents; no service or kit option | No (none found) | search results only |
| Patents on permanent trimming with suspended / undercut / thermally isolated heaters | None found for this mechanism. Found adjacent patents that rely on implantation or dopant diffusion: Intel US 11,175,451 (implant-amorphised silicon recrystallised by a heater; description read, **claims not read**), McMaster US 11,808,978, Ranovus US 9,946,027 (description read, claims not read) | Not products | <https://patents.google.com/patent/US11175451>, <https://patents.google.com/patent/US11808978>, <https://patents.google.com/patent/US9946027> |
| Earlier heater-only cladding-anneal trimming | Optics Express 24, 5996 (2016): in-situ heaters gave a "semi-permanent" shift of about -1.7 nm in ring filters with low-temperature PECVD oxide (abstract via PubMed only; full text not opened) | Not a product | <https://pubmed.ncbi.nlm.nih.gov/27136793/> |
| 2026 follow-ups, ring trimming or wafer-scale automation with suspended heaters | None found | - | search results only |
| Suspended / undercut thermo-optic phase shifters themselves | Standard in AMF multi-project runs used by both groups | **Yes, the hardware is purchasable**; the trimming procedure is not offered | <https://arxiv.org/abs/2506.13578>, <https://arxiv.org/abs/2506.18633> |

**Conclusion:** No foundry, startup or test house was found selling trimmed circuits or a trimming recipe based on this effect, and no patent on it was found (my patent search used a general web search engine, not a structured patent database query, so it is weaker than a professional search). Two disclosures: (a) the enabling hardware is an existing catalogue cell, so a customer could in principle already apply the method to chips they buy; what is not on the market is a characterised, supported process or any product using it; (b) Intel and Ranovus, who ship or have developed ring-based transceivers, hold patents on *other* heater-based trimming routes, and I cannot tell whether their products use those. Nearest thing on the market: always-on thermal tuning, which is in every platform.

## Known weaknesses
1. **Retention at operating temperature is extrapolated, and the extrapolation is unfavourable above about 125 °C.** The authors' own model predicts phase drift of -0.01 to -0.19 rad over 1-5 years at 100 °C, but -0.31 to -3.27 rad at 150 °C (<https://arxiv.org/abs/2506.13578>, sec. 5). All measured retention is at room temperature. A product in a hot co-packaged module would need margin or a hardening pre-anneal, neither demonstrated.
2. **The heater is still needed for many uses.** Ring resonators must track temperature and laser wavelength, so trimming removes only the static part of the tuning power. No ring has been trimmed with this method.
3. **Small effect in silicon at moderate temperature.** -7.9e-4 is about seven times less than in nitride; a full 2π in a silicon waveguide at ≤40 mW was not shown. The large silicon numbers come from the Zhejiang preprint at simulated temperatures above 1000 K, close to heater and bridge failure, and from a single un-reviewed source.
4. **Mechanism not settled.** Max Planck attributes it to hydrogen loss from PECVD oxide; Zhejiang to silicon lattice expansion (their quoted lattice-spacing change of about 4 % is implausibly large for crystalline silicon and I treat it as unverified). If the cladding explanation is right, the effect depends on each foundry's oxide recipe and may be weak with high-temperature or low-hydrogen oxides.
5. **Slow and mostly one-directional.** Minutes per device at 30-40 mW; for silicon cores only negative index change, so interferometers need a trimmable section in each arm, and rings can only be blue-shifted.
6. **Mechanical side effects.** Trimmed bridges bow toward the substrate (profilometry in the primary paper); effect on long-term reliability, and on neighbouring devices, is unknown. Undercut structures also cost area and are not offered in every process.
7. **Statistics are thin.** Tens of devices, two wafers, one foundry, no automated run. The primary and first supporting paper are from the same group.
8. **Related prior art from 2016** shows cladding-anneal trimming by in-situ heaters was known in principle; the novelty here is that suspension makes it work at 30-40 mW in an unmodified foundry process. A critic may judge this incremental.
9. **The flip side of the effect is a reliability warning**: ordinary suspended phase shifters may themselves age in hot modules. That is useful to industry but is not a product.

## Candidates considered and dropped
| Candidate | Reason dropped | Link |
|---|---|---|
| Ge-implant + heater wafer-scale ring trimming (Intel) | 2021 result by an incumbent with a granted patent (US 11,175,451); same "already inside the incumbent" risk that sank the previous candidate; needs an extra implant | <https://arxiv.org/abs/2203.03503> |
| Zhejiang high-temperature undercut-waveguide trimming as the primary result | Single-group preprint, no journal version found, questionable mechanism; kept only as supporting evidence | <https://arxiv.org/abs/2506.18633> |
| Sb2Se3 / Sb2S3 phase-change phase shifters in foundry back end | New material in the line; endurance and contrast fade reported (8 dB falling to 1 dB in one report); 2030 foundry adoption doubtful | <https://www.nature.com/articles/s41467-024-47206-7>, <https://arxiv.org/abs/2506.18592> |
| Erbium-implanted silicon nitride amplifiers and lasers (EPFL) | Spin-off EDWATEC is listed as a supplier of waveguide amplifiers and an X-FAB foundry route is planned; could not confirm it is not orderable, so fails a strict market check | <https://www.rp-photonics.com/bg/profiles/edwatec.html>, <https://cordis.europa.eu/project/id/101113302> |
| Micro-transfer-printed thin-film lithium niobate modulators on 200 mm silicon photonics (imec) | Competes with discrete TFLN (on sale) and with all-silicon 400G modulators that already meet the need; primary result is a 2026 preprint | <https://arxiv.org/abs/2605.28971> |
| Monolithic GaAs nano-ridge lasers on 300 mm silicon (imec) | Emits near 1020 nm, not the 1310 nm data-centre band; reliability open; single group | <https://www.imec-int.com/en/press/first-full-wafer-scale-fabrication-electrically-pumped-gaas-based-nano-ridge-lasers-300-mm> |
| Wafer-level sealed silicon photonic MEMS phase shifters (EPFL and partners) | Needs a post-process release and sealing module and long reliability qualification; 2030 path weaker | <https://doi.org/10.1038/s41378-023-00498-z> |
| Laser trimming of microdisk transmitters (MIT) | External laser tool; belongs partly to the laser-processing lane; 33 % tuning-energy saving only | <https://arxiv.org/abs/2508.11146> |
