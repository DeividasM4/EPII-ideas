# Reassessment under the 2030s horizon: Quasi-two-level edge splitting with a small mid-point branch

- **Slug:** `quasi-two-level-edge-splitting` | **First-run outcome:** WITHDRAWN by the scout in the round-1 reply. No hard rule was breached. Reason given: no demonstrated advantage over products already sold, and no published number for the recent, industrially co-authored version.

Worked only from the files in this folder. No new sources and no new claims.

## Claim under the wider horizon
The claim that would have to hold: low-voltage SiC or hybrid motor drives of the 2030s split each output edge into two half-steps timed to the cable, through a mid-point branch, and are thereby installed on existing motors and cables without a dv/dt filter. The folder does not support that claim at any date. The first run did not fail it for lack of time, and the scout's own conclusion was that "no claim survives in a form that meets the project's test".

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| Worst-case peak is about 1.37 pu at current zero crossings, not 1.15 pu; a three-level drive on sale gives 1.5 pu; both probably fall in the same IEC 60034-18-41 stress band (band boundary not verified at source) | no | A measurement and a standard, not a schedule. The method would need about 1.1 pu in the worst case to change the band, and no source shows that. A per-edge, current-dependent dwell correction could in principle be developed in the extra years, but the folder contains no such work, and crediting it would be a new claim. |
| Edge steepness is unchanged (33 to 50 ns half-steps); no measurement of winding turn stress, neutral-point voltage or bearing current under edge splitting; "no output filter" withdrawn for SiC drives | no | Physics of the method, not time. Each half-step keeps the full dv/dt of the switch. A dv/dt filter limits the edge to "typically less than 500 V/us" ([GAMBICA/BEAMA guide](https://www.gambica.org.uk/static/uploaded/e41820bb-886a-463b-829aaa07c6ec486c.pdf)), which edge splitting does not do. If the filter stays, the mid-point branch is an added cost. |
| No unmet need: standard motors on supplies below 500 V are "mostly immune"; enhanced-insulation motors, filters and three-level drives cover the rest | no | Nothing to do with time. The scout found no motor class, voltage and cable combination that fails at 1.5 pu and is rescued at 1.2 to 1.4 pu. |
| Demand depends on SiC low-voltage drives, which large makers do not sell ([Interact Analysis](https://interact-analysis.prezly.com/how-are-silicon-carbide-devices-redefining-efficiency-limits-in-low-voltage-drives.json)) | partly | The one objection where years could help: the proposal said "if SiC drives stay a niche to 2030, so does this", and SiC drives may be more common in the 2030s. But the same source expects IGBTs to dominate "in the foreseeable future", and even in a SiC drive the two objections above remain. A larger market for a method with no shown advantage does not make an advantage. |
| Recent Bayreuth / Siemens version has no published number available to either side; its main bridge is IGBT, so the SiC results do not transfer; self-tuning dates from 2020 | no | An evidence gap, not a maturity gap. The folder is closed for this reassessment. |
| "Small, low-current" branch unsupported; the branch carries full phase current during the dwell; cost, volume and loss unquantified | no | Not time-dependent. |
| Works for one motor on one uniform cable; multi-motor, parallel and discontinuous cables untested; dwell time grows with cable length and reduces usable output voltage ([Mirza et al. 2024](https://par.nsf.gov/servlets/purl/10565267)) | partly | Testing takes time, and time is now available. Nothing in the folder suggests the result would be favourable: one dwell time cannot fit unequal cables. |
| Freedom to operate: [US 11,114,972](https://patents.google.com/patent/US11114972B2/en), method claim, US only, listed active to 2040 | no | The patent outlasts the whole horizon. The scout's view that the broad reading is vulnerable to 2002 prior art is not a legal reading. On a ~2030 horizon and on a 2039 horizon the position is the same. |
| First shown in 2002 and never adopted; no company commitment beyond co-authorship by two Siemens engineers | no | Twenty-four years of non-adoption is not a shortage of time. The critic reads it as absence of need, and the scout's explanation was marked as inference. |

## What has to happen, and by when
All of the following would have to happen for the claim to stand. None is under way in the folder, and none was blocked by the 2030 date.

| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| Worst-case repetitive peak at or below about 1.1 pu over the whole fundamental cycle, including current zero crossings, at rated load | before anything else | Bristol, Bayreuth / Siemens, Cambridge groups | None. Bristol measured about 1.37 pu at 1 to 5 A; the closed-loop version is reported only for stable operating points and without a number |
| Measurement of first-coil stress, neutral-point voltage and bearing current under edge splitting, showing a filter is not needed on a SiC drive | same | Same groups | None. Listed as future work in the [Bristol thesis](https://research-information.bris.ac.uk/ws/portalfiles/portal/345308013/Reflected_Wave_Phenomenon_in_Inverter_fed_Machines_with_Fast_Switching_high_dvdt_Wide_Bandgap_Power_Converters_Causes_Consequences_and_Solutions.pdf), section 7.3 |
| Rating, cost and loss of the mid-point branch against a dv/dt filter | early 2030s | A drive maker | None |
| Multi-motor and unequal-cable installations | early 2030s | Same | None |
| Large drive makers ship SiC-centred low-voltage drives in volume, and name cable overvoltage as the obstacle | by about 2032 | ABB, Siemens, Danfoss and others | None; the 2026 market source says the opposite |
| A drive maker commits | by about 2033 | Siemens is the only one with any link | Co-authorship only; no patent application, roadmap, funded project or demonstrator |

## What the longer horizon makes worse
- **The products that already meet the need have the same years.** A full three-level drive is on sale and has been for about twenty years ([Yaskawa G7 sheet](https://www.mroelectric.com/static/app/product/pdfs/yaskawa-g7.pdf)); a full-SiC drive with a built-in sine filter is stated by its maker to be shipping ([SmartD](https://smartd.tech/full-sic-reshaping-low-voltage-drives/)); dv/dt filters are stock parts (USD 460 retail for 12 A, 480 V, [listing](https://www.zoro.com/v1k-filters-output-filter-dvdt-open-12a-v1k12a00/i/G6696121/)). If SiC drives do become common in the 2030s, these are the established answers that drive makers will reach for, and the three-level topology uses the same T-type power stage without any cable tuning.
- **Motors adapt too.** Enhanced-insulation motors cost 10 to 20% more ([GAMBICA/BEAMA guide](https://www.gambica.org.uk/static/uploaded/e41820bb-886a-463b-829aaa07c6ec486c.pdf)) and are the specified answer above 500 V. New installations over a decade can simply be specified for the stress.
- **The patent stays in force** in the United States for the entire horizon.

## Market rule
Unchanged, and passed. Scout and critic found no drive, module or gate driver on sale that splits the output edge into half-steps timed to the cable. The need itself is served by other products on sale, which is an advantage question (criteria 1 and 8), not a rule-1 failure.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1. Improvement / usefulness | 1.37 pu worst case against 1.5 pu for a three-level drive on sale and 2.0 pu unmitigated; light load, 12.5 m; edge steepness unchanged | Unchanged. Not a time-dependent input |
| 2. Replacement difficulty | Built into the drive from qualified parts; one motor on one uniform cable; cannot be shown to remove the filter | Unchanged |
| 3. Time to industry | TRL 4; no commitment beyond co-authorship; 2029-2030 estimate not defended | Technically feasible well inside the 2030s, since no new component needs qualifying; this was never the binding input |
| 4. Development cost | Qualified switches, standard drivers, board and firmware; no cost figure | Unchanged |
| 5. Unit price at volume | Branch bill of materials unquantified; filter is 15 to 100% of motor cost and usually not fitted on 400 V silicon drives | Unchanged |
| 6. Manufacturability | T-type stages made in volume; needs fast oscillation detection and sub-10 ns timing | Unchanged |
| 7. Evidence quality | University set-ups at 1 to 5 A; two recent papers known from abstracts without numbers | Unchanged |
| 8. Incumbent's own roadmap | Filters, enhanced-insulation motors and three-level drives already cover the need | Unchanged or worse; the incumbents are on sale now and have the same years |
| 9. Market size and pull | Depends on SiC low-voltage drives, which large makers do not sell | Possibly better if SiC drives spread in the 2030s; the folder gives no forecast, and the pull for this method specifically is still unshown |
| 10. Open space | Nobody industrialising; shown in 2002 without adoption, read as absence of need | Unchanged |
| 11. Supply chain and regulation | No special components; US patent 11,114,972 a freedom-to-operate risk | Unchanged; patent listed active to 2040, beyond the horizon |

## Summary
Widening the horizon gives this candidate credit on the one point where time mattered, the spread of SiC drives, and that point is not enough. The withdrawal rested on measurements and on products already for sale: the worst-case peak is barely below a three-level drive's, the edge is as steep as before so the filter cannot be shown to go, and no installation was found that needs it. None of that is a matter of years.

**Status:** STILL-FAILS (no demonstrated advantage over three-level drives and filters already on sale; the objection is not about time)
