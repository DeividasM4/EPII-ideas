# Reassessment under the 2030s horizon: Polycrystalline perovskite direct-conversion X-ray flat-panel detectors on standard TFT backplanes

- **Slug:** `perovskite-direct-xray-fpd` | **First-run outcome:** REJECTED in round 1 under hard rule 1. CapeSym Imaging's Products page says it "currently offers perovskite-based panel X-ray imagers in limited quantities for evaluation" ([CapeSym](https://www.capesymimaging.com/products)). The debate stopped there; the scout never replied, so the critic's questions 2-8 were left unanswered.

Written from the files in this folder only. Nothing was searched and no source was added. Where the folder cannot answer one of the critic's questions I say so. Dates in the milestone table are my estimates, not sourced facts.

## Claim under the wider horizon
On merit, leaving the market rule aside: a blade- or spray-coated lead-halide perovskite layer on an unmodified a-Si or IGZO TFT backplane could be in industrial use during the 2030s as a direct-conversion panel for uses where amorphous selenium cannot work (above about 50 keV) and where resolution at the pixel limit is worth paying for: first small and mid-size panels for industrial inspection, dental, veterinary and specimen imaging around 2030-2033, full-size medical panels later in the decade. The claim is not "replaces caesium-iodide panels in general radiography"; measured efficiency there is parity.

## Objections from the first run
The first row is the rejection. The rest are the critic's unanswered questions and the proposal's own weaknesses, answered from the folder.

| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| Q1. Already offered by CapeSym Imaging "in limited quantities for evaluation" | No | Nothing to do with time. The folder offers no evidence against the critic's reading. Not established: price, datasheet, a completed sale, whether units are paid; the critic asked for an orchestrator ruling on free loan units and none is in the folder. |
| Q2. RoHS: the Commission's consultants "cannot recommend the exemption to be renewed for lead" in perovskite detectors and pointed to a new request with a "two year approval phase" ([Pack 21](https://www.scycle.info/wp-content/uploads/2023/05/RoHS-26_Pack-21_Final-Report_amended-low.pdf)); a revocation request for entry 1 was in consultation in 2026 ([Öko-Institut](https://rohs.exemptions.oeko.info/exemption-consultations/2026-consultation-1)) | Partly | The proposal's statement that regulation "is not a blocker" is not supported and should be dropped. A two-year approval fits inside the horizon, which it did not comfortably before. But the consultants' stated ground was that applicants "could not provide properties showing that these detectors have superior performance", which is a question of evidence, not time, and the folder shows no request filed. The legal status for 2028-2030 cannot be answered from the folder. |
| Q3. No panel-level lag, ghosting or dark-current data for the dynamic uses named | Partly | The folder has no such measurement. What it has points the wrong way: the primary paper runs at 200 ms per frame; the review lists rise and fall times of 0.26 s and 0.28 s for a "Han et al." device (not confirmed as the same device); 7.5 % ghosting is cited for 3D perovskites from a search summary. Time allows the work, but ion migration is a property of the material. Fluoroscopy and cone-beam CT should come out of the near-term claim until a panel figure exists. BOE's 15 frames per second is a readout rate, not a lag result. |
| Q4. Sensitivity (167 V/mm) and stability (2000 s at 3.33 V/mm) quoted at different operating points; high sensitivity includes photoconductive gain | Partly | No single data set with DQE, linearity and dark-current drift at one bias is in the folder. The nearest is CapeSym's 240 days (MAPbI3, encapsulated, under bias) and 420 days (CsPbBr3) of sensitivity data on more than 100 detectors ([Dunham 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC13290278/)); its bias and DQE are not recorded here. A measurement that could be made at any time; the horizon neither helps nor hurts. |
| Q5. Against CsI the measured panel result is parity (75.3 % against 78-80 % DQE(0)) with a resolution gain only | No | Not a time objection. The folder contains no MTF and DQE comparison at 2-4 lp/mm against a current IGZO or CMOS CsI panel at the same pitch, and no buyer statement. The measured, large gain is over amorphous selenium (sensitivity about 1000 times, and use at radiography tube voltages), so the claim narrows to direct conversion at energies selenium cannot serve. |
| Q6. Perovskite scintillator panels (ITRI / InnoCare, 14 x 17 inch, module validation complete) avoid thick-film bias, ion migration and dark current | No | Not a time objection, and the folder has no comparison of the two routes. The scintillator route keeps the photodiode backplane and the optical path, and the proposal's general point is that light spread in a scintillator costs resolution; no figure for the ITRI panel is in the folder to test that. This rival is ahead on area by about a factor of ten in each dimension. |
| Q7. Full-size panel and yield: largest direct panel about 10 x 10 cm with film defects; BOE's only object image is from a 256 x 256 array; PEROXIS closed in 2023 at 5 x 5 cm with no successor found | Partly | Area scaling is the kind of obstacle that years address, and there is movement: fracture and delamination cut from 83 % to 9 % with an adhesive interlayer ([Materials Futures 2026](https://iopscience.iop.org/article/10.1088/2752-5724/ae726c)); strain-free spray-coated wafers to 11 x 11 cm with a soft buffer layer ([Han 2026](https://doi.org/10.1038/s41467-026-79831-9)); a display maker with the backplane line has built a 1024 x 1024 panel ([BOE](https://sid.org/Portals/sid/Files/SID-Digest/docs/99-3.pdf)). Who is funding a 20 cm or larger panel now: the folder cannot say. |
| Q8. Lifetime under realistic stress: no 85 °C / 85 % humidity or kGy-dose panel data | Partly | Time allows qualification. The best record is CapeSym's 240 and 420 days without temperature or humidity stress, plus 250 Gy on small devices. The review says storage and radiation-damage stability "remain less systematically studied". |
| Nine years of industrial interest (Samsung and Siemens since 2017) without a product | Partly | The longer horizon makes the slow pace survivable, and three things changed since 2021 (panel DQE at CsI parity, a display maker's panel, strain-free wafer-scale layers). The slow pace is also evidence that the incumbents saw no urgent gain. |
| Medical clearance puts hospital use after 2030 | Yes | A pure timing objection. Hospital radiography in the mid to late 2030s is inside the horizon, if the panel exists. |

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| One panel data set at a single bias: DQE by the IEC method with beam quality named, dark current in nA/cm² (model target 10-100 nA/cm², [Song 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11427676/)), drift over hours, first-frame lag and ghosting | about 2028-2029 | CapeSym, BOE, HUST with iRay, Siemens Healthineers with TNO/Holst | Partial: CapeSym's 100-plus detectors with long-run sensitivity data; no lag or ghosting figure anywhere |
| Panel of 20 x 20 cm or more with a defective-pixel map | about 2029-2030 | BOE, iRay, Trixell | Weak: 10 x 10 cm (BOE), 11 x 11 cm wafers (Han 2026); no funded larger panel identified |
| Stress data: heat and humidity under bias, cumulative dose in the kGy range, with encapsulation and lead containment | about 2030-2031 | Same | None beyond the figures above |
| Filed and approved EU exemption for lead in perovskite detectors, backed by the performance evidence the consultants found missing, or first sales limited to markets outside that restriction | about 2030-2032 | A detector maker or consortium | None in folder |
| First products in non-medical and small-area markets | about 2031-2033 | CapeSym, BOE, iRay, spin-outs | CapeSym's evaluation offer is the nearest thing, and is the reason the candidate fails rule 1 |
| Full-size 35 x 43 cm panel and medical clearance | about 2034-2038 | Siemens Healthineers, Trixell, Varex, iRay | Demonstrators only; Holst says existing imagers "could be refitted" |

## What the longer horizon makes worse
- **CsI indirect panels** already reach 78-80 % DQE(0); dynamic CsI on IGZO at 99 µm pitch is a catalogue item and CMOS panels sit above it. Ten more years of pitch and noise improvement shrink the resolution argument, which is the only measured advantage over CsI.
- **CdTe/CZT photon-counting detectors** are shipping in CT and industrial scanners and falling in cost; they take the high-value direct-conversion uses first.
- **Perovskite scintillator panels** are already at full radiographic size with module validation complete, on existing photodiode backplanes. A panel maker wanting "perovskite" has a lower-risk option.
- **Regulation:** a revocation request for the lead entry was already in consultation in 2026. A longer horizon gives time to file an exemption, and equally time for the door to close.
- **Amorphous selenium** stays in mammography, where its low-energy limit does not matter.

## Market rule
Unchanged, and failed as the folder stands. A company Products page states the device is currently offered in limited quantities for evaluation, with a sales contact, and the company's own paper shows it is this technology (blade-coated polycrystalline perovskite on an a-Si TFT array). The wider horizon has no bearing on this. The one open point is the critic's own: whether unpaid evaluation units count as "ordered" needs a ruling that is not in the folder.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1 Improvement / usefulness | About 1000 times a-Se sensitivity and use at radiography energies; parity with CsI on DQE(0); resolution near the pixel limit | Unchanged. Gain is real against a-Se, small against CsI |
| 2 Replacement difficulty | Unmodified TFT backplanes and catalogue readout chips; medical clearance for hospital use | Unchanged; clearance time is no longer a barrier in itself |
| 3 Time to industry | First non-medical products 2028-2030 on the scout's estimate; hospital use after 2030 | Non-medical products around 2031-2033 and medical panels later in the 2030s are believable if the panel data and area milestones are met |
| 6 Manufacturability | 10 x 10 cm with defects; 83 % to 9 % fracture rate with interlayer | Unchanged evidence; time for area scale-up now available |
| 7 Evidence quality | Several groups and companies; CapeSym 100-plus detectors, 240-420 days; no lag, ghosting or stress data | Unchanged. Best evidence in this lane, with the same gaps |
| 8 Incumbent's own roadmap | CsI on IGZO and CMOS; CdTe/CZT shipping | Worse: all three rivals, plus perovskite scintillators, improve over the same years |
| 9 Market size and pull | Siemens names four modalities; market figure without a product | Unchanged |
| 10 Open space | Not open: CapeSym offers units; five other organisations have prototypes | Unchanged |
| 11 Supply chain and regulation | Lead; consultants declined to recommend renewal for lead in perovskite detectors | Unchanged; a two-year exemption process now fits the schedule but has not been started on the folder's evidence |
| 4, 5 | No panel cost figure; PEROXIS about EUR 6 million | Unchanged |

**Status:** STILL-FAILS (hard rule 1: CapeSym Imaging already offers the device for evaluation, which the wider horizon does not change. On merit alone it would be STANDS-NARROWED: direct conversion above selenium's energy range and for high-resolution static imaging, non-medical first, with dynamic imaging and the lead exemption unproven)
