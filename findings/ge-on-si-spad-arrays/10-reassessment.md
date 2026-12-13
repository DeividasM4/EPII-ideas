# Reassessment under the 2030s horizon: Room-temperature germanium-on-silicon SPAD pixel arrays on a 300 mm CMOS image-sensor line

- **Slug:** `ge-on-si-spad-arrays` | **First-run outcome:** WITHDRAWN by the scout in `01-reply.md`. No application was identified in which the array is usable and better than a 940 nm silicon SPAD sensor or an InGaAs array by 2030; no pixel combined dark counts below 1 Mcps with efficiency above 20 %; no data above 40 °C. The reply named no hard rule; the summary files it under rule 2.

Written from the files in this folder only. Nothing was searched and no source was added. The TSMC IEDM 2026 paper (presented 14 December 2026) is still unread. Dates in the milestone table and the trend arithmetic are my estimates, not sourced facts.

## Claim under the wider horizon
The most that can be said: germanium-on-silicon SPAD arrays made on production stacked image-sensor lines could become the low-cost single-photon receiver for 1300-1550 nm depth sensing in the second half of the 2030s, if dark counts at real module temperatures (60-85 °C) fall by one to two orders of magnitude at efficiency above 20 %, and if a volume application appears that silicon at 940 nm cannot serve. The folder supports the first condition as possible and gives no evidence for the second.

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| "Room temperature" means about 25 °C; dark counts rise about 2.5 times per 10 °C (activation energies 0.64 and 0.75 eV), an extrapolated 65-240 times by 85 °C ([Artilux](https://arxiv.org/abs/2407.10379); [ST / Leti](https://imagesensors.org/Past%20Workshops/2023%20Workshop/2023%20Papers/R85.pdf)) | Partly | The slope is physics and will not change with time: the ST paper puts the activation energy "close to the gap of germanium". What time can change is the starting level. The scout's trend is about a factor of 3 in dark counts per unit area at comparable efficiency in two and a half years, against a further factor of about 25 at twice the efficiency for uncooled use at 60 °C. If that rate simply continued (my extrapolation, three data points from three different companies), the factor of 25 alone would take until about 2033-2034, before the efficiency doubling and before 85 °C. Possible within the horizon; not shown. |
| Low dark count and high efficiency never shown on one pixel: 12 % at about 3.4 Mcps (Artilux), 33.8 % at 22.7 Mcps (Sony), about 10 % at 0.60 Mcps (TSMC, efficiency inferred) | Partly | Same reasoning. The scout's own reading, kept here, is that these points lie on one trade-off curve rather than showing progress on both axes. The unread TSMC paper could change this. |
| No application where it beats a 940 nm silicon SPAD sensor; no link-budget comparison; no module maker stating a need silicon cannot meet | No | Not a time objection. Under-display SWIR sensing exists as a need but is already met with a plain photodiode, and Artilux sells photodiode-based GeSi sensors for it. |
| The wavelength with the large eye-safety relief (above 1400 nm) is where germanium absorbs weakly (0.11 against 0.68 per µm for InGaAs at 1550 nm, [Chips review](https://doi.org/10.3390/chips5040042)); the 1300 nm product has little eye-safety gain | No | Material property. Sony reaches 23.3 % at 1550 nm only with light trapping and at the highest dark count of any device. |
| No low-cost flash emitter at 1300-1550 nm; no demand statement; Luminar (1550 nm LiDAR) filed for Chapter 11 in December 2025 ([TechCrunch](https://techcrunch.com/2025/12/15/lidar-maker-luminar-files-for-bankruptcy)) | No | Demand, not maturity. A decade could bring an emitter, but nothing in the folder says anyone is asking for one. |
| Cost advantage never measured and lost if a cooler is needed | Partly | Time could remove the need for a cooler (first row). The cost itself stays unmeasured; the only figures are an unvalidated start-up model and a theoretical university claim. |
| No product programme, roadmap or reliability data from Sony, TSMC or ST; samples in 2027-2028 left too little time to qualify | Partly | The qualification-time part is answered: a consumer or even automotive cycle fits before 2039. The absence of any programme is not; the nearest one (Artilux QSPAD, 2027-2029) is for quantum-computing detectors cooled to -40 °C. |
| Primary paper never opened; jitter, afterpulsing, dark-count distribution, array power and the 18 m test conditions unknown | No | An evidence gap that years do not close by themselves. |
| Market-rule exposure at Artilux unresolved | No | See market rule below. |

No concession from `01-reply.md` is reversed.

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| One pixel with dark counts below 1 Mcps and efficiency above 20 % at 25 °C, at one bias (the review's own bar) | about 2028-2029 | Sony, TSMC | Partial: TSMC abstract of 0.60 Mcps at 300 K with 7.8 % wafer-scale uniformity, no efficiency stated ([IEDM 2026 programme](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf)); Sony at 33.8 % but 22.7 Mcps |
| Published dark count, efficiency and count-rate saturation at 60 °C and 85 °C, or a stated operating range | about 2030 | Sony, TSMC, ST | None. No data above 40 °C from anyone |
| Array-level figures: afterpulsing, jitter, hot-pixel tail, dissipation at megapixel format | about 2030 | Same | Single-device and cooled-array figures only (Artilux 188 ps; ST below 1 % afterpulsing at -40 °C) |
| A named application with a link budget in which the array beats a 940 nm silicon SPAD sensor at equal eye-safe laser class, and a flash emitter at that wavelength | about 2031-2032 | A LiDAR, robotics or handset module maker | None |
| A sensor maker commits a product; samples; reliability data under Geiger-mode bias | about 2032-2034 | Sony, TSMC customers, ST, Artilux | None. Artilux said in 2022 a GeSi SPAD was "to be officially released" and has not released one |
| Qualification and first volume use | about 2035-2038 | The committed sensor maker | None |

## What the longer horizon makes worse
- **Silicon SPADs at 905/940 nm** are the real incumbent for the volume sockets and are improving fast: the folder reports a current Sony part at 37 % efficiency ranging to 300 m in more than 100 klux (search summary), against 18 m for the germanium array. Every year they improve, the range of tasks that need SWIR at all gets smaller.
- **Room-temperature InGaAs arrays** are now 3D-stacked, at 87 kcps median with telemetry to 100 m (HHI, EPFL/HHI 2026). They start two to three orders of magnitude ahead on noise and get the same decade to shrink pitch and cost; the germanium cost case rests on wafer size alone.
- **Linear-mode Ge-on-Si APD arrays and photodiode-based GeSi ToF sensors** are already on the market and cover part of the SWIR ranging need without Geiger-mode noise.
- **Market rule exposure grows:** six organisations are active and one has promised a release since 2022. Success by any of them ends the candidate under rule 1.

## Market rule
Unchanged. Passes on the public record as the folder stands: neither scout nor critic found a Ge-on-Si SPAD that can be bought, sampled or ordered. Not resolved: Artilux lists "GeSi PD/APD/SPAD" at family level with specifications by request only, the "Nova GeSi SPAD Technology" white paper was not obtained, and Sony / ST patent assignee searches were not run.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1 Improvement / usefulness | Better efficiency and pitch than InGaAs at 1550 nm, but dark counts 70-260 times worse; no application where it beats silicon at 940 nm | Unchanged. No application identified |
| 2 Replacement difficulty | Same stacked architecture as silicon SPAD sensors; needs a SWIR emitter and possibly a cooler | Unchanged |
| 3 Time to industry | Usable uncooled operation not reached by 2030 at the rate shown | Late 2030s is conceivable if the dark-count trend continues and a programme starts by about 2032-2034; no roadmap supports it |
| 6 Manufacturability | Arrays on Sony 300 mm and TSMC 45 nm lines; 7.8 % wafer-scale dark-count uniformity; no yield data | Unchanged; this was never the obstacle |
| 7 Evidence quality | Three industrial groups plus Artilux; primary paper unopened; no data above 40 °C, no reliability data | Unchanged |
| 8 Incumbent's own roadmap | InGaAs at room temperature, 3D-stacked; silicon at 37 % and 300 m | Worse: both incumbents use the extra years, and the silicon one sets the bar for volume use |
| 9 Market size and pull | No demand statement; Luminar bankrupt; under-display need met by a photodiode | Unchanged |
| 10 Open space | No product; six organisations active; absence of products coincides with no identified demand | Unchanged |
| 4, 5, 11 | No cost figures; cost projections unvalidated; no regulatory evidence | Unchanged |

**Status:** STILL-FAILS (the deciding objection is not about time: no application has been identified in which the array beats a 940 nm silicon SPAD sensor or an InGaAs array, and the extra years help those incumbents as much; the noise gap alone might close in the 2030s, and the candidate is worth re-opening if the TSMC IEDM 2026 paper shows efficiency above 20 % at 0.60 Mcps or any data at 60 °C or above)
