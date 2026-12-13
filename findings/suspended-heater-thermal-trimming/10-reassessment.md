# Reassessment under the 2030s horizon: In-situ permanent phase trimming by over-driving suspended heaters

- **Slug:** `suspended-heater-thermal-trimming` | **First-run outcome:** WITHDRAWN by the scout in reply 1. Reasons given: the 2030 path was not believable on present evidence (hard rule 2), and the advantage over always-on tuning and over commercial laser trimming did not survive (hard rule 5).

Written from the files in this folder only (`00-proposal.md`, `01-critique.md`, `01-reply.md`, `final.md`). No new sources were opened.

## Claim under the wider horizon
The widest claim the folder could carry: by the mid-2030s, a foundry that offers undercut heaters (AMF being the one with co-authors on the work) publishes a characterised over-drive recipe so that silicon-nitride-arm interferometers can be bias-trimmed electrically at wafer sort or after dicing, with no added process or tool. The first run's time-related objection is largely answered by the wider horizon. Its other objection, that the saving is a milliwatt or less per element and that the function is already sold as laser trimming, is not.

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| Retention is measured only at room temperature; no 85 °C, damp-heat or thermal-cycling data | partly | A 1000 h bake and damp-heat test is a matter of months and fits the horizon many times over. But the result is not expected to be favourable: the authors' own model gives -0.19 rad over 5 years at 100 °C and -3.27 rad at 150 °C ([primary](https://arxiv.org/abs/2506.13578), sec. 5), and room-temperature data already show 0.72 rad relaxation over 97 days on the visible-light platform ([paper](https://arxiv.org/abs/2504.21262), sec. 3.3). |
| Trimming one arm creates differential ageing against untrimmed waveguides in the same oxide; moisture recovery of 0.04-0.1 rad; so heater, driver channel and monitor loop must stay (`01-reply.md`, answer 1) | no | A property of the mechanism as the authors describe it, not a maturity gap. A stabilising pre-anneal of both arms was proposed and not demonstrated; time allows the experiment but the folder holds no evidence it works. |
| System value: 0.2-2.3 mW saved per element, only on suspended heaters where holding power is already small (P_π 1.7 mW); no hardware removed; no system power budget supports it | no | "Small advantage over the incumbent" is independent of the date. |
| Silicon cores: reviewed evidence is two samples, with the -7.9e-4 maximum from a stepped-power-to-failure run; large silicon figures rest on one unreviewed, unrepeated [preprint](https://arxiv.org/abs/2506.18633) | partly | Replication could arrive with time. The narrowing to silicon-nitride arms conceded in the debate stays; the horizon gives no reason to reverse it. |
| Custom heater layout, not a foundry-rated cell; trim is 10-20 times normal heater power; bowed and burnt bridges; no heater resistance or survival data | partly | A foundry characterisation and a rated cell are an ordinary qualification cycle, which the horizon accommodates. Whether a foundry will sign an over-stress recipe is a willingness question, not a timing one. |
| Trim range depends on PECVD-oxide hydrogen content, which no foundry controls; single foundry; wafer 2 trimmed 20-30 % less than wafer 1 | partly | Second-foundry and lot-to-lot data are obtainable in the time. Closed-loop trimming already tolerates spread in range. Lines using denser oxides or sealed cavities may simply trim weakly, which time does not change. |
| Minutes per device (111 s per 2π in SiN at 40 mW) against milliseconds claimed for laser trimming; crosstalk unmeasured | no | Set by the anneal kinetics. Faster pulses exist only at simulated temperatures above 1000 K in the unreviewed preprint, close to failure. |
| The function is already commercial: Femtum sells wafer-level laser trimming with claimed Tier-1 validation ([announcement](https://www.optica.org/about/newsroom/corporate_member_news/2026/femtum_closes_usd16m_oversubscribed_series_a_to_scale_laser_solutions_for_advanced_semiconductor_ma/)); cladding-implant trimming preprint (<https://arxiv.org/abs/2607.08266>) | no | The rival is on sale now and has the same extra years to build an installed base. |
| No owner: no patent filing, foundry roadmap or follow-up in 18 months; the 2027-28 characterisation step had nobody to do it | partly | The scout's 2027-2030 dates no longer bind, and with zero capital cost a fabless user could adopt the method unilaterally at any time. Absence of an owner reflects absence of a commercial reason, which the horizon does not supply. |
| Rule 2 itself: "2030 path not believable on present evidence" | yes | Taken alone, this is answered. Nothing here needs a new fab, tool, material or standard, and TRL 3-4 to a foundry recipe in thirteen years is believable if someone wants it. |

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| Retention of trimmed SiN devices at 85 °C or more for 1000 h, plus damp heat | ~2028 | Max Planck / Toronto group, AMF | None found; the authors list related items as future work. |
| Demonstrated pre-anneal that stabilises both arms and still leaves trim range | ~2029 | Same | Proposed by the authors ("hardening"), not demonstrated. |
| Heater resistance and P_π before and after, survival statistics, a rated trim cell | ~2030 | AMF or another undercut-heater foundry | None; no foundry statement found. |
| Second-foundry or lot-to-lot trim data | ~2030 | Any foundry with undercut heaters; the critic notes they are spreading to 300 mm lines ([AIM Photonics](https://link.springer.com/10.1038/s41598-025-14480-4), search summary only) | None for trimming. |
| Trim demonstrated on a packaged or diced part, with a named use case that laser access cannot serve | early 2030s | A fabless MPW customer | None; "possible in principle, not shown on a packaged part". |
| Automated closed-loop flow with parallel heaters and measured crosstalk | early 2030s | Foundry or test house | None; scout's arithmetic only (about 40 min for 1000 elements with 50 in parallel). |
| Kit recipe released and used in a product | mid-2030s | Foundry plus user | None. The only earlier item is the group's CLEO 2023 abstract. |

On the calendar all of this fits before 2039 with years to spare. The folder shows none of it started.

## What the longer horizon makes worse
- **Laser trimming** is the rival that benefits most. It is funded and being scaled now, works on any waveguide without an undercut, heater or pads, and comes with a supplier who takes responsibility (`01-reply.md`, answer 7). By the 2030s it has had a decade to become the default wherever trimming is wanted.
- **Always-on tuning** improves too. Undercut heaters, which make holding power small, are spreading; that enlarges the set of chips the method can be applied to and at the same time shrinks what it saves on each.
- **Implant-based trimming** (Intel's Ge method at 300 mm, the 2026 cladding-implant preprint) uses standard fab tools and also has the extra time.
- **Longer product lifetimes and hotter modules** make the drift problem harder, not easier.
- The more durable use of these papers, as the scout already said, is a reliability design rule about suspended phase shifters in PECVD oxide. That may well be in industrial use within the horizon, but it is a warning, not the trimming process proposed.

## Market rule
Unchanged; the candidate passes hard rule 1 as it stands in the folder. Scout and critic both found no foundry, test house or startup offering heater-driven permanent trimming and no product stating it uses it. Disclosures stand: the enabling undercut hardware is purchasable through AMF multi-project runs, so a customer could apply the method unaided; Femtum's laser trimming performs the same function by a different method and is on sale. Patent searches by both sides were unstructured, so "no blocking patent" is unverified.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1 Improvement / usefulness | 0.2-2.3 mW static power per element, suspended heaters only; no hardware removed | No change. Not a timing issue. |
| 2 Replacement difficulty | Additive, electrical probes only; needs a suspended heater on each trimmed waveguide and a closed loop | No change; still the candidate's strongest point. |
| 3 Time to industry | Scout's 2027-28 / 2028-30 estimate; no owner; TRL 3-4 | Better. Retention testing, a rated cell and a kit recipe all fit before the mid-2030s if an owner appears; none is identified. |
| 4 Development cost | No new tool or process; reliability qualification needed | No change. |
| 5 Unit price at volume | No added mask or material; test time minutes per device | No change. |
| 6 Manufacturability | Standard AMF MPW flow but custom heater; trim range tied to an uncontrolled film property | Slightly better in prospect only: time allows multi-lot and second-foundry data. Nothing new in the folder. |
| 7 Evidence quality | Two reviewed papers from one group, one unreviewed independent preprint; no elevated-temperature retention | No change today. The decisive missing measurement is cheap and quick, so the gap is closable, with an outcome the authors' model predicts to be unfavourable above about 100 °C. |
| 8 Incumbent's own roadmap | Undercut heaters spreading; Femtum scaling; implant trimming preprint | Worse. Rivals get the same years and are further along. |
| 9 Market size and pull | Meshes, switch fabrics, phased arrays, visible-light circuits; no named buyer | No change. |
| 10 Open space | Nobody industrialising it, no patent found; read by the scout as no owner | No change; still "no demand shown" more than "opportunity". |
| 11 Supply chain and regulation | No special materials; adjacent patents; freedom to operate unverified | No change. |

**Status:** STILL-FAILS (the wider horizon answers the timing objection, but not the deciding one: the measured saving is 0.2-2.3 mW per element with no hardware removed, on platforms where holding power is already small, while laser trimming that works on any waveguide is already on sale; the surviving residue is a silicon-nitride-only trim with unproven retention and no named use)
