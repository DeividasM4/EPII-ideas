# Etch-free, single-shot laser drilling of through-glass holes (Bessel TSL) - final summary

- **Slug:** `bessel-tsl-glass-drilling` | **Lane:** Lasers and laser processing | **Debate rounds:** 1 | **Critic's last verdict:** UNSATISFIED | **Outcome: WITHDRAWN** by the scout in reply 1 - hard rule 1 passed, but hard rule 2 (2030 horizon) is not met and no industrial advantage over the incumbent was shown.

This summary was written by a neutral summariser from the files in this folder only. Nothing here was re-checked against the sources.

## Claim after debate
Withdrawn. The claim as it stood at the end: one group (University of Tokyo with AGC) can open a 3-15 µm hole through 0.5-1 mm of fused silica in tens of microseconds, with no etch, using a 5 ps Bessel "igniter" pulse and a 20 µs fibre-laser "heater" pulse. This is a laboratory result; it does not support an industrial advantage or a pilot by 2030.

## Replaces / complements
Would have replaced laser-modification-plus-wet-etch (LPKF LIDE and equivalents) for fine, high-aspect-ratio through-glass vias (TGVs), and complemented CO2 direct drilling (50-90 µm holes).

## Advantage that survived scrutiny
- The measurements were confirmed against the paper: 3.1 µm hole through 1 mm silica (aspect ratio about 320), 1.3 µm through 0.5 mm, diameter ceiling 13.5 / 15.5 µm, about 20 µs per hole, 1000 holes/s on the fly, no etch step (<https://pmc.ncbi.nlm.nih.gov/articles/PMC12153975>).
- No machine, service or panel using this method was found for sale, including in Korea and China.

## Advantage that did not survive
- **Usable geometry.** The best case in 1 mm glass is aspect ratio about 74; demonstrated copper fill stops near 10:1 to 12:1 (<https://patents.google.com/patent/US12200875>). No data in thin glass where the holes could be filled.
- **Exclusive geometry.** LPKF now offers 5 µm vias at up to 1:50 on full panels (<https://lide.lpkf.com/en/systems/system-overview>); the proposal used an out-of-date page.
- **Value of removing the etch.** No cost or yield figure found; only AGC's own release names the etch as a problem.
- **Panel glass.** Alkali-free glass only at 0.5 mm, BK7 and soda-lime at 0.3 mm, without hole metrics; no through-hole forms above 100 µs heater pulse.
- **Throughput.** The stage moves about 2 µm during a 20 µs shot at 100 mm/s; no mitigation published.
- **Statistics.** Three holes per condition; "taper-less" and "crack-free" are not backed by numbers.
- **Continuity.** No development found since June 2025; the 2026 *Optics Letters* paper is a different two-pulse scheme.
- The "one million times" figure is against percussion drilling, not LIDE.

## Nearest surviving narrower claim
None put forward. The scout found one geometry match without metal fill, microchannel plates (pores 10-20 µm, 40:1 to 80:1), but no buyer, no data in the glasses used and no stated shortcoming of the existing process; the scout called it "a possible niche, not a supported claim".

## Path to industry and timeline
The proposal put this at TRL 3-4, with a panel prototype in 2028 and pilot use in 2029-2030, dependent on AGC. AGC says only "in the future"; the critic judged the timeline not believable and the scout conceded.

## Remaining risks (ranked)
1. Holes cannot be metallised with any demonstrated process.
2. Incumbent etch route already covers the 5-15 µm range on panels.
3. Other etch-free routes are nearer to hardware (Koukyo, ISSP, excimer, CO2).
4. No quantitative results on alkali-free panel glass.
5. Freedom to operate: CNRS patent US 10,131,017, claim 1 reads on the apparatus, estimated expiry 2035; AGC/Tokyo application claims not found.

## Market status
Not on the market. Nearest products: LIDE-type laser-plus-etch machines (LPKF, Han's Laser, Philoptics, DR Laser), CO2 drilling of NEG cores, excimer drilling of thin glass, Koukyo's catalogue femtosecond machine (5 µm exit hole in 1.2 mm soda-lime). None uses an ultrashort igniter plus a long heater pulse.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1 Improvement / usefulness | Etch step removed, value unquantified; geometry no longer exclusive; holes beyond demonstrated copper fill; 1000 holes/s against >5000 modifications/s for LIDE. |
| 2 Replacement difficulty | Picosecond laser with axicon already used in glass machines, plus a synchronised fibre laser; removes a wet station; plating for narrow holes undeveloped. |
| 3 Time to industry | TRL 3-4; no machine prototype, no metallised via; no development found since June 2025. |
| 4 Development cost | No figure in folder; lasers are catalogue types (Light Conversion Pharos, SPI 500 W fibre laser). |
| 5 Unit price at volume | No evidence in folder (scout's inference only: cost per hole dominated by motion system). |
| 6 Manufacturability | Fused silica only for the headline results; panel glass at 0.3-0.5 mm without metrics; on-the-fly motion limit; diameter inconsistent in the top 200 µm at 40 µs and above. |
| 7 Evidence quality | One group, one paper, three holes per condition, no stress or strength data; read through a summarising tool. |
| 8 Incumbent's own roadmap | LPKF at 5 µm, 1:50, 515 x 510 mm panels; 6 µm vias at >15:1 shown at ECTC 2025; Philoptics and DR Laser shipping etch-based machines. |
| 9 Market size and pull | Glass-core production planned by several companies for about 2027-2028; no roadmap found asking for vias of 15 µm or less at a geometry TSL has shown; no market figure. |
| 10 Open space | Nobody sells or is seen developing this method (also no demand signal); competing etch-free routes active (Koukyo, ISSP, Gigaphoton/Waseda, RIKEN/Enplas with etch). |
| 11 Supply chain and regulation | CNRS patent active to about 2035; AGC co-owned application; no other constraints in folder. |

## Sources
- Primary paper, Zhang et al., *Science Advances* 11(24), eadv4436 (2025): <https://doi.org/10.1126/sciadv.adv4436>; copy read: <https://pmc.ncbi.nlm.nih.gov/articles/PMC12153975>
- University of Tokyo release: <https://www.t.u-tokyo.ac.jp/en/press/pr2025-06-12-001>
- AGC release: <https://www.agc.com/en/news/detail/1209204_2814.html>; AGC TGV product: <https://www.agc.com/en/products/electoric/detail/tgv.html>
- JST page: <https://www.jst.go.jp/EN/achievements/research/bt2026-03.html>
- Koike et al., *Optics Letters* 51(11), 3024 (2026), different scheme: <https://opg.optica.org/abstract.cfm?URI=ol-51-11-3024>
- CNRS patent US 10,131,017 B2: <https://patents.google.com/patent/US10131017B2/en>
- LPKF LIDE: <https://lide.lpkf.com/en/technology/lide>, <https://lide.lpkf.com/en/systems/system-overview>
- Han's Laser TGV machine: <https://www.hanslaser.net/products/display-semiconductor-solutions/wafer-level-femtosecond-laser-tgv-equipment.html>
- NEG CO2-drillable cores: <https://monoist.itmedia.co.jp/mn/articles/2505/23/news091.html>
- Gigaphoton/Waseda excimer, NEDO target: <https://eetimes.itmedia.co.jp/ee/articles/2412/05/news066.html>
- RIKEN/Enplas: <https://www.riken.jp/press/2026/20260610_1/index.html>
- Koukyo: <https://prtimes.jp/main/html/rd/p/000000278.000049537.html>, <https://symphotony.com/products/ultrashort/femto-pro/>
- ISSP with AGC glass: <https://monoist.itmedia.co.jp/mn/spv/2506/03/news022.html>
- Philoptics: <https://view.asiae.co.kr/article/2026090710053387061>, <https://biz.heraldcorp.com/article/10887690>, <https://biz.heraldcorp.com/article/10864699>
- Laser Apps: <https://m.etnews.com/20250508000159>
- DR Laser: <https://finance.eastmoney.com/a/202607283822500612.html>
- SCHMID fill tool: <https://uanalyze.com.tw/articles/6365360963>
- Corning fill patent: <https://patents.google.com/patent/US12200875>; plating patent: <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12444619>
- Atotech/MKS white paper (search extract, not verified): <https://go.atotech.com/l/1035843/2026-06-30/39gnn3>
- Etch-step sources (search extracts): <https://ieeexplore.ieee.org/document/10565036>, <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12525496>, <https://semiengineering.com/comprehensive-process-control-solutions-for-through-glass-vias/>, <https://www.techinsights.com/ja/node/61989>
- Glass-substrate roadmap: <https://www.tomshardware.com/tech-industry/manufacturing/glass-substrate-roadmap-examined>; DNP: <https://www.trendforce.com/news/2025/12/22/news-dnp-accelerates-tgv-glass-substrate-push-with-late-2025-pilot-line-early-2026-sample-shipments/>
- Microchannel plates: <https://www.globalspec.com/learnmore/sensors_transducers_detectors/environmental_sensors/microchannel_plates>, <https://www.exosens.com/products/microchannel-plates>, <https://www.schott.com/en-hr/expertise/technology-and-processing/fiber-optic-technology/guiding-photons-for-improved-imaging-and-detection>
