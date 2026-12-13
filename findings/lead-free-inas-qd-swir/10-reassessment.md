# Reassessment under the 2030s horizon: Lead-free InAs quantum-dot photodiodes for SWIR image sensors on CMOS

- **Slug:** `lead-free-inas-qd-swir` | **First-run outcome:** WITHDRAWN by the scout in `02-reply.md` under hard rule 2. The only market where lead was shown to be disqualifying (consumer electronics) needed efficiency near 1.4 µm, low dark current and reliability that could not be demonstrated and qualified by ~2030; the market reachable by 2030 (industrial cameras) keeps its RoHS exemption for lead, so the innovation had no advantage there.

Written from the files in this folder only. Nothing was searched and no source was added. Dates in the milestone table are my estimates, not sourced facts.

## Claim under the wider horizon
An InAs or In(As,P) quantum-dot absorber, spin-coated on a CMOS readout wafer in the same flow used today for lead sulfide (PbS) dots, could be in production as a lead-free SWIR image sensor for consumer, AR/VR and in-cabin sensing at about 1.35-1.45 µm in the mid 2030s. This is the proposal's original target, which round 1 gave up only because it could not be reached by 2030. It is conditional on results that do not yet exist (see milestones), and its advantage is over PbS quantum-dot sensors only, not over germanium-based or InGaAs sensors.

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| The reachable market by 2030 was industrial, where lead in infrared detectors stays exempt (Annex IV 1(c), valid pending renewal, recommended expiry 21 July 2028: [IPC list](https://www.electronics.org/media/12018/download), [Pack 21 study](https://www.scycle.info/wp-content/uploads/2023/05/RoHS-26_Pack-21_Final-Report_amended-low.pdf)) | Partly | This objection was created by the horizon: round 1 moved the target from consumer to industrial to fit 2030 (concession 10). With nine more years the target can return to consumer products, where Annex IV does not apply and one OEM specification bars intentional lead outside RoHS exemptions ([Apple RSS](https://www.apple.com/environment/pdf/Apple_Regulated_Substances_Specification.pdf)). In the industrial market the objection stands unchanged. |
| EQE at 1350-1450 nm: 4.8 % on the imager-level In(As,P) stack against 60 % quoted for ST's PbS sensor; no ROIC-compatible result of 20 % or more at 1350 nm or beyond | Partly | Time allows the work, and the route is not empty: above 30 % at 1250 nm on silicon ([IISW 2025](https://imagesensors.org/wp-content/uploads/2025/03/Invited-8.pdf)) and 17.3 % at 1410 nm on a glass lab device ([Kim 2026](https://doi.org/10.1002/adma.74004)). But the folder holds no measured route on a ROIC-compatible stack, and imec reports deep traps (~0.4 eV, ~1e16 cm^-3) in the dots themselves ([Song 2026](https://www.nanoge.org/proceedings/MATSUSSpring26/692868d050ea410a937b2cf7)). Time is necessary, not shown to be sufficient. |
| Dark current 23.6-80 µA/cm², orders above PbS and Ge-on-Si by imec's own table as the critic read it | Partly | Same reasoning. It rises with wavelength (195 µA/cm² at 1470 nm at ICFO), so the target band is the hard one. |
| No operating-life or stress data beyond tens of hours; qualification by 2030 out of reach | Yes, as to time | A qualification cycle fits easily before 2039. The absence of data means the outcome is unknown, not that it is favourable. imec says "significant effort is needed". |
| No company commitment, no follow-on programme, wafer size and statistics unknown | Partly | The schedule no longer requires a commitment to exist today. Nothing in the folder shows one forming: activity only (imec second generation with ams OSRAM, Sony's IEDM 2024 imager, Nanoco joint development agreements). |
| Dot supply at scale for SWIR-size InAs unproven (ICFO batches 110-210 mg, ~30 % yield above 1500 nm) | Partly | A scale-up problem with industrial dot makers already present (Nanoco, Quantum Science, QustomDot); time helps. No batch data in the folder. |
| No demonstrated advantage over lead-free germanium/CMOS sensors already shipping (TriEye TES200) or over InGaAs | No | Not a time objection. The only sourced differentiator is small pixel pitch, shown at 1.62 µm with PbS and only at 5 µm with InAs, against 7 µm for TES200. No competitor EQE or dark-current figure is in the folder, so the comparison cannot be made either way. |
| Regulatory block on PbS in consumer products not proven from legal text; no customer refusal found; ST and QDI target consumer markets with PbS | No | Not a time objection. The barrier is plausible and supported by one OEM specification; it is not established. |
| No named buyer or programme requiring lead-free dots | No | Unchanged. imec and ams OSRAM name face recognition, eye tracking and in-cabin sensing as targets; no buyer is named. |
| Arsenic: InP carries a carcinogen 1B opinion; whether a dot film falls under an OEM "semiconductor" exemption for arsenic is the scout's reading | No | Unchanged, and a decade gives time for substance rules to tighten as well as loosen. |

Concessions 1-9 of `02-reply.md` are kept. Concession 10 (withdrawal) is revisited only in the part that depended on the 2030 date: the consumer target is reinstated as the claim, the industrial 1.1-1.3 µm target stays conceded as having no buyer.

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| 20-30 % EQE at 1350 nm or beyond on a top-illuminated, ROIC-compatible stack, with dark current cut by an order of magnitude or more | about 2030-2031 | imec with ams OSRAM; Sony; dot makers (Nanoco, QustomDot) | Partial: imec "working towards a second generation" ([imec PR](https://www.imec-int.com/en/press/imec-and-partners-unveil-swir-sensor-lead-free-quantum-dot-photodiodes)); 30 % at 1250 nm on silicon; supplier claim of above 20 % with ~1500 nm dots, structure not given ([Nanoco](https://www.nanocotechnologies.com/improving-pb-free-device-performance-by-progress-in-inas-qds/)) |
| Device-level stress data on an encapsulated stack: hundreds of hours at 125 °C storage, 85 °C / 85 % humidity, 70 °C operating life; a packaging route that survives or avoids solder reflow | about 2031-2032 | Same | None. imec lists these tests as required ([IISW 2025](https://imagesensors.org/wp-content/uploads/2025/03/Invited-8.pdf)); longest operating figure is about 20 h |
| An InAs pixel below 5 µm with across-wafer statistics on 200 or 300 mm | about 2031-2032 | imec; a sensor maker with a quantum-dot line (ST, onsemi, Sony) | None for InAs. Shown for PbS (1.62 µm on 300 mm, ST) |
| A sensor maker commits a product programme | about 2032 | ams OSRAM, Sony, ST, onsemi | None found by scout or critic |
| Dot supply: batch size, size dispersion and arsenic-precursor route for dots of 1300 nm and beyond | about 2032 | Nanoco, Quantum Science, QustomDot, ChemStream | Indirect only (Nanoco dots to 1800 nm; kilogram claim in a CEO-written article) |
| A named consumer or in-cabin socket that requires lead-free and accepts the achieved efficiency | about 2032-2033 | A handset, headset or tier-1 automotive buyer | None |
| Qualification and first production | about 2034-2036 | The committed sensor maker | None |

## What the longer horizon makes worse
- **PbS quantum-dot sensors** are already at 60 % EQE at 1400 nm on 300 mm wafers and on sale as cameras. If consumer OEMs accept PbS, or an exemption is granted, the case disappears; the folder shows vendors openly aiming PbS at consumer volume.
- **Germanium/CMOS-based SWIR** is lead-free and has been in production since Q2 2025 (TriEye). It gets the same decade to shrink pixels and take the consumer sockets first. InAs is the late entrant, not the first lead-free option.
- **InGaAs** keeps the high-performance end and continues to fall in cost; the folder gives no trend figure.
- **Regulation can move either way.** The industrial exemption has a recommended expiry of 21 July 2028 and can be renewed on request; if it lapsed in the 2030s the lead-free case would widen to industrial cameras, but the folder gives no basis to expect that.
- **Market rule exposure grows with time:** Quantum Science's 1 December 2026 supply agreement "for commercial product manufacturing" does not state lead content. A lead-free quantum-dot sensor on sale would end the candidate under rule 1 while confirming the idea.

## Market rule
Unchanged. Passes as the folder stands: neither scout nor critic found a purchasable lead-free quantum-dot SWIR sensor or camera. QDI Systems' orderable camera was closed on the balance of evidence as PbS; its "InQs" composition is not formally stated, and a datasheet showing an indium-based absorber would fail the candidate.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1 Improvement / usefulness | Lead-free absorber only; EQE and dark current well behind PbS and Ge-based sensors | Unchanged. Still an acceptance advantage over PbS only, with a performance deficit today |
| 2 Replacement difficulty | Same spin-coat flow as PbS; sockets already served by PbS, InGaAs, Ge/CMOS | Unchanged |
| 3 Time to industry | Qualification by 2030 out of reach | Mid 2030s is believable if the EQE and stress milestones are met by about 2031-2032; no roadmap supports the dates |
| 6 Manufacturability | One chip, wafer size unstated, PRNU 8.1 %, small dot batches | Unchanged evidence; time for scale-up is now available |
| 7 Evidence quality | One characterised imager (imec), Sony by title only, no lifetime data | Unchanged |
| 8 Incumbent's own roadmap | PbS exempt in industry; ST targets consumer with PbS; TriEye shipping | Slightly worse: rivals have nine more years, and are ahead |
| 9 Market size and pull | Consumer targets named by the consortium; no buyer, no refusal of PbS | Unchanged. The consumer market is the claim again, still without a named buyer |
| 10 Open space | No lead-free quantum-dot sensor on sale; no public commitment | Unchanged; the absence of commitment still reads as weak pull |
| 11 Supply chain and regulation | No RoHS-restricted element; arsenic and InP caveats | Unchanged, with more time for rules on either substance to change |
| 4, 5 | No cost figures; inferred equal to PbS quantum-dot-on-CMOS | Unchanged |

**Status:** STANDS-NARROWED (time was the stated reason for withdrawal and the 2030s horizon restores the consumer target at about 1.4 µm; the claim is conditional on efficiency and stress results that do not exist yet, holds against PbS only, and has no named buyer and no shown advantage over lead-free germanium-based sensors already shipping)
