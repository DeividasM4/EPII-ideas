# Reassessment under the 2030s horizon: High-energy light-ion implantation (H+ / He+) of SiC epitaxial wafers to stop bipolar degradation

- **Slug:** `sic-defect-pinning-implant` | **First-run outcome:** REJECTED by the critic in round 1 on hard rule 1: the implant is offered by its originators as a paid contract service. The debate stopped there; no scout reply was written and the technical case was never tested.

Worked only from the files in this folder. No new sources and no new claims. Because there was no reply in the first run, the section "Answers to the critic's open questions" below does that job as far as the folder allows.

## Claim under the wider horizon
A blanket MeV-class proton or helium implant on the finished epitaxial wafer, before device processing, used as a standard step in volume production of SiC MOSFETs (most plausibly 3.3 kV-class parts without an embedded Schottky diode) by a device maker in the early 2030s. On the first-run timeline the scout already put first products at 2029-2030, so the wider horizon is not needed to make the timing believable; it only adds margin.

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| On the market: "Zero SSF contract platform service" launched 30 November 2026 by Tokyo Electron Device, SHI-ATEX and ITES, built on SF-KHII proton implantation, with paid sample evaluation and a quotation form ([TED release](https://www.teldevice.co.jp/pro_info/2026/press_261130.php); [service page](https://www.inrevium.com/general/sic-latent-defect-visualization)); SF-KHII irradiation services advertised since February 2026 ([SHI notice](https://www.shi.co.jp/english/info/2026/6kgpsq0000003yy1.html)) | no | Nothing to do with time. Hard rule 1 names "a paid pilot service" and the user fixed the strict reading. A longer horizon makes this worse, not better: the service has more years to turn into volume processing. |
| "Any SiC fab could adopt it" - SHI-ATEX lists JP 2024-018648 A under SF-KHII and holds the trademark ([patent list](https://www.shi-atex.com/research/)) | partly | The horizon reaches the 2030s but the folder gives no expiry date or claim scope, so nothing can be said about the patent running out. In practice the claim becomes "any SiC fab, through the SHI-ATEX service or a licence, or with a design-around". |
| Thin statistics: three stressed diodes per condition in the 2022 paper; Mitsubishi study of about 4,000 MOSFET chips never opened; no qualification-style data on product-grade die | partly | Time allows the 1000 h body-diode, HTRB and gate-reliability data to be produced, and the scout expected manufacturer data in 2027. Whether it exists already is unknown to the folder. |
| Mechanism unresolved: hydrogen pinning, carrier-lifetime reduction (originators now say "highly probable", [JSAP Rev. 2025](https://doi.org/10.11470/jsaprev.250424)) or carbon vacancies | partly | Research time helps. But if the answer is lifetime reduction, the step is an implanted version of the buffer layer already in production, and its margin over a good buffer may be small. That is a question of advantage, not of time. |
| Side effects: new stacking-fault nucleation sites and a lasting luminescence loss reported by ITES ([MSF 1190, 1](https://www.scientific.net/MSF.1190.1), abstract via search only) | partly | Can be characterised in time. Worth noting that ITES is now a partner in the service, which the folder records without saying what that implies for the side effects. |
| Size of the prize: industry already ships reliable parts with buffer layers, screening and embedded Schottky diodes; Wolfspeed reports no bipolar degradation at 10 kV; no like-for-like against a modern buffer on full-size MOSFETs; no cost saving published | no | Nothing to do with time. This was the scout's own first weakness and no file answers it. |
| Rival: Soitec SmartSiC, no visible bipolar degradation after 600 s at 2250 A/cm2 against about 500 mV drift on reference material ([PCIM 2025 record](https://www.vde-verlag.de/proceedings-en/566541201.html)); in customer qualification, ramp delayed about two years | no | More years help the rival: a two-year delay matters against 2030 and not against 2035. |

## Answers to the critic's open questions
The critic recorded three questions "so that the folder is accurate". Answered from the folder only.

1. **Service on the market - is there evidence it cannot be ordered?** No. The proposal's market check said no service page was found and that `shiatex.co.jp` could not be reached; it flagged the catalogue as an unverified hole. The critic's sources fill the hole: a named service, a single point of contact for price and NDA, paid sample evaluation and an inquiry form. The proposal's statement that the name SF-KHII "appears only in the JSAP papers" was wrong and is withdrawn. Rule 1 applies.

   What is and is not on the market, on the folder's evidence:
   - **Sold now:** a contract service in which a device developer sends epi wafers (after epitaxy, before metallisation), SHI-ATEX implants them, ITES stresses and maps them, and a report comes back. The critic notes it is "framed as verification for device developers, not as volume wafer processing", with no price, wafer diameter or volume published.
   - **Advertised more broadly:** SHI's February 2026 notice offers "irradiation services ... such as carrier lifetime control and SF-KHII"; the IIT 2026 partner page says the group supports "semiconductor manufacturing from R&D to mass production" ([IIT 2026 partners](https://www.iitvillach2026.com/partners/)). The line can take 6, 8 and 12-inch wafers with robot transfer and a 60-wafer capacity ([SHI-ATEX PDF](https://www.shi-atex.com/wp/wp-content/uploads/2025/08/SHI-ATEX_Business_introduction.pdf)).
   - **Not shown:** use in volume production. Neither side found a SiC device on sale that declares the implant; the November release states only an intention to extend the service to mass-production process verification; Mitsubishi Electric's roughly 4,000 chips are a published study, not a product. So the thing the claim above is about, the implant as a production step in shipped devices, is not yet in industry as far as the folder shows. That distinction is real, but it does not rescue the candidate under rule 1 as the user fixed it: the innovation itself can be ordered for money today.

2. **Evidence depth.** The folder cannot improve on the critic's reading. Confirmed at source: the 2022 diode result, on a 4-inch wafer, three stressed diodes per condition, 212.5 A/cm2 for 2 h ([Sci. Rep. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9637098/)). Read by the scout but not re-verified by the critic: the review's He+ and backside results, with expanded stacking-fault density "zero under certain conditions" at 425 A/cm2. Known from abstracts or search summaries only: Mitsubishi's about 4,000 chips with "little influence" on statics ([KEM 1021, 7](https://www.scientific.net/KEM.1021.7)); Nissin / UT Austin, 85% less forward-voltage drift at 800 A/cm2, suppression failing at 1400 A/cm2, on repository records marked "withdrawn" ([record](https://scholarworks.sjsu.edu/faculty_rsca/6515/)). Die size, voltage class, dose, stress hours and failure statistics of the Mitsubishi study are not in the folder. Fair summary: replication by a device maker and an equipment maker is indicated, which is better than most candidates in this project, but the only numbers verified at source come from a few diodes.

3. **Licence position.** Not answerable from the folder: the critic did not open the patent text, family or co-applicants. What the folder does contain: an older Japanese application on hydrogen implantation near the substrate / buffer interface as a lifetime killer (JP 2019-102493 A, cited in [US 12,628,394](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12628394), assignee not confirmed), and published work by Toshiba and by Fuji Electric / AIST authors on implantation against stacking-fault expansion (refs. 14 and 15 of the [JSAP review](https://doi.org/10.11470/jsaprev.250424)). These show other parties working in the same space; they do not show freedom to operate. "Any SiC fab or epi house could adopt it" is therefore narrowed to adoption through the originator's service or licence, or by a design-around whose feasibility is unknown.

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| Qualification-style data on implanted full-size MOSFETs: 1000 h body-diode operation, HTRB, gate reliability, stability at junction temperature | 2027-2028 | Mitsubishi Electric; any customer of the service | About 4,000 implanted MOSFET chips fabricated and stressed at Mitsubishi Electric (abstract only) |
| Like-for-like comparison with a modern recombination-enhancing buffer and with an SBD-embedded cell, including cost | 2028 | A device maker | None |
| Mechanism settled, dose window fixed, side effects bounded | 2028-2029 | Originators, ITES, the Tokyo-area group | Three competing explanations published; originators lean to lifetime reduction |
| Service extended from verification to volume wafer processing on 150 / 200 mm | 2028-2030 | SHI-ATEX / TED / ITES | Stated intention in the November 2026 release; tool handles 6 / 8 / 12-inch |
| Thick epitaxy (3.3 kV and up): front-side energy within the 260-2400 keV line, or the 7.9 MeV backside route in a production tool | about 2030 | SHI-ATEX, Nissin Ion Equipment | Backside route shown on diodes with a tandem accelerator; not standard fab equipment |
| Step included in a product generation and declared | 2030-2033 | Mitsubishi Electric, Toshiba, Fuji Electric | None declared |

Every row fits comfortably inside the 2030s. Timing was never this candidate's problem.

## What the longer horizon makes worse
- **The market rule.** The gap between "verification service" and "volume production step" is the only room the candidate has, and each year closes it.
- **Rivals that deliver the same benefit.** SmartSiC's delayed ramp stops mattering on a 2030s horizon, and ST has agreed to qualify it for 200 mm ([announcement](https://www.eejournal.com/industry_news/stmicroelectronics-and-soitec-cooperate-on-sic-substrate-manufacturing-technology/)). SBD-embedded MOSFETs are already products at 3.3 kV. Wolfspeed reports no bipolar degradation at 10 kV by an unstated method.
- **The incumbent countermeasures keep working.** Buffer layers and screening are in production today. The folder has no data on where substrate defect densities are heading, so I make no claim about it, but nothing in the folder suggests the problem gets worse for the incumbent with time.
- **Scope.** If the mechanism is carrier-lifetime reduction, the step suits unipolar MOSFETs and would hurt bipolar devices that need long lifetime (scout's weakness 3); SiC bipolar devices are the part of the roadmap that lies furthest out.

## Market rule
Unchanged, and failed. A SiC device developer can today send epi wafers to a named vendor, pay, and get them back implanted by the SF-KHII process. Hard rule 1 names a paid pilot service explicitly. The candidate stays flagged as on the market. The qualification recorded above (no volume production use, no declared device) is for the evaluator's information and does not change the rule-1 result.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1. Improvement / usefulness | Stacking-fault expansion suppressed in PiN diodes; -85% forward-voltage drift at 800 A/cm2; a reliability and cost-of-quality gain; no like-for-like against a modern buffer | Unchanged. Not a time-dependent input |
| 2. Replacement difficulty | Blanket maskless implant, no design change; only works after epitaxy and before device processing | Unchanged; additive step. Licence or service dependence on one supplier noted |
| 3. Time to industry | Paid service launched November 2026; scout's product estimate 2029-2030 | Comfortably inside the horizon on any reading |
| 4. Development cost | Existing SHI-ATEX line for 6 / 8 / 12-inch; backside variant needs a tandem accelerator; no cost figure | Unchanged |
| 5. Unit price at volume | Authors expect cost "similar to Al implantation"; service price not published | Unchanged |
| 6. Manufacturability | One implant plus the existing 1600 °C anneal; energy grows with epitaxial thickness | Unchanged |
| 7. Evidence quality | Three diodes per condition verified; about 4,000 MOSFET chips from an abstract; mechanism unresolved | Unchanged. Time allows better data but the folder has none |
| 8. Incumbent's own roadmap | Buffer layers, screening, embedded SBDs in production; Wolfspeed clean at 10 kV; SmartSiC in qualification | Slightly worse: SmartSiC's delay is absorbed by the longer horizon |
| 9. Market size and pull | SiC device makers; problem grows with voltage class; no saving quantified | Unchanged |
| 10. Open space | Originator holds patent and trademark and sells the service; SmartSiC a rival route | Unchanged; crowded by the originator itself, which is evidence of demand rather than of its absence |
| 11. Supply chain and regulation | no evidence in folder | Single-source dependence on the patent holder's service is the one constraint visible in the folder |

## Summary
On merit this is among the more credible candidates in the lane: a one-step, design-neutral process with replication by a device maker and an equipment maker, on a timeline that needed no extension. Its open technical questions (margin over a modern buffer, mechanism, side effects, verified statistics) are about advantage and evidence, not time. It fails for a reason the wider horizon does not touch: its originators already sell it.

**Status:** STILL-FAILS (hard rule 1: sold as a paid contract service since 2026; on merit it would stand, narrowed to unipolar MOSFETs and to adoption via the originator's service or licence)
