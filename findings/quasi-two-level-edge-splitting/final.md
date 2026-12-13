# Quasi-two-level edge splitting with a small mid-point branch - final summary

- **Slug:** `quasi-two-level-edge-splitting` | **Lane:** Power electronics | **Debate rounds:** 1 | **Critic's last verdict:** UNSATISFIED | **Outcome: WITHDRAWN** by the scout in the round-1 reply. No hard rule was breached (hard rule 1 passed: nothing implementing it is on sale). Reason: no demonstrated advantage over products already sold, and the recent, industrially co-authored version has no published number.

## Claim after debate
Withdrawn; in the scout's words, "no claim survives in a form that meets the project's test". What the sources support: on an all-SiC laboratory T-type inverter at light load (1 to 5 A) with a 12.5 m cable, timed edge splitting held the motor-terminal peak to 1.15 pu for most of the cycle and about 1.37 pu at current zero crossings, against 2.0 pu unmitigated and 1.5 pu for standard three-level operation ([Bristol ECCE 2021](https://research-information.bris.ac.uk/ws/files/311430159/Evaluation_of_Topologies_and_Active_Control_Methods_for_Overvoltage_Mitigation_in_SiC_Based_Motor_Drives.pdf); [Bristol thesis](https://research-information.bris.ac.uk/ws/portalfiles/portal/345308013/Reflected_Wave_Phenomenon_in_Inverter_fed_Machines_with_Fast_Switching_high_dvdt_Wide_Bandgap_Power_Converters_Causes_Consequences_and_Solutions.pdf), section 5.3).

## Replaces / complements
Was aimed at replacing dv/dt filters, output reactors and sine-wave filters between low-voltage drives and motors, and at avoiding slowed-down SiC switching.

## Advantage that survived scrutiny
- The measured reduction from 2.0 pu to 1.15 pu typical / 1.37 pu worst case on the Bristol set-up, and 1.08 / 1.05 pu on a single-phase 300 V, 5.5 m proof of concept ([Diab and Yuan 2020](https://research-information.bris.ac.uk/ws/files/241808631/Final_Paper.pdf)).
- No new components are needed, and no product splitting the edge this way was found on sale.
- The filter it would displace is quantified: 0.5 to 1.0% loss and 15 to 100% of motor cost depending on rating ([GAMBICA/BEAMA guide](https://www.gambica.org.uk/static/uploaded/e41820bb-886a-463b-829aaa07c6ec486c.pdf)).

## Advantage that did not survive
- **Headline figure.** 1.15 pu was the typical case; the worst-case repetitive peak is about 1.37 pu. "7.5 kW drive" described the motor rating, not the test.
- **Margin over the three-level drive on sale** is 1.37 against 1.5 pu, probably inside the same IEC 60034-18-41 stress band (band boundary not verified at source).
- **"No output filter."** Edge steepness is unchanged (33 to 50 ns edges); no measurement of winding turn stress, neutral-point voltage or bearing current under edge splitting exists. Withdrawn for SiC drives.
- **Unmet need.** Standard motors on supplies below 500 V are mostly immune to the stress; no installation class was found that motors, filters or three-level drives fail to serve.
- **Recent Bayreuth / Siemens version.** No number obtained from either paper (abstracts only, [ECCE Europe 2025](https://doi.org/10.1109/ECCE-EUROPE62795.2025.11238496), [PCIM 2025](https://www.tib.eu/en/search/id/vde:566541009)); its main bridge is IGBT, so the SiC results do not transfer. Self-tuning dates from 2020, not 2025; only converter-side sensing is new.
- **"Small, low-current" branch.** The branch carries full phase current during the dwell; no rating is sourced.
- **Cost, volume and loss** of the T-branch are unquantified.

## Path to industry and timeline
Scout's estimate was TRL 4 and an option in a 2029-2030 drive generation; not defended after the concessions. Industrial interest is co-authorship by two Siemens engineers only; no patent application, roadmap, funded project or demonstrator was found. Large drive makers do not sell SiC-centred low-voltage drives ([Interact Analysis](https://interact-analysis.prezly.com/how-are-silicon-carbide-devices-redefining-efficiency-limits-in-low-voltage-drives.json)).

## Remaining risks (ranked)
1. No need that existing products fail to meet.
2. A filter may still be required for winding stress, bearing currents and EMC.
3. Worst-case peak at current zero crossings; no per-edge correction published.
4. Multi-motor, parallel-cable and discontinuous-cable installations untested.
5. Freedom to operate: [US 11,114,972](https://patents.google.com/patent/US11114972B2/en) (method claim, US only, listed active to 2040) was missed in the proposal; the scout considers the broad reading vulnerable to 2002 prior art, not a legal reading.
6. The idea dates from 2002 and was not adopted.

## Market status
Scout and critic found no drive, module or gate driver on sale that splits the output edge into half-steps timed to the cable. The need is served by other means on sale: a full three-level drive ([Yaskawa G7 sheet](https://www.mroelectric.com/static/app/product/pdfs/yaskawa-g7.pdf)), a SiC drive with built-in sine filter ([SmartD](https://smartd.tech/full-sic-reshaping-low-voltage-drives/)) and stock dv/dt filters (USD 460 retail for 12 A, 480 V, [listing](https://www.zoro.com/v1k-filters-output-filter-dvdt-open-12a-v1k12a00/i/G6696121/)).

**Nearest surviving narrower claim:** none identified as a candidate. Re-scoped to what is measured, it is Bristol's all-SiC T-type at light load, published 2020 to 2022, with the Siemens co-authored work as an unquantified signal of interest; the scout noted the method would need to reach 1.1 pu in the worst case to change the insulation stress band, which no source shows.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1. Improvement / usefulness | Peak 1.37 pu worst case against 1.5 pu for a three-level drive on sale and 2.0 pu unmitigated; light load, 12.5 m; edge steepness unchanged |
| 2. Replacement difficulty | Built into the drive from qualified parts; works for one motor on one uniform cable; cannot be shown to remove the filter |
| 3. Time to industry | TRL 4 (scout); no company commitment beyond co-authorship; scout's 2029-2030 estimate not defended |
| 4. Development cost | Qualified 650 / 1200 V switches, standard gate drivers, board and firmware; no cost figure in folder |
| 5. Unit price at volume | T-branch bill of materials unquantified; incumbent dv/dt filter 15 to 100% of motor cost, USD 460 retail at 7.5 hp, and usually not fitted on 400 V silicon drives |
| 6. Manufacturability | T-type power stages are made in volume for solar inverters and three-level drives; needs fast oscillation detection and sub-10 ns timing |
| 7. Evidence quality | Laboratory set-ups from university groups at 1 to 5 A; the two recent papers known from abstracts without numbers; primary paper has 0 citations in OpenAlex |
| 8. Incumbent's own roadmap | Filters, enhanced-insulation motors and three-level drives already cover the need; IGBTs expected to dominate "in the foreseeable future" |
| 9. Market size and pull | Depends on SiC low-voltage drives, which large makers do not sell; no drive-maker statement that cable overvoltage holds SiC back |
| 10. Open space | Nobody is industrialising it; first shown in 2002 without adoption, which the critic reads as absence of need |
| 11. Supply chain and regulation | No special components; US patent 11,114,972 is a freedom-to-operate risk in the United States |

## Sources
- Primary: https://doi.org/10.1109/ECCE-EUROPE62795.2025.11238496 ; https://eref.uni-bayreuth.de/id/eprint/96801/ (abstract only)
- Bayreuth / Siemens: https://www.tib.eu/en/search/id/vde:566541009 ; https://eref.uni-bayreuth.de/id/eprint/94207/ ; https://doi.org/10.1109/ecceeurope62508.2024.10751829 ; https://epub.uni-bayreuth.de/id/eprint/9371/1/Simple_Hybrid_Integration_of_SiC_MOSFETs_in_a_B6_Converter_for_Enhanced_Partial_Load_Efficiency.pdf
- Bristol: https://research-information.bris.ac.uk/ws/files/311430159/Evaluation_of_Topologies_and_Active_Control_Methods_for_Overvoltage_Mitigation_in_SiC_Based_Motor_Drives.pdf ; https://research-information.bris.ac.uk/ws/files/241808631/Final_Paper.pdf ; https://research-information.bris.ac.uk/ws/portalfiles/portal/345308013/Reflected_Wave_Phenomenon_in_Inverter_fed_Machines_with_Fast_Switching_high_dvdt_Wide_Bandgap_Power_Converters_Causes_Consequences_and_Solutions.pdf ; https://doi.org/10.1109/tia.2022.3141703
- Other groups: https://doi.org/10.1109/tpel.2023.3288458 (abstract) ; https://par.nsf.gov/servlets/purl/10565267 ; https://repository.tudelft.nl/record/uuid:722d2dd6-0f3c-437d-991e-877e902fb018 (abstract) ; https://oasis.postech.ac.kr/handle/2014.oak/19055 ; https://doi.org/10.1049/iet-pel.2011.0232
- Insulation limits and filters: https://www.gambica.org.uk/static/uploaded/e41820bb-886a-463b-829aaa07c6ec486c.pdf ; https://www.energy.gov/sites/prod/files/2014/04/f15/motor_tip_sheet14.pdf ; https://cdn.standards.iteh.ai/samples/18905/b95c2f0bc77e4b658894b3e6629e3aa2/IEC-60034-18-41-2014.pdf (preview only)
- Market: https://interact-analysis.prezly.com/how-are-silicon-carbide-devices-redefining-efficiency-limits-in-low-voltage-drives.json ; https://www.mroelectric.com/static/app/product/pdfs/yaskawa-g7.pdf ; https://smartd.tech/full-sic-reshaping-low-voltage-drives/ ; https://www.zoro.com/v1k-filters-output-filter-dvdt-open-12a-v1k12a00/i/G6696121/ ; https://www.danfoss.com/en-us/products/dds/harmonic-mitigation/vlt-dvdt-filter-mcc-102/
- Patents: https://patents.google.com/patent/US11114972B2/en ; https://patents.google.com/patent/US7245102B1/en
