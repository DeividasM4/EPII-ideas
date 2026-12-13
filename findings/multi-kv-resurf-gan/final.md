# Charge-balanced lateral GaN transistors (p-GaN RESURF / polarization superjunction) for the 3.3-10 kV class - final summary

- **Slug:** `multi-kv-resurf-gan` | **Lane:** Power electronics | **Debate rounds:** 1 | **Critic's last verdict:** UNSATISFIED | **Outcome: WITHDRAWN** by the scout in the round-1 reply, on hard rule 2 (no believable path to industry by ~2030 at 3.3 kV and above; scoped more broadly, the principle is heading to market at 1200-1700 V, which runs against hard rule 1)

## Claim after debate
Withdrawn. What the folder supports is a research result: a normally-off lateral GaN HEMT on standard p-GaN-gate epitaxy, with the p-GaN thinned to about 17 nm in the drift region, blocks more than 10 kV (instrument limit) at 69 mΩ·cm² (cell-pitch area) in devices of 500 µm width carrying up to 200 mA, passivated with photoresist, from one 2-inch sapphire wafer ([write-up](https://semiconductor-today.com/news_items/2025/aug/uhk-280825.shtml); [thesis](https://vtechworks.lib.vt.edu/items/bd04a1fa-b2c9-4205-b522-42abca929c29), as read by the critic).

## Replaces / complements
Was aimed at 3.3 kV and 10 kV SiC MOSFETs and Si IGBTs up to 6.5 kV in rail, medium-voltage drives, grid converters and solid-state transformers, and at extending GaN beyond the 1700 V parts sold today.

## Advantage that survived scrutiny
- The static figures were confirmed against the trade write-up and thesis: breakdown 810 V / 5086 V / >10 kV at gate-drain lengths of 10 / 35 / 100 µm; 5.9 mΩ·cm² at 25 µm; leakage below 1 µA/mm at 10 kV.
- A monolithic bidirectional switch above 3.3 kV at 5.6 mΩ·cm², static data only ([ORNL abstract](https://www.ornl.gov/publication/enhancement-mode-gan-monolithic-bidirectional-switch-breakdown-voltage-over-33-kv)).
- The critic agreed the physics is real and replicated in spirit by several groups, and found no GaN device for sale at 3.3 kV or above.

## Advantage that did not survive
- **Die-level on-resistance advantage over SiC.** Figures count cell pitch only; no die-level or thermal comparison exists. The one large-area charge-balanced data point (POWDEC, about 120 mΩ over 17 mm², rated 1200 V) is unfavourable ([paper](https://www.mdpi.com/2079-9292/14/3/624)).
- **Advantage over simpler GaN at 3.3 kV.** No like-for-like comparison; field-plate and thin-buffer HEMTs on sapphire already reach 3-5.5 kV. The IEMN result is a competing route, not support.
- **Manufacturability.** "6-inch compatible" was not a result. The residual thickness is set by a timed etch with no etch stop (works at 21 nm or less, fails at 26 nm); the SF6 self-terminating step does not control it. No production dielectric passivation shown.
- **Dynamic behaviour and reliability.** No switching data on the primary device; the EPFL <15% dynamic on-resistance figure belongs to a normally-on device. HTRB bias, duration, sample count and geometry are unknown; breakdown of 4.5 kV at 150 °C and 3.2 kV at 200 °C is reported without geometry.
- **Cost advantage.** Was the scout's inference; no source quantifies it.

## Path to industry and timeline
TRL revised to 3. The scout conceded the proposal's timeline (ampere-class packaged parts 2027, samples 2028, products 2029-2030) is not believable. No company or funded programme naming a 3.3 kV lateral GaN target was found. Power Integrations has shown 2200 V as a technology announcement only ([EE World](https://www.eeworldonline.com/a-cascode-architecture-gets-gan-switching-to-2200-v/)); Sanken's roadmap for POWDEC's polarization-superjunction GaN names 1200 V and 1700 V ([EE Times Japan](https://eetimes.itmedia.co.jp/ee/spv/2607/01/news059.html), partly garbled for the scout).

## Remaining risks (ranked)
1. No ampere-class, multi-finger or dielectric-passivated device above 3.3 kV exists.
2. Narrow, possibly trap-dependent, timed-etch window.
3. No switching, surge, short-circuit or overvoltage data; no avalanche capability.
4. Derating at temperature, with test conditions unknown.
5. No sourced explanation of why POWDEC's same principle stayed in contracted development for a decade.
6. 3.3 kV SiC is multi-vendor; a 10 kV, 20 A SiC die is sampling.

## Market status
No GaN transistor at 3.3 kV or above was found for sale or sampling by scout or critic. Highest purchasable GaN is Power Integrations' 1700 V conventional part. The POWDEC / Sanken catalogue was **not verified** by either side (site unreachable); no part number or datasheet was found, but Sanken showed a prototype IC using the same charge-balance principle and targets 1200-1700 V. Rule 1 at 3.3 kV and above is "not shown to be breached, but not excluded".

**Nearest surviving narrower claim:** none identified as a 2030 candidate. The debate noted only that the case for charge balance strengthens at 6.5-10 kV (outside the 2030 horizon) and that the EPFL structure, which sets charge balance by epitaxy instead of an etch, is the more manufacturable route but is a different device.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1. Improvement / usefulness | 69 mΩ·cm² at >10 kV and 5.9 mΩ·cm² at 25 µm, cell-pitch area only; die-level advantage over SiC conceded as unshown; about a factor of two over field-plated GaN on small devices |
| 2. Replacement difficulty | Medium-voltage customers specify surge, short-circuit and cosmic-ray FIT and qualify over several years; no such data on any multi-kV lateral GaN |
| 3. Time to industry | TRL 3; scout conceded the timeline is not believable; withdrawn on hard rule 2 |
| 4. Development cost | no evidence in folder |
| 5. Unit price at volume | Cost advantage was the scout's inference from thin standard epitaxy on sapphire; no source quantifies it |
| 6. Manufacturability | Standard p-GaN epitaxy, but 2-inch wafer, timed etch with about +/-4 nm window, resist passivation, Au-based metals |
| 7. Evidence quality | Seven devices from one wafer (five at 9.2-10 kV, two blocking 10 kV), up to 200 mA; primary paper not read in full by scout or critic |
| 8. Incumbent's own roadmap | 3.3 kV SiC from five or more suppliers; Wolfspeed 10 kV, 305 mΩ, 20 A die sampling since March 2026 |
| 9. Market size and pull | Solid-state transformers for AI data centres, rail, grid and drives named in the Wolfspeed release; no size figure in folder |
| 10. Open space | No company or funded programme targets 3.3 kV lateral GaN; Sanken productising the principle at 1200-1700 V; the critic reads the absence as weak demand or derating, not opportunity |
| 11. Supply chain and regulation | no evidence in folder |

## Sources
- Primary paper: Guo et al., APL 127, 042102 (2025), https://doi.org/10.1063/5.0279059 (full text not opened); abstract https://widebandgap.github.io/publication/journal-article/2025_10_kv_e-mode
- Trade write-up: https://semiconductor-today.com/news_items/2025/aug/uhk-280825.shtml
- Thesis: https://vtechworks.lib.vt.edu/items/bd04a1fa-b2c9-4205-b522-42abca929c29 ; PDF read by critic: https://vtechworks.lib.vt.edu/server/api/core/bitstreams/55daaf35-10c5-4238-ba09-46065cb945fe/content
- Bidirectional switch: https://www.ornl.gov/publication/enhancement-mode-gan-monolithic-bidirectional-switch-breakdown-voltage-over-33-kv
- EPFL: https://www.nature.com/articles/s41928-026-01691-4 (not opened); https://www.eurekalert.org/news-releases/1140970 ; https://xenospectrum.com/en/gan-intrinsic-polarization-superjunction/
- Penn State: https://pure.psu.edu/en/publications/gan-super-heterojunction-fets-with-10-kv-blocking-and-3-kv-dynami/ (not opened by critic)
- IEMN: https://compoundsemiconductor.net/article/125783/Rethinking_GaN_on_sapphire
- Field-plated HEMTs: https://arxiv.org/abs/2410.16218 ; https://www.mdpi.com/2072-666X/15/8/1005
- POWDEC / Sanken: https://www.mdpi.com/2079-9292/14/3/624 ; https://www.powerelectronicsnews.com/sanken-electric-acquires-powdec-to-strengthen-its-position-in-the-expanding-gan-semiconductor-market/ ; https://eetimes.itmedia.co.jp/ee/spv/2607/01/news059.html ; https://eetimes.itmedia.co.jp/ee/spv/2611/30/news001_5.html
- Power Integrations: https://www.eeworldonline.com/a-cascode-architecture-gets-gan-switching-to-2200-v/ ; https://www.techinsights.com/blog/can-2200-v-powigan-challenge-silicon-carbide
- SiC incumbents: https://www.wolfspeed.com/company/news-events/news/wolfspeed-introduces-industrys-first-commercially-available-10000v-silicon-carbide-power-mosfet/ ; https://news.pcim.mesago.com/wolfspeed-launches-first-10-kv-sic-power-mosfet-a-22363e0393434928eafbb804989020fe/ ; https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v2/master/en/company/technical-review/pdf/PCIM2021_1_en.pdf
