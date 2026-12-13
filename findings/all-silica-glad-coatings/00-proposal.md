# All-silica nanostructured (glancing-angle-deposited) coatings for high-power UV laser optics

- **Slug:** `all-silica-glad-coatings`
- **Lane:** Optics and beam shaping for laser systems (coatings)
- **Primary paper:** L. Ramalis, R. Buzelis, G. Dolmantaitė, T. Tolenis, "Near fundamental nanosecond laser damage resistance of nanostructured all-silica mirrors at 355 nm by local laser irradiation", *Results in Optics* 14, 100616 (Feb 2024), <https://doi.org/10.1016/j.rio.2024.100616>. **Access note:** the publisher page returned HTTP 403 to me; I read only the abstract as indexed (DOAJ record <https://doaj.org/article/18a2a67e984e4f399aa946933f11929a>, via search) and the Crossref metadata. Full text **not verified**.
- **Supporting sources:**
  - Tolenis et al., "Next generation highly resistant mirrors featuring all-silica layers", *Sci. Rep.* 7, 10898 (2017), <https://doi.org/10.1038/s41598-017-11275-0> (open access, read in full; pre-2022 foundational work and the only source with a side-by-side incumbent comparison).
  - Mireles, MacNally, Smith, Rigatti (LLE Rochester), "Defect passivation in nanostructured silica for stable birefringence in polarization optics", *Appl. Opt.* 65(5), A99 (published Nov 2025), <https://doi.org/10.1364/AO.573934> (abstract read).
  - Astrauskyte, Grineviciute (FTMC Vilnius), "Stabilization of All-Silica Waveplates via Atomic Layer Deposition", Optica Laser Congress 2025, JTu2A.15, <https://doi.org/10.1364/assl.2025.jtu2a.15> (abstract only, via Crossref).
  - Bertet et al. (CEA / INSP / LLE authors), "All-alumina quarter-wave plate coatings fabricated by glancing angle deposition using serial bideposition", *Appl. Surf. Sci.* 710, 163957 (2025), <https://doi.org/10.1016/j.apsusc.2025.163957>; conference version <https://doi.org/10.1364/oic.2025.me.4> (metadata and conference abstract only).
  - "Performance and stability evaluation of LaF3 thin-film waveplates for high-power 266 nm laser applications", *Nanoscale* (2026), <https://pubs.rsc.org/en/Content/ArticleLanding/2026/NR/D5NR04985G> (page returned 403; known to me only from a search-result excerpt; **not verified**).
  - MacNally et al. (LLE), "Glancing-angle-deposited silica films for ultraviolet wave plates", *Appl. Opt.* 59, A155 (2020), <https://doi.org/10.1364/AO.59.00A155>; long version in LLE Review 160, <https://www.lle.rochester.edu/media/publications/lle_review/documents/v160/160_12_MacNally.pdf> (PDF returned 403; numbers quoted below come from a search-result excerpt of it).
  - SPIE Laser Damage 2022: "Laser conditioning effect for all-silica mirrors", <https://doi.org/10.1117/12.2641172>; "Environmental dependencies on the LIDT of all-silica GLAD mirrors", <https://doi.org/10.1117/12.2642745> (abstracts known only from search excerpts; **not verified**).
  - FTMC technology offer "True zero-order waveplates based on all-silica thin films", <https://ftmc.lt/true-zero-order-waveplates-based-on-all-silica-thin-films/> (read).
  - ELI Beamlines, ELIAS large-optics coating laboratory announcement (c. Oct 2024), <https://www.eli-beams.eu/news-and-events/media-news-and-events/elias-a-unique-laboratory-for-large-coating-begins-operation-at-eli-beamlines/> (read).

## One-sentence claim
Interference coatings built from a single material, fused silica, by alternating dense and nano-porous layers survive roughly 4x the single-shot ultraviolet fluence of today's best hafnia/silica mirrors (>65 J/cm² versus 16.7 J/cm² at 355 nm, 4.8 ns, same test bench), and about 200 J/cm² after local laser conditioning according to the 2024 abstract, using an ordinary electron-beam evaporator with a tilting substrate holder.

## What it is
A laser mirror or anti-reflection coating is a stack of thin layers with alternating high and low refractive index. Today the high-index layer for the ultraviolet (UV) is a metal oxide, usually hafnia (HfO2). That layer is the weak link: its absorption edge sits close to 355 nm, so it is where laser damage starts.

*Glancing angle deposition* (GLAD) is evaporation onto a substrate tilted so steeply (about 70° from normal) that the arriving vapour shadows itself and grows as separated nano-columns instead of a dense film. The result is porous silica with a lower refractive index (about 1.23 at 355 nm) than dense silica (about 1.47). Alternating dense (0° tilt) and porous (70° tilt) silica layers therefore gives an interference stack made only of silica, the most laser-resistant coating material available. The 2017 demonstration used 50 layers, 3.4 µm total, deposited by e-beam evaporation at 3 Å/s with no chamber heating, and capped the stack with a dense layer for mechanical robustness (<https://doi.org/10.1038/s41598-017-11275-0>).

If the substrate is *not* rotated, the tilted columns make the layer *form-birefringent* (different index for two polarisations because of the shape of the structure, not the material). A few such layers act as a true zero-order waveplate that is simply a coating, and can be put on a window, a mirror or a nonlinear crystal instead of adding a separate quartz plate (<https://ftmc.lt/true-zero-order-waveplates-based-on-all-silica-thin-films/>).

*LIDT* = laser-induced damage threshold, the fluence (J/cm²) at which the optic is damaged. *1-on-1* means one pulse per test site; *S-on-1* means S pulses per site, which is closer to real use.

The 2024 primary paper adds a post-process: the finished mirror is locally irradiated with a pulsed laser (laser conditioning), after which, per the abstract, the mirrors "exceeded the optical resistivity of fused silica substrate and reached 200 J/cm²" in the ns regime at 355 nm (<https://doi.org/10.1016/j.rio.2024.100616>; abstract only).

## What it replaces or complements
- **Replaces:** hafnia/silica (and alumina/silica) UV mirror and polariser coatings made by ion-beam sputtering (IBS) or e-beam evaporation, sold by essentially every laser-optics coater (e.g. Laseroptik, Edmund Optics, Coherent, Laser Components: <https://lasercomponents.com/uk/company/our-production-sites/laser-optics>, <https://www.edmundoptics.com/capabilities/laser-optics/>). These are the optics inside and after the third-harmonic (355/343 nm) stage of industrial ns and ps lasers used for micromachining, and in large fusion-class lasers.
- **Complements / replaces:** separate crystalline-quartz waveplates. A catalogue 355 nm zero-order quartz waveplate is an air-spaced two-plate assembly with a 35 mm clear aperture (<https://www.edmundoptics.com/p/508mm-dia-355nm-4-quartz-waveplate-zero-order/51288/>); the coating version removes a component and two surfaces and is not limited by crystal size.

## Advantage
| Metric | Incumbent today | This innovation (as measured) | Conditions | Source |
|---|---|---|---|---|
| Mirror LIDT, 1-on-1 | 16.7 J/cm² (IBS HfO2/SiO2, 22 layers, annealed) | No damage up to 65 J/cm² (bench maximum) | 355 nm, 4.8 ns, 0°, same bench, ISO 21254 | <https://doi.org/10.1038/s41598-017-11275-0> |
| Mirror intrinsic LIDT | 100% damage probability at 32 J/cm² | Damage probability ≤ ~20% up to 65 J/cm² | as above, from damage-probability curves | same |
| Mirror LIDT after local laser conditioning | n/a | ~200 J/cm², stated to exceed the fused-silica substrate | 355 nm, ns; details not verified (abstract only) | <https://doi.org/10.1016/j.rio.2024.100616> |
| **Mirror LIDT, 1000-on-1 (worse)** | 6.0 J/cm² | 4.6 J/cm² (limited by nodular defects, 55/mm² vs 15/mm²) | 355 nm, 4.8 ns, 100 Hz, unconditioned 2017 sample | <https://doi.org/10.1038/s41598-017-11275-0> |
| **Peak reflectivity (worse)** | ~99.5%, 74 nm bandwidth | ~98.6%, 28 nm bandwidth | 355 nm, 8° | same |
| **Scatter (worse)** | 0.072% total integrated scatter | 0.72% | 355 nm | same |
| Waveplate coating LIDT | Quartz zero-order: >10 J/cm² quoted at 1064 nm, 10 ns (no 355 nm rating published) | 40 J/cm² "potential" (FTMC); 12.5 J/cm² 1-on-1 and 36.3 J/cm² N-on-1 (LLE multilayer quarter-wave) | 355 / 351 nm, ns. Not the same bench as the incumbent, so not a like-for-like comparison | <https://ftmc.lt/true-zero-order-waveplates-based-on-all-silica-thin-films/>; LLE Review 160 (excerpt, not verified); <https://www.edmundoptics.com/p/508mm-dia-355nm-4-quartz-waveplate-zero-order/51288/> |
| Anti-reflection reference point | 6.1 J/cm² 1-on-1 for a hafnia-silica-mixture AR at 355 nm (2024 study) | >15 J/cm² claimed for all-silica AR (2017 conference abstract, not verified) | different benches | <https://doi.org/10.1117/12.3033007> (excerpt); search excerpt of NANOP 2017 abstract |

Rows in bold are where the innovation is currently worse; they are kept in the table deliberately.

## Why it matters
- UV harmonic optics are the lifetime-limiting consumables of industrial UV lasers; a coating whose intrinsic damage limit is that of silica itself lets a designer either run a smaller beam (smaller, cheaper optics and crystals) or keep the beam size and gain margin. This is my inference from the LIDT numbers, not a measured lifetime result.
- Buyers: makers of 355/343/266 nm industrial lasers and of harmonic-generation modules; coating houses that supply them; large-facility lasers (the Rochester LLE and CEA groups are developing GLAD waveplates for their own 351 nm beamlines: <https://doi.org/10.1364/AO.59.00A155>, <https://doi.org/10.1016/j.apsusc.2025.163957>).
- A waveplate that is a coating can be applied "on any surface: nonlinear crystals, mirrors, glasses" (FTMC's own claim, <https://ftmc.lt/true-zero-order-waveplates-based-on-all-silica-thin-films/>), which removes a mount, two surfaces and an alignment step from a harmonic module.

## Path to industry by ~2030
- **Current maturity (TRL estimate and why):** TRL 4. Components made and damage-tested in the laboratory by at least three independent groups (FTMC Vilnius, LLE Rochester, CEA/INSP France); FTMC lists its waveplates as "under development / laboratory tested" and is seeking partners. No lifetime data in a working laser that I could find.
- **What still has to be shown:**
  1. Multi-shot (S-on-1, 10^6+ pulses) LIDT advantage over IBS hafnia/silica, not only single-shot. The only published side-by-side multi-shot number is unfavourable (4.6 vs 6.0 J/cm²).
  2. Humidity and ageing stability. Porous silica adsorbs water and its index/retardance drifts; this is being worked on right now with three different fixes: atomic-layer-deposition sealing (<https://doi.org/10.1364/assl.2025.jtu2a.15>), HMDS vapour passivation of silanol groups (<https://doi.org/10.1364/AO.573934>), and switching the material to alumina or LaF3 (<https://doi.org/10.1016/j.apsusc.2025.163957>; Nanoscale 2026, not verified).
  3. Scatter and reflectivity closer to IBS levels (currently ~10x the scatter).
  4. Whether laser conditioning can be applied over a full aperture at acceptable cost.
  5. Behaviour at high repetition rate / high average power and under UV-induced contamination, which a porous surface may worsen. No data found.
- **Who could industrialise it:** any e-beam coating house (the process is e-beam evaporation of SiO2 plus a motorised tilt/rotation holder). The 2017 work was done on a commercial Sidrabe coater. ELI Beamlines' ELIAS lab (operational c. Oct 2024) was specified so that it "allows for the development of advanced nanostructured layers known as GLAD" on optics up to 500 mm, with stated intent of "collaboration with industry and commercialization activities" (<https://www.eli-beams.eu/news-and-events/media-news-and-events/elias-a-unique-laboratory-for-large-coating-begins-operation-at-eli-beamlines/>).
- **Fit with existing manufacturing:** good. No lithography, no new material, no heating; one source material. The costs are a tilt stage, low throughput (a tilted substrate fills the chamber poorly; my inference) and, for the 2024 result, an added laser-conditioning step.
- **Rough timeline:** 2026-27 sealed/passivated coatings with published humidity and S-on-1 data; 2027-28 pilot runs at a coating house and trials inside a UV harmonic module; 2029-30 catalogue or custom offering for waveplate coatings and high-fluence UV mirrors. The waveplate coating is likely to reach market first because scatter and reflectivity matter less in transmission (my judgement).

## Market check
| Searched for | Found | Purchasable today? | Link |
|---|---|---|---|
| "all-silica" / "sculptured thin film" / GLAD coating, waveplate, mirror, product, company | Only papers (FTMC, LLE, CEA) and one patent; no vendor page | No | <https://doi.org/10.1364/AO.59.00A155> |
| FTMC spin-off / commercial nanostructured waveplates | FTMC technology offer: stage "under development / laboratory tested", IP "in-house know-how", seeking industrial partners | No (licence/partner offer, not a product) | <https://ftmc.lt/true-zero-order-waveplates-based-on-all-silica-thin-films/> |
| "glancing angle deposition" coating service, high-LIDT laser optics vendors | Edmund Optics, Laser Components, Coherent list e-beam, IAD and IBS processes; none lists GLAD | No | <https://lasercomponents.com/uk/company/our-production-sites/laser-optics>, <https://www.edmundoptics.com/capabilities/laser-optics/> |
| GLAD at ELI Beamlines (where Tolenis now works) | ELIAS chamber "allows for the development" of GLAD layers; no service terms, no product | No (disclosed: a facility that could become a pilot service) | <https://www.eli-beams.eu/news-and-events/media-news-and-events/elias-a-unique-laboratory-for-large-coating-begins-operation-at-eli-beamlines/> |
| Nearest purchasable all-silica nanostructure: plasma-etched / self-organised silica AR structures at 355 nm | Fraunhofer IOF "AR-plas2" research paper (2025); LIDT below bare substrate (4.4 vs 6.5 J/cm² 1-on-1). A different process, AR only | Not checked whether AR-plas2 is sold for laser optics | <https://doi.org/10.3390/coatings15050556> |

**Conclusion:** I found no company, catalogue item or paid coating service offering GLAD all-silica mirrors, polarisers or waveplate coatings. The originating institute advertises the waveplates as laboratory-stage and is looking for partners. The nearest things on the market are (a) conventional hafnia/silica IBS coatings, (b) crystalline-quartz waveplates, and (c) porous single-layer silica AR treatments (sol-gel and etched random nanostructures), which I am treating as a different product because they provide anti-reflection only and cannot make a mirror, polariser or waveplate. **Gaps in my check:** I did not search Chinese or Japanese vendor catalogues, I did not contact any vendor, and oblique-deposited inorganic waveplates for projector optics have been published by Japanese industry authors (seen in search results, not investigated); a critic should probe that.

## Known weaknesses
1. **Multi-shot damage is not yet better.** In the only same-bench comparison the all-silica mirror was worse at 1000-on-1 (4.6 vs 6.0 J/cm²) because of nodular defects. The 2024 conditioning result may fix this, but I could not read its full text, so I do not know the test protocol, the conditioned area or the shot count behind "200 J/cm²".
2. **Primary 2022+ paper verified only at abstract level**; the detailed, verified numbers come from 2017. The recency rule is met formally, but the critic should weigh this.
3. **Porosity:** water uptake changes index and retardance and affects LIDT; all three active groups are publishing fixes in 2025-26, which shows the problem is real and unsolved in a product sense.
4. **Optical quality:** 98.6% reflectivity, 28 nm bandwidth and 10x scatter versus IBS. Acceptable for some extra-cavity UV mirrors, not for intracavity use.
5. **Mechanical and cleaning robustness** of porous layers is not quantified in any source I opened.
6. **Evidence is nanosecond, 351-355 nm.** I found no verified femtosecond/picosecond or high-average-power data; industrial UV lasers are increasingly ps at MHz rates.
7. **Momentum is concentrated in large-facility labs** (LLE, CEA, ELI) whose needs (large aperture, few shots) differ from industrial needs (small aperture, 10^9+ shots).
8. **The waveplate comparison is not like-for-like** (different benches, incumbent rated only at 1064 nm).

## Candidates considered and dropped
| Candidate | Reason dropped | Link |
|---|---|---|
| Acousto-optic modulation of GW-peak-power pulses in ambient air (ultrasound Bragg grating in gas) | Not on the market and a ~1000x peak-power advantage over solid AOMs, but a single group's result at ~50% efficiency; I found no follow-up papers; niche buyer base. Best fallback. | <https://doi.org/10.1038/s41566-023-01304-y> |
| LLNL lithography-free all-glass metasurface lenses (laser-dewetted nanoparticle mask + ion etch) | Real and recent (2026), reflection <0.15%, but demonstrated aperture is 1 mm with ~95% transmission and pi phase range; aimed at fusion lasers; TRL ~3. Its uniform-AR variant overlaps with random-nanostructure AR surfaces already sold. | <https://arxiv.org/abs/2603.08673> |
| Lithographic high-aspect-ratio silica meta-optics for high-intensity structured light | Advantage over purchasable etched fused-silica diffractive optics and laser-written nanograting waveplates is narrow; preprint-stage, facility-oriented. | <https://arxiv.org/abs/2502.06993> |
| New Faraday-isolator crystals to replace TGG at kW power (KTF, TAGG) | KTF isolators are already a commercial product (fails hard rule 1); TAGG crystals have no kW isolator test yet. | <https://www.coherent.com/web-resources/white-paper/new-material-enables-kw-class-faraday-isolators.html>, <https://pubs.rsc.org/en/content/articlepdf/2024/tc/d3tc04069k> |
| Photonic-lantern adaptive mode control for kW fibre beams (dynamic beam shaping) | Sits inside the fibre amplifier, so it belongs to the laser-sources lane; power scaling limited by SBS/thermal effects per the 2025 paper. | <https://www.cambridge.org/core/journals/high-power-laser-science-and-engineering/article/mode-adaptive-control-of-a-kilowattlevel-large-mode-area-fiber-laser-based-on-51-photonic-lantern/567AE5F0E43F94A689E87036B797FE77> |
| Femtosecond-written volume Bragg gratings in fused silica (replacement for PTR-glass gratings) | Key papers are 2017-2020; found no 2022+ kW-class result or head-to-head with PTR glass. | <https://opg.optica.org/abstract.cfm?URI=ol-48-7-1954> |
| Relayed-loop scan amplification for electro-optic deflectors (1 MHz line rate) | Demonstrated for microscopy only; no power-handling data for laser processing; single preprint. | <https://arxiv.org/abs/2509.18399> |
| Hollow-core fibre delivery of kW / ultrafast beams | Hollow-core delivery fibres are purchasable (fails hard rule 1); dropped from prior knowledge without a fresh market search, so no link is given and this row should not be relied on. | - |
