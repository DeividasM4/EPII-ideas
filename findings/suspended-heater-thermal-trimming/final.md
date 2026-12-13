# In-situ permanent phase trimming by over-driving suspended heaters - final summary

- **Slug:** `suspended-heater-thermal-trimming` | **Lane:** Integrated photonics (tuning / trimming) | **Debate rounds:** 1 | **Critic's last verdict:** UNSATISFIED | **Outcome: WITHDRAWN** by the scout in reply 1 (hard rule 2: 2030 path not believable on present evidence; hard rule 5: advantage over always-on tuning and commercial laser trimming did not survive)

## Claim after debate
No claim stands as a trimming process. What remains as fact: in AMF-fabricated devices, driving a suspended TiN heater at 30-40 mW permanently lowers the effective index of silicon-nitride waveguides (up to -5.18e-3 at 1550 nm); one switch was set within 0.013 rad of target; the change held at room temperature for one to three months with a small partial recovery ([primary](https://arxiv.org/abs/2506.13578)).

## Replaces / complements
Proposed as a complement to always-on thermo-optic bias in interferometer meshes and switches, and as an alternative to trimming methods needing an implant (Intel, McMaster), dopant diffusion (Ranovus) or an external laser.

## Advantage that survived scrutiny
- The measured SiN numbers were confirmed: 2π in 111 s at 40 mW; wafer-level bias power reduced from 0.29-2.32 mW to 0.10-0.16 mW per switch on five dies ([visible-light paper](https://arxiv.org/abs/2504.21262)); no measurable added loss.
- No added mask, implant, material or external tool; the undercut module is part of the AMF multi-project process.
- No product or service using the method was found; the critic confirmed the market rule is not triggered. Intel's patent claims (read by the critic) require a Ge-implanted section and do not cover heater-only annealing.

## Advantage that did not survive
- **Retention.** All retention data are room-temperature storage. The authors' model predicts -0.19 rad over 5 years at 100 °C and -3.27 rad at 150 °C. Trimming one arm creates differential ageing, and moisture-related recovery (0.04-0.1 rad) was omitted from the proposal. The heater, driver channel and monitor loop must stay, so only setpoint power is removed.
- **Silicon waveguides.** Reviewed evidence is two samples; the -7.9e-4 maximum came from a stepped-power-to-failure run. Large silicon numbers rest on one unreviewed, unrepeated preprint ([Zhejiang](https://arxiv.org/abs/2506.18633)).
- **System value.** Saving is 0.2-2.3 mW per element, only where holding power is already small; no system power budget supports it. The 2.3 / 4.6 mW figure is for one device.
- **"Existing catalogue cell"** was wrong: the heater was a custom layout. No foundry statement, heater resistance or survival data.
- **Speed.** Minutes per device against milliseconds claimed for laser trimming; crosstalk unmeasured.
- **Alternative already commercial.** Femtum sells wafer-level laser trimming; the proposal missed it.
- The 97-day relaxation (up to 41°, 0.72 rad) is not "near measurement error".

## Path to industry and timeline
None established. No foundry roadmap, patent filing, industrial follow-up or owner for the proposed 2027-28 foundry characterisation was found.

## Remaining risks (ranked)
1. Drift at 85-125 °C and in damp heat is unmeasured.
2. Effect depends on PECVD oxide hydrogen content, which no foundry controls; single foundry; wafer 2 trimmed 20-30 % less than wafer 1.
3. Over-stress of the heater (10-20 times normal power); bowed and burnt bridges reported.
4. Silicon-core coverage inadequate.
5. Structured patent search was not possible for either side.

## Market status
Not on the market as a method or service. The enabling undercut hardware is purchasable through AMF multi-project runs. Femtum's laser trimming performs the same function by a different method and is sold with claimed Tier-1 validation; it does not count as this innovation but removes most of its commercial case.

**Nearest surviving narrower claim:** none as a product. The scout narrowed the technical result to silicon-nitride arms and stated that the more durable message is a reliability design rule: waveguides in PECVD oxide, suspended phase shifters in particular, are predicted to drift by more than 1 rad over years at 150 °C or more. The remaining differentiators (zero capital cost, use on diced or packaged chips) have no named use case and are not demonstrated on a packaged part.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1 Improvement / usefulness | 0.2-2.3 mW static power saved per element on suspended heaters (P_π 1.7 mW); no hardware removed; no system power breakdown found |
| 2 Replacement difficulty | Additive, electrical probes only, no process change; works only on waveguides inside a suspended heater; needs closed-loop trim per device |
| 3 Time to industry | Scout's estimate 2027-28 foundry characterisation, 2028-30 products; no owner, no follow-up in 18 months; TRL 3-4 |
| 4 Development cost | No new tool or process; reliability qualification and a kit recipe needed; no cost figure in folder |
| 5 Unit price at volume | No added material or mask; test time 111 s per 2π (SiN, 40 mW), about 31 h serial or about 40 min with 50 in parallel for 1000 elements (scout's arithmetic) |
| 6 Manufacturability | Standard AMF MPW run but custom heater layout; trim range tied to uncontrolled cladding property; wafer-to-wafer variation 20-30 % |
| 7 Evidence quality | Two peer-reviewed papers from one group plus one unreviewed independent preprint; tens of devices, two wafers, one foundry; temperatures simulated only; no elevated-temperature retention |
| 8 Incumbent's own roadmap | Undercut heaters spreading to 300 mm lines (AIM Photonics), lowering holding power; Femtum laser trimming being scaled; cladding-implant trimming preprint (2026) |
| 9 Market size and pull | Meshes, switch fabrics, phased arrays, visible-light circuits named; no named buyer or use case requiring post-packaging trimming |
| 10 Open space | No one found industrialising this method and no patent on it; scout reads this as lack of an owner rather than opportunity; function is being commercialised by Femtum |
| 11 Supply chain and regulation | No special materials; adjacent patents (Intel, McMaster, Ranovus, Ayar Labs undercut heater) exist; freedom to operate unverified |

## Sources
- Primary (Max Planck / Toronto), Opt. Express 33, 43542: <https://doi.org/10.1364/OE.570940>, <https://arxiv.org/abs/2506.13578>
- Visible-light SiN paper with AMF co-authors: <https://doi.org/10.1364/OE.567610>, <https://arxiv.org/abs/2504.21262>
- Zhejiang preprint: <https://arxiv.org/abs/2506.18633>
- Intel Ge-implant trimming: <https://arxiv.org/abs/2203.03503>; patent <https://patents.google.com/patent/US11175451>
- McMaster patent: <https://patents.google.com/patent/US11808978>
- Ranovus patent: <https://patents.google.com/patent/US9946027>
- Ayar Labs undercut phase shifter patent: <https://patents.google.com/patent/US11982887>
- Older silica trimming patents: <https://patents.google.com/patent/US20040052459>, <https://patents.google.com/patent/WO2011155391A1/en>
- 2016 heater-anneal prior art (abstract only): <https://pubmed.ncbi.nlm.nih.gov/27136793/>
- MIT laser trimming (abstract only): <https://arxiv.org/abs/2508.11146>
- Glasgow laser trimming: <https://opg.optica.org/oe/fulltext.cfm?uri=oe-28-8-11156&id=429629>
- Femtum: <https://www.optica.org/about/newsroom/corporate_member_news/2026/femtum_closes_usd16m_oversubscribed_series_a_to_scale_laser_solutions_for_advanced_semiconductor_ma/>, <https://www.photonics.com/White-Papers/Wafer-Waste-Reduction-Femtums-Laser-Trimming/p1/wpp2479> (snippet only), <https://femtum.com/high-precision-laser-trimming-solutions-photonics-wafers/>, <https://femtum.com/resources/improve-pic-yield-laser-trimming/>
- Cladding silicon-implant trimming (abstract only): <https://arxiv.org/abs/2607.08266>
- AIM Photonics undercut heaters (search summary only): <https://link.springer.com/10.1038/s41598-025-14480-4>
- Mesh heater power slides (not opened): <https://aihardware.mit.edu/wp-content/uploads/2024/12/Ryan-Hamerly-slides.pdf>
- Group's CLEO 2023 abstract: <https://opg.optica.org/abstract.cfm?uri=CLEO_SI-2023-STu3J.4>
