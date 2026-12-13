---
tags: ["application"]
aliases: ["lead-free-inas-qd-swir"]
lane: "Sensing, imaging and displays"
score: 2.47
verdict: "Withdrawn: worse than incumbents, no 2030 path (hard rule 2)"
verdict_2030s: "Doubtful"
score_2030s: 2.58
market_rule: "Passes"
---
# Lead-free InAs quantum-dot SWIR image sensor

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Withdrawn by the scout after two rounds (hard rule 2). Not a recommended innovation.

> [!summary] In one sentence
> imec integrated [[InAs]] [[Quantum dot|quantum-dot]] photodiodes on a CMOS [[ROIC|readout chip]], but no advantage over existing sensors was shown for any market reachable by 2030: performance is below [[PbS]] and no buyer was found for whom lead is disqualifying.

**Replaces / complements:** Intended to replace PbS quantum-dot [[SWIR]] sensors and to complement [[InGaAs]]. The debate added a competitor class the proposal had omitted: lead-free germanium/CMOS-based SWIR sensors already shipping (TriEye TES200).

**Key number:** 28 % [[EQE]] at 1200 nm but 4.8 % at 1400 nm, against 60 % quoted for ST's PbS sensor; [[Dark current|dark current]] 23.6-80 µA/cm².

**Rank:** first run 11 of 16 failed candidates, weighted score 2.47 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 10 of 16, score 2.58, critic "Doubtful", market rule "Passes" - see [[Evaluation Matrix 2030s]]

## How it works
Silicon's sensitivity ends near 1100 nm, so a SWIR camera needs a different absorber on top of, or bonded to, a silicon ROIC. A colloidal quantum dot is a semiconductor nanocrystal made in solution whose absorption edge is set by its size. A film of dots between transport layers, spin-coated directly on the finished CMOS wafer, makes a photodiode with no wafer bonding or bump bonding. Today's quantum-dot SWIR sensors use PbS dots. The idea is the same architecture with InAs dots, which contain no element restricted under [[RoHS]]. imec's imager has 768 x 512 pixels at 5 [[Pixel pitch|µm pitch]] ([Chu 2025](https://doi.org/10.3390/s25237345)).

## What it promised and what survived
The promise was a drop-in lead-free replacement for PbS. What survived:
- The absorber contains no RoHS-restricted element and uses the same spin-coat-on-CMOS flow as PbS.
- One consumer OEM specification (Apple) bans intentional lead outside RoHS exemptions.
- The RoHS exemption for lead in infrared detectors covers only medical and monitoring/control equipment, so a barrier to PbS in consumer products is plausible.
- No purchasable lead-free quantum-dot SWIR sensor was found.

## Why it failed
- **Performance.** 28 % and 4.8 % EQE came from two different stacks. No ROIC-compatible result of at least 20 % EQE at 1350 nm or beyond was found.
- **Regulatory advantage in the 2030 market.** For industrial instruments the lead exemption remains valid pending renewal, with a recommended expiry of 21 July 2028. No customer refusal of a PbS sensor and no named buyer requiring lead-free dots were found.
- **Against other lead-free sensors.** No demonstrated advantage over germanium/CMOS or InGaAs sensors at 1.1-1.3 µm.
- **Evidence.** One imager characterised; no operating data beyond tens of hours; dot batches of 110-210 mg.
- The scout stated that qualification by 2030 is out of reach on the public record.

## What would have to change to reopen it
The scout's closing statement is that InAs is the leading lead-free route for quantum-dot SWIR sensors, that consumer electronics is the only market where lead is shown to be disqualifying, and that this market needs efficiency near 1.4 µm, low dark current and reliability not yet demonstrated. The findings also list as missing device-level stress data at 100 h or more, a company commitment and dot supply at scale.

## Under the 2030s horizon
The wider horizon lets the reassessment reinstate the original consumer target at about 1.35-1.45 µm, since qualification time now fits. The critic notes this reopens a concession: the withdrawal was not only about time, because the 1.4 µm performance did not exist and still does not (4.8 % EQE against 60 % for PbS), and nothing shows convergence. Not answered: a lead-free germanium/CMOS sensor already ships, no consumer buyer has been shown to refuse PbS, and the extra years go equally to two rivals that are already ahead. **Critic: doubtful.** Market rule: passes.

From `findings/lead-free-inas-qd-swir/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, Chu et al., Sensors 2025](https://doi.org/10.3390/s25237345)
- [imec press release, 16 Dec 2024](https://www.imec-int.com/en/press/imec-and-partners-unveil-swir-sensor-lead-free-quantum-dot-photodiodes)
- [Malinowski et al., IISW 2025](https://imagesensors.org/wp-content/uploads/2025/03/Invited-8.pdf)
- [Kim et al. (ICFO), Adv. Mater. 2026](https://doi.org/10.1002/adma.74004)
- [ST PbS sensor](https://www.imveurope.com/news/sts-quantum-dot-sensor-set-volume-swir-imaging)
- [TriEye TES200](https://prnewswire.com/news-releases/trieye-announces-tes200-high-resolution-swir-image-sensor-for-machine-vision-and-robotics-systems-302236501.html)
- [Apple Regulated Substances Specification](https://www.apple.com/environment/pdf/Apple_Regulated_Substances_Specification.pdf)
- [RoHS Annex IV text](https://legislation.gov.uk/eudr/2011/65/annex/IV/2020-12-31/data.pdf)
- [RoHS consultant report (Pack 21)](https://www.scycle.info/wp-content/uploads/2023/05/RoHS-26_Pack-21_Final-Report_amended-low.pdf)

Full source list and debate: `findings/lead-free-inas-qd-swir/final.md`
