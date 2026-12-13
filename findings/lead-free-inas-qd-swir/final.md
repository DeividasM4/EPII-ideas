# Lead-free InAs quantum-dot photodiodes for SWIR image sensors on CMOS - final summary

- **Slug:** `lead-free-inas-qd-swir` | **Lane:** Sensing, imaging and displays | **Debate rounds:** 2 | **Critic's last verdict:** UNSATISFIED | **Outcome: WITHDRAWN** by the scout in `02-reply.md` - hard rule 2 (no believable path to industrial use by ~2030)

Written by a neutral summariser from the files in this folder only; nothing new was searched.

## Claim after debate
Withdrawn. What stands as fact: imec integrated InAs quantum-dot photodiodes on a CMOS readout chip (768 x 512 pixels, 5 µm pitch, 28 % EQE at 1200 nm, 83.5 dB dynamic range, dark current 23.6 µA/cm²) ([Chu 2025](https://doi.org/10.3390/s25237345)), and reports above 30 % EQE at 1250 nm for top-illuminated stacks on silicon at 30 µA/cm² ([IISW 2025](https://imagesensors.org/wp-content/uploads/2025/03/Invited-8.pdf)). No advantage over existing sensors was shown for any market reachable by 2030.

## Replaces / complements
Intended to replace lead sulfide (PbS) quantum-dot SWIR sensors (onsemi Acuros, Emberion, QDI Systems, STMicroelectronics development) and to complement InGaAs. The debate added a competitor class the proposal had omitted: lead-free germanium/CMOS-based SWIR sensors already shipping (TriEye TES200).

## Advantage that survived scrutiny
- The absorber contains no RoHS-restricted element, and uses the same spin-coat-on-CMOS flow as PbS.
- One consumer OEM specification (Apple) bans intentional lead outside RoHS exemptions while permitting arsenic in "semiconductors (substrates and dopants)"; whether a dot film falls under that wording is the scout's reading.
- The RoHS exemption for lead in infrared detectors (Annex IV 1(c)) covers only medical and monitoring/control equipment, so a barrier to PbS in consumer products is plausible.

## Advantage that did not survive
- **Performance:** 28 % and 4.8 % EQE came from two different stacks; at 1400 nm the imager-level figure is 4.8 % with 80 µA/cm², against 60 % EQE quoted for ST's PbS sensor. No ROIC-compatible result of at least 20 % EQE at 1350 nm or beyond was found.
- **Regulatory advantage in the 2030 market:** for industrial instruments the lead exemption remains valid pending renewal, with a recommended expiry of 21 July 2028. No customer refusal of a PbS sensor and no named buyer requiring lead-free dots at 1.1-1.3 µm were found.
- **Against other lead-free sensors:** no demonstrated advantage over germanium/CMOS or InGaAs sensors in 1.1-1.3 µm; the small-pixel argument is shown with PbS only.
- "Environmentally friendly" withdrawn (indium phosphide has a carcinogen 1B opinion); the Quantum Science "16 % at 1400 nm" figure withdrawn.

## Path to industry and timeline
Round 1 narrowed the target from consumer/automotive sensors at 1.4 µm to a first industrial or pilot product at 1.1-1.3 µm. Round 2 found no buyer for that product, no device-level stress data at 100 h or more, and no company commitment or follow-on programme. The scout stated that qualification by 2030 is out of reach on the public record.

**Nearest surviving narrower claim:** none as a candidate. The scout's closing statement is that InAs is the leading lead-free route for quantum-dot SWIR sensors, with consumer electronics the only market where lead is shown to be disqualifying, and that market needs efficiency near 1.4 µm, low dark current and reliability not yet demonstrated.

## Remaining risks (ranked)
1. No operating-life or stress data beyond tens of hours.
2. EQE and dark current at 1350-1450 nm far below PbS and germanium.
3. No industrial commitment; wafer size and chip-to-chip statistics unknown.
4. Dot supply at scale for SWIR-size InAs unproven.
5. Unresolved: automotive (End-of-Life Vehicles) position on lead; content of Sony's IEDM 2024 paper (never opened); composition of QDI "InQs" (closed on balance of evidence as PbS, not formally stated).

## Market status
No purchasable lead-free quantum-dot SWIR sensor or camera was found by scout or critic; hard rule 1 was not failed. Nearest products: PbS quantum-dot cameras (onsemi Acuros, Emberion, QDI Systems evaluation camera), lead-free quantum-dot inks (Quantum Science, Nanoco; materials, not devices), and TriEye's CMOS-based TES200 (different absorber).

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1 Improvement / usefulness | Lead-free absorber only; EQE 28 % at 1200 nm and 4.8 % at 1400 nm versus 60 % at 1400 nm for PbS (ST); dark current 23.6-80 µA/cm², orders above PbS and Ge-on-Si per imec's table as read by the critic |
| 2 Replacement difficulty | Same spin-coat-on-CMOS flow as PbS; absorber ink is the main change. PbS, InGaAs and germanium/CMOS sensors already on sale in the same sockets |
| 3 Time to industry | TRL 4-5 (scout's estimate); scout concedes qualification by 2030 is out of reach; no company roadmap found |
| 4 Development cost | No cost figure in folder; process described as spin coating and sputtering on a standard ROIC, no new fab type |
| 5 Unit price at volume | Not measured; inferred equal to PbS quantum-dot-on-CMOS (ST's "single dollars" claim for PbS) |
| 6 Manufacturability | Imager made in imec's pilot environment; wafer size not stated; one chip reported; photo-response non-uniformity 8.1 %; ICFO batches 110-210 mg, ~30 % yield above 1500 nm |
| 7 Evidence quality | One imager fully characterised (imec); Sony imager known by title and abstract only; other groups single photodiodes; no lifetime data beyond >300 h air storage (press release) and ~20-26 h operation |
| 8 Incumbent's own roadmap | PbS exemption for industrial use valid pending renewal (recommended to 21 July 2028); ST targets consumer volume with PbS; TriEye in production since Q2 2025 |
| 9 Market size and pull | Consumer, in-cabin and AR/VR named by imec/ams OSRAM as targets; no named buyer or programme found; no customer refusal of PbS found |
| 10 Open space | No lead-free quantum-dot sensor on sale; imec/ams OSRAM and Sony have prototypes; no public commitment from anyone, which the critic reads as lack of pull |
| 11 Supply chain and regulation | No RoHS-restricted element; arsenic precursors toxic; InP carcinogen 1B opinion (relevant to In(As,P)); OEM arsenic exemption wording open to interpretation; dot supply at scale unproven |

## Sources
- Primary: Chu et al., Sensors 25, 7345 (2025): https://doi.org/10.3390/s25237345 (open access: https://pmc.ncbi.nlm.nih.gov/articles/PMC12694476/)
- imec press release, 16 Dec 2024: https://www.imec-int.com/en/press/imec-and-partners-unveil-swir-sensor-lead-free-quantum-dot-photodiodes
- Malinowski et al., IISW 2025 invited paper: https://imagesensors.org/wp-content/uploads/2025/03/Invited-8.pdf
- Song et al., MATSUS Spring 2026 abstract: https://www.nanoge.org/proceedings/MATSUSSpring26/692868d050ea410a937b2cf7
- Kim et al. (ICFO), Adv. Mater. 2026: https://doi.org/10.1002/adma.74004
- Xia et al., Adv. Mater. 2023: https://doi.org/10.1002/adma.202310122
- Nanoco, 27 Nov 2025 (supplier blog): https://www.nanocotechnologies.com/improving-pb-free-device-performance-by-progress-in-inas-qds/
- ST PbS sensor (IMV Europe): https://www.imveurope.com/news/sts-quantum-dot-sensor-set-volume-swir-imaging
- TriEye TES200: https://prnewswire.com/news-releases/trieye-announces-tes200-high-resolution-swir-image-sensor-for-machine-vision-and-robotics-systems-302236501.html
- QDI Systems: https://qdisystems.com/solutions/swir/ ; inVISION, 23 Jul 2024: https://invision-news.de/?p=889881
- Quantum Science supply agreement: https://compoundsemiconductor.net/article/126008/Quantum_Science_announces_Tier_1_SWIR_contract
- Apple Regulated Substances Specification: https://www.apple.com/environment/pdf/Apple_Regulated_Substances_Specification.pdf
- RoHS Annex IV text: https://legislation.gov.uk/eudr/2011/65/annex/IV/2020-12-31/data.pdf
- IPC-1752B Appendix B exemption list, Feb 2026: https://www.electronics.org/media/12018/download
- Consultant study on Annex IV renewals (Pack 21, Aug 2022): https://www.scycle.info/wp-content/uploads/2023/05/RoHS-26_Pack-21_Final-Report_amended-low.pdf
- Laser Components exemption notes: https://www.lasercomponents.com/fileadmin/user_upload/home/Datasheets/lc-lead-salt/rohs-directives-pbs-pbse.pdf ; https://lasercomponents.com/us/photonics-portal/news/rohs-exemption-industry-initiative-approaching-goal
- Not opened or search-summary only, as disclosed in the debate files: Sony IEDM 2024 paper 41-7; PNAS 2023 (https://www.pnas.org/doi/10.1073/pnas.2305327120); ECHA opinion on InP (https://echa.europa.eu/documents/10162/d1f176e6-ac29-8745-11ad-3785836d4dab)
