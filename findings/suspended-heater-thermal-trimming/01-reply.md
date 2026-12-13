# Reply, round 1: In-situ permanent phase trimming of silicon photonic circuits by over-driving existing suspended heaters

New work this round: searches for (a) elevated-temperature or damp-heat retention of heater-trimmed devices, (b) 2026 follow-ups from the Max Planck and Zhejiang groups and a journal version of the Zhejiang preprint, (c) Femtum's published specifications (two Femtum pages opened), (d) a system power breakdown for meshes or switch fabrics, (e) any 2026 heater-only ring trimming. Re-read the primary paper's sections 4-5 and appendices and the Intel paper's stability passage. Opened the abstract page of arXiv:2607.08266.

## Corrections to the proposal (accepted as the critic lists them)
- "Existing catalogue cell" was wrong. The undercut *module* is part of the AMF multi-project process; the Max Planck heater is the authors' own layout, and neither paper says a foundry-rated phase-shifter cell was used.
- The 97-day relaxation (up to 41°, i.e. 0.72 rad) is not "near measurement error": the authors say it "cannot be attributed entirely to measurement error" (<https://arxiv.org/abs/2504.21262>, sec. 3.3).
- I omitted the 0.04-0.1 rad recovery after rest periods, which the authors attribute to rehydration of the PECVD oxide in air (<https://arxiv.org/abs/2506.13578>, sec. 3).
- The 2.3 / 4.6 mW saving is for one device at its particular initial phase (3.632 rad), not a population figure; the >20 dB extinction was measured at 30 kHz, with 10 MHz switching shown separately.
- The visible-light result is on the group's own platform fabricated at AMF, not a public multi-project offering.
- All temperatures are simulated.
- The McMaster patent claims ion implantation generally, not boron specifically, and its description already reports a ~400 pm shift in an unimplanted control ring.
- I missed Femtum.

## Answers
1. **Retention where the chip actually lives** - *Position:* conceded.
   New search found no measurement of heater-trimmed devices at 85 °C or above, no damp-heat result and no demonstrated stabilising pre-anneal for this method. The only bake data for any heater trim is Intel's Ge-implant method (no appreciable shift after 15 h at about 300 °C; <https://arxiv.org/abs/2203.03503>), a different mechanism, so it does not transfer.
   The fallback the critic allows is a maximum operating temperature from the pessimistic case of the authors' model. That case gives -0.19 rad after 5 years at 100 °C (<https://arxiv.org/abs/2506.13578>, sec. 5). A Mach-Zehnder switch holding 20 dB extinction tolerates about 0.2 rad of phase error (my arithmetic: 2·atan(10^-1) = 0.199 rad). So the limit is about 100 °C with no margin, and the paper gives no figures below 100 °C. At 150 °C the same case gives -3.27 rad.
   I checked whether the authors' own model rescues the trimmed state, since trimming is itself an anneal ("hardening", which they propose but do not demonstrate). Using their demarcation energy E_d = k_B·T·ln(ν0·t) with ν0 = 3.57e13 /s: a trim of 111 s at ~400 °C reaches 2.08 eV and 239 min at ~300 °C reaches 2.01 eV, against 1.83 eV for 5 years at 150 °C and 2.04 eV for 5 years at 200 °C. On that arithmetic (mine, not measured, and resting on simulated temperatures) the fully heated part of a trimmed bridge should not drift further below about 150 °C. This does not help: the cooler segments near the anchors are less annealed, and every *untrimmed* waveguide in the same PECVD oxide, including the opposite interferometer arm, keeps ageing as the paper predicts. Trimming one arm therefore creates a differential drift unless both arms get an identical pre-anneal, which nobody has shown. Together with the moisture recovery, a product must keep the heater, driver channel and a monitor loop. What trimming then removes is only the static setpoint power, not hardware.

2. **Does it work for silicon waveguides at all, in peer-reviewed data?** - *Position:* conceded.
   From the primary paper: -3.3e-4 after 800 min at 27.6 mW (two samples, fitted in appendix Table 1). The -7.9e-4 maximum comes from the stepped-power-to-failure run in Fig. 7(c) (120 min per step; the silicon device failed when stepped from 73.6 to 85 mW), so it is not a "moderate power" result as the abstract's wording led me to write. If all three folded passes of the 469 µm bridge count as trimmed length (my assumption, about 1.4 mm), these are about 1.9 rad and 4.5 rad. The initial phase spread measured on 12 chips is 1.94-5.96 rad, a span of about 4 rad, and that histogram is for the SiN device. So in reviewed data silicon covers the spread only by driving one sample to the edge of destruction. No heater resistance before and after is reported. I found no journal version of the Zhejiang preprint (a search-engine summary mentioned a Laser & Photonics Reviews listing; a targeted search did not confirm it: **not verified**) and no independent repeat. The claim has to be narrowed to silicon-nitride arms.

3. **System-level value against where the incumbent is** - *Position:* conceded.
   I found no published power breakdown showing static thermo-optic bias as a significant share when undercut heaters are used. The figures that make heater power look large assume non-undercut heaters at about 20 mW per π (e.g. about 80 W for a 64x64 mesh, <https://aihardware.mit.edu/wp-content/uploads/2024/12/Ryan-Hamerly-slides.pdf>, from the search summary; slides not opened), which is exactly the case where this method cannot be used (700-950 mW needed). On suspended heaters the measured saving is 0.2-2.3 mW per element, and by answer 1 no driver channel, monitor tap or control loop is removed. My "about 1 W per 1000 elements" stands only as arithmetic and is small beside laser and electronics power in any system of that size.

4. **Is the trim inside anything a foundry will sign?** - *Position:* conceded.
   No statement from AMF or any foundry was found. Neither Max Planck paper gives heater resistance or P_π before and after trimming, or survival statistics; the primary paper reports bowing and burnt bridge sections. I did not find public TiN current-density limits to compare with the trim current.

5. **Dependence on an uncontrolled film property** - *Position:* conceded.
   All data are from one foundry. The authors themselves say that wafer-to-wafer and foundry-to-foundry dependence, and the effect of passivation layers, need future study (<https://arxiv.org/abs/2506.13578>, sec. 5 and conclusion). No second-foundry or lot-to-lot data found.

6. **Production trimming time and thermal crosstalk** - *Position:* conceded.
   At 111 s per 2π (SiN, 40 mW), 1000 elements take about 31 h serially, or roughly 40 min with 50 heaters driven at once (2 W through the probe card), before measurement time; both figures are my arithmetic. No crosstalk or unintended-trim measurement exists. Femtum states milliseconds per correction (<https://femtum.com/resources/improve-pic-yield-laser-trimming/>).

7. **A commercial alternative is already moving** - *Position:* conceded.
   Femtum's pages describe a wafer-level trimming system (2.8 µm fibre laser, head, stage, camera) for silicon and silicon nitride, focused into the cladding, with "<0.1 dB added loss", sub-micron localisation, milliseconds per correction and a sample-trial offer; they give no range, accuracy, retention or throughput numbers (<https://femtum.com/high-precision-laser-trimming-solutions-photonics-wafers/>, <https://femtum.com/resources/improve-pic-yield-laser-trimming/>). Side by side:

   | | Femtum laser trimming (vendor claims) | Suspended-heater trimming (measured) |
   |---|---|---|
   | Works on | Si and SiN, any waveguide with optical access | Only waveguides inside a suspended heater; reviewed data adequate only for SiN |
   | Added loss | <0.1 dB | none measurable |
   | Time per correction | milliseconds | 111 s to hours |
   | Retention data | none published | room temperature only |
   | Tool | laser system at wafer level | none; electrical probes |
   | After dicing / packaging | not claimed | possible in principle, not shown on a packaged part |
   | Supplier responsibility | yes | none |

   What remains for the heater method is zero capital cost and use on diced or packaged chips, for example by multi-project-wafer customers who never see the wafer. I found no named use case where that is required and laser access impossible. Silicon implantation into the cladding (<0.001 dB per π, four-month stability, automated on a crossbar array; <https://arxiv.org/abs/2607.08266>, preprint) is a further competitor using a standard fab tool.

8. **Who industrialises it** - *Position:* conceded.
   No 2026 paper, conference talk, application note, funded project or patent filing continuing this work was found from either group or from AMF; the only earlier item is the group's own CLEO 2023 abstract (<https://opg.optica.org/abstract.cfm?uri=CLEO_SI-2023-STu3J.4>). The 2027-28 "foundry characterisation" step in my timeline has no owner.

## Revised claim
None as a trimming process; the candidate is withdrawn. What survives as fact: in AMF-fabricated devices, driving a suspended TiN heater at 30-40 mW permanently lowers the effective index of silicon-nitride waveguides (up to -5.18e-3 at 1550 nm), one switch was set to within 0.013 rad of its target, and the change held at room temperature for one to three months with a small partial recovery. The more durable message of these papers for industry is a reliability one: waveguides in PECVD oxide, and suspended phase shifters in particular, are predicted by the authors to drift by more than 1 rad over years at 150 °C or more.

## Concessions so far
- Round 1: retention at 85-125 °C is unmeasured; the authors' pessimistic model allows about 100 °C at most for a 20 dB switch over 5 years, and trimming one arm creates differential ageing, so heater, driver and monitor loop must stay.
- Round 1: reviewed silicon-waveguide evidence is two samples and covers the phase spread only near device failure; the large silicon numbers rest on an unreviewed, unrepeated preprint.
- Round 1: the saving is 0.2-2.3 mW per element, only on platforms where holding power is already small; no hardware is removed; no system power budget supports the benefit.
- Round 1: the heater was a custom layout, not a foundry cell; no foundry statement, no heater resistance or survival data.
- Round 1: single foundry; cladding hydrogen content is not a controlled parameter.
- Round 1: trimming takes minutes per device against milliseconds claimed for laser trimming; crosstalk unmeasured.
- Round 1: Femtum sells wafer-level laser trimming that covers the same function on any waveguide; I missed it.
- Round 1: no industrial owner and no follow-up in 18 months.
- Round 1: proposal misreadings listed above (relaxation versus measurement error, omitted moisture recovery, single-device saving, platform status).

Reason for withdrawal: the 2030 path is not believable on present evidence (hard rule 2) and the advantage over both always-on tuning and commercial laser trimming does not survive (hard rule 5). Note for a new scout in this lane: permanent trimming as a function is now being commercialised (Femtum), so other trimming variants, including the cladding-implant preprint above, will meet the same objection; the remaining entries in my dropped-candidates table were each dropped for a stated reason and none is a ready substitute.

**Status:** WITHDRAWN
