---
tags: ["application"]
aliases: ["quasi-two-level-edge-splitting"]
lane: "Power electronics"
score: 2.55
verdict: "Withdrawn: no demonstrated advantage over products on sale"
verdict_2030s: "Not plausible"
score_2030s: 2.66
market_rule: "Passes"
---
# Edge splitting against motor-cable overvoltage

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout; no hard rule was breached. Not a recommended innovation.

> [!summary] In one sentence
> On an all-[[SiC]] laboratory [[T-type inverter]] at light load, timed [[Quasi-two-level|edge splitting]] held the motor-terminal peak to 1.15 [[Per unit|pu]] for most of the cycle and about 1.37 pu in the worst case, against 1.5 pu for a three-level drive already on sale; no claim survives.

**Replaces / complements:** Was aimed at replacing [[Motor output filter|dv/dt filters]], output reactors and sine-wave filters between low-voltage drives and motors, and at avoiding slowed-down SiC switching.

**Key number:** Worst-case peak 1.37 pu against 1.5 pu for standard three-level operation and 2.0 pu unmitigated (1 to 5 A, 12.5 m cable).

**Rank:** first run 10 of 16 failed candidates, weighted score 2.55 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 14 of 16, score 2.66, critic "Not plausible", market rule "Passes" - see [[Evaluation Matrix 2030s]]

## How it works
A motor drive switches its output between the two rails of a DC link. Each edge travels down the motor cable and is reflected at the motor, so the terminal voltage can reach twice the DC-link voltage ([[Reflected-wave overvoltage|reflected-wave overvoltage]]); with the fast edges of SiC MOSFETs this appears with about ten metres of cable. The method splits every edge into two equal half-steps, holding the output at the mid-point voltage for a dwell time of twice the cable transit time, so the reflection of the first half-step cancels the second. This is quasi-two-level operation. The mid level comes from a T-branch, a bidirectional switch from each phase output to the mid-point of the DC link, as in the standard T-type circuit ([Bristol ECCE 2021](https://research-information.bris.ac.uk/ws/files/311430159/Evaluation_of_Topologies_and_Active_Control_Methods_for_Overvoltage_Mitigation_in_SiC_Based_Motor_Drives.pdf)).

## What it promised and what survived
The promise was 1.15 pu and no output filter. What survived:
- The measured reduction from 2.0 pu to 1.15 pu typical and 1.37 pu worst case on the Bristol set-up.
- No new components are needed, and no product splitting the edge this way was found on sale.
- The filter it would displace is quantified: 0.5 to 1.0% loss and 15 to 100% of motor cost ([GAMBICA/BEAMA guide](https://www.gambica.org.uk/static/uploaded/e41820bb-886a-463b-829aaa07c6ec486c.pdf)).

## Why it failed
- **Margin.** 1.37 against 1.5 pu is probably inside the same [[IEC 60034-18-41]] stress band (band boundary not verified at source).
- **"No output filter."** Edge steepness is unchanged; no measurement of winding turn stress, neutral-point voltage or bearing current under edge splitting exists.
- **Unmet need.** Standard motors on supplies below 500 V are mostly immune to the stress; no installation class was found that motors, filters or three-level drives fail to serve.
- **Recent Bayreuth / Siemens version.** No number was obtained from either paper (abstracts only), and its main bridge is [[IGBT]], so the SiC results do not transfer.
- Industrial interest is co-authorship by two Siemens engineers only. The idea dates from 2002 and was not adopted.

## What would have to change to reopen it
The scout noted the method would need to reach 1.1 pu in the worst case to change the insulation stress band, which no source shows. The findings also list as missing: published numbers from the industrially co-authored version, evidence that a filter is no longer needed for winding stress, bearing currents and EMC, tests on multi-motor and parallel-cable installations, and a reading of [US 11,114,972](https://patents.google.com/patent/US11114972B2/en).

## Under the 2030s horizon
The withdrawal was for lack of advantage, not time. The one time-dependent point, the spread of SiC low-voltage drives, gets partial credit, but wider SiC adoption helps the three-level drive at least as much, since it uses the same T-type stage without cable tuning. Not answered: each half-step keeps the full [[Voltage slew rate|dv/dt]], so winding stress, bearing current and EMC are untouched and the filter cannot be shown to go; the margin over a product on sale probably sits inside the same stress band. It could be built any time; nobody has a reason to. **Critic: not plausible.** Market rule: passes.

From `findings/quasi-two-level-edge-splitting/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, ECCE Europe 2025 (abstract only)](https://doi.org/10.1109/ECCE-EUROPE62795.2025.11238496)
- [PCIM 2025 (abstract only)](https://www.tib.eu/en/search/id/vde:566541009)
- [Bristol ECCE 2021](https://research-information.bris.ac.uk/ws/files/311430159/Evaluation_of_Topologies_and_Active_Control_Methods_for_Overvoltage_Mitigation_in_SiC_Based_Motor_Drives.pdf)
- [Diab and Yuan 2020](https://research-information.bris.ac.uk/ws/files/241808631/Final_Paper.pdf)
- [GAMBICA/BEAMA guide](https://www.gambica.org.uk/static/uploaded/e41820bb-886a-463b-829aaa07c6ec486c.pdf)
- [Yaskawa G7 three-level drive](https://www.mroelectric.com/static/app/product/pdfs/yaskawa-g7.pdf)
- [SmartD SiC drive with sine filter](https://smartd.tech/full-sic-reshaping-low-voltage-drives/)
- [Interact Analysis on SiC low-voltage drives](https://interact-analysis.prezly.com/how-are-silicon-carbide-devices-redefining-efficiency-limits-in-low-voltage-drives.json)
- [US 11,114,972](https://patents.google.com/patent/US11114972B2/en)

Full source list and debate: `findings/quasi-two-level-edge-splitting/final.md`
