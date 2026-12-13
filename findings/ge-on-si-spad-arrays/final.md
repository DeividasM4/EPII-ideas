# Room-temperature germanium-on-silicon SPAD pixel arrays on a 300 mm CMOS image-sensor line - final summary

- **Slug:** `ge-on-si-spad-arrays` | **Lane:** Sensing, imaging and displays | **Debate rounds:** 1 | **Critic's last verdict:** UNSATISFIED | **Outcome: WITHDRAWN** by the scout in `01-reply.md` - reason: no application identified in which the array is usable and better than existing sensors by 2030 (the reply names no hard rule; the substance is hard rule 2, the 2030 horizon)

Written by a neutral summariser from the files in this folder only; nothing new was searched.

## Claim after debate
Withdrawn. What the evidence supports: three sensor manufacturers (Sony, TSMC-affiliated authors, STMicroelectronics with CEA-Leti) have built Ge-on-Si SPAD arrays on production CMOS image-sensor lines, and Sony reports 33.8 % detection efficiency (PDE) at 1300 nm and 23.3 % at 1550 nm in 10 µm pixels at about 25 °C, at a dark count rate (DCR) of 22.7 Mcps per pixel. No pixel combines DCR below 1 Mcps with PDE above 20 %, and there are no data above 40 °C.

## Replaces / complements
Intended to replace InGaAs/InP SPAD arrays (small InP wafers, bump bonding) and to complement silicon SPAD depth sensors at 905/940 nm.

## Advantage that survived scrutiny
- PDE at 1550 nm of 23.3 % against 15 % for a room-temperature InGaAs array (Fraunhofer HHI), at 10 µm against 25 µm pitch. The critic notes the HHI figure is itself from a pixel subset in gated operation.
- Fabrication on 300 mm silicon with wafer-level copper-copper hybrid bonding, at two independent industrial fabs.
- Found by the critic: a TSMC IEDM 2026 abstract reporting 0.60 Mcps at 300 K with 7.8 % wafer-scale DCR uniformity, with no PDE stated.

## Advantage that did not survive
- **"Room temperature" means about 25 °C.** DCR rises about 2.5 times per 10 °C (activation energies 0.64 and 0.75 eV), an extrapolated 65-240 times by 85 °C. The nearest company programme (Artilux QSPAD, 2027-2029) plans cooling to -40 °C.
- **Low noise and high efficiency are not shown together.** Room-temperature points: 12 % at about 3.4 Mcps (Artilux), 33.8 % at 22.7 Mcps (Sony), about 10 % at 0.60 Mcps (TSMC; PDE inferred by critic and scout from the noise-equivalent power).
- **Cost advantage** was never measured and, per the scout, does not survive the need for a cooler.
- **Application:** no link-budget comparison against a 940 nm silicon SPAD sensor, no named application, no low-cost emitter at 1300-1550 nm and no demand statement were found.
- Sony's DCR is 70-260 times the InGaAs array figure per pixel; demonstrated range is 18 m (Sony) and about 2.5 m (NTU/TSMC).

## Path to industry and timeline
The proposal put engineering samples in 2027-2028 and first short-range use in 2029-2030. In the reply the scout concedes there is no product programme, roadmap or reliability data from Sony, TSMC or ST, and that the observed improvement (roughly a factor of 3 in DCR per unit area at comparable efficiency in two and a half years) does not reach usable uncooled operation at 60 °C by 2030.

**Nearest surviving narrower claim:** none as a candidate. The scout suggests a re-check if the TSMC IEDM 2026 paper (presented 14 December 2026, unread) reports PDE above 20 % at 0.60 Mcps or any data at 60 °C or above.

## Remaining risks (ranked)
1. Dark counts at real module temperatures; no data above 40 °C.
2. No pixel meets below 1 Mcps and above 20 % PDE together.
3. No application where it beats 940 nm silicon SPADs or cooled InGaAs.
4. The primary paper (Sony, IEDM 2025) was never opened by scout or critic; jitter, afterpulsing, DCR distribution and test conditions are unknown.
5. Market-rule exposure at Artilux not resolved (see below).

## Market status
Neither scout nor critic found a Ge-on-Si SPAD that can be bought, sampled or ordered; hard rule 1 was not triggered on the public record. Nearest products: Artilux GeSi photodiode-based ToF sensors and linear-mode APDs, InGaAs/InP SPAD arrays, silicon SPAD depth sensors (Sony IMX459), TriEye's SWIR imager. Unresolved: Artilux's Explore family header lists "GeSi PD/APD/SPAD", specifications are by request only, and a "Nova GeSi SPAD Technology" white paper was not obtained; Sony and ST patent assignee searches were not run. GeQD (modules in development) and Xidian University (chip announced, no order route) are disclosed.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1 Improvement / usefulness | PDE 23.3 % vs 15 % at 1550 nm and 10 µm vs 25 µm pitch against InGaAs (HHI), but DCR 22.7 Mcps vs 87 kcps; no named application where it beats silicon at 940 nm |
| 2 Replacement difficulty | Same stacked-sensor architecture as silicon SPAD depth sensors; needs a 1300-1550 nm emitter, for which no low-cost flash product was found; a cooler may be needed |
| 3 Time to industry | TRL 4-5 (scout's estimate); no roadmap or sample date from Sony, TSMC or ST; scout concedes usable uncooled operation is not reached by 2030 at the rate shown |
| 4 Development cost | No cost figure in folder; germanium epitaxy, back-side illumination and Cu-Cu stacking are existing production steps, no new equipment |
| 5 Unit price at volume | Not measured; projections of "about 10 times cheaper than InGaAs" (GeQD, unvalidated model) and "one tenth to one hundredth" (Xidian, theoretical); cooled InGaAs modules about £20k per pixel and £100k per array (undated patent statement, search summary) |
| 6 Manufacturability | Arrays of about 20 000 pixels made on Sony 300 mm and TSMC 45 nm image-sensor processes; TSMC abstract gives 7.8 % wafer-scale DCR uniformity; no yield data |
| 7 Evidence quality | Three industrial groups plus Artilux (Nature 2024); primary paper unopened, Sony numbers from secondary sources; no reliability data; no data above 40 °C |
| 8 Incumbent's own roadmap | Room-temperature 3D-stacked InGaAs array at 87 kcps with telemetry to 100 m (EPFL/HHI 2026); Sony silicon part reported at 37 % PDE at 940 nm, ranging to 300 m (search summary) |
| 9 Market size and pull | No demand statement from a LiDAR or handset maker found; Luminar (1550 nm LiDAR) filed for Chapter 11 in December 2025; under-display SWIR sensing already met by a photodiode |
| 10 Open space | No product on sale; Sony, TSMC, ST, Artilux, GeQD and Xidian active; absence of products coincides with no identified demand |
| 11 Supply chain and regulation | no evidence in folder |

## Sources
- Primary (not opened by scout or critic): Yoshida et al. (Sony), IEDM 2025 paper 8-1: https://ieeexplore.ieee.org/abstract/document/11353519/
- Mynavi conference preview: https://news.mynavi.jp/techplus/article/iedm2025-3/
- Gu et al., "SWIR SPADs on Silicon Platforms", Chips 5, 42 (2026): https://doi.org/10.3390/chips5040042
- Artilux, Nature 627, 295 (2024): https://arxiv.org/abs/2407.10379
- STMicroelectronics / CEA-Leti, IISW 2023 R8.5: https://imagesensors.org/Past%20Workshops/2023%20Workshop/2023%20Papers/R85.pdf
- NTU/TSMC array, APL Photonics listing (not opened): https://doaj.org/article/f0b9760cea994b09a87d3d137efcda36
- IEDM 2026 programme (TSMC abstract, p. 33): https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
- Fraunhofer HHI InGaAs array poster: https://imagesensors.org/Past%20Workshops/2024%20ISSW/Posters/P1-03.pdf
- EPFL/HHI InGaAs 96 x 96 array: https://infoscience.epfl.ch/entities/publication/6ff8cb91-ab54-41a5-b06e-7800390f2697
- Sony IMX459: https://www.sony.eu/presscentre/sony-to-release-a-stacked-spad-depth-sensor-for-automotive-lidar-applications-an-industry-first
- Artilux products and news: https://www.artilux.ai/products/explore ; https://www.artilux.ai/resources/news ; QSPAD project: https://thequantuminsider.com/2026/11/17/quix-quantum-taiwanese-partners-photonic-detector-project/
- GeQD: https://geqd.de/en/technology
- Xidian University announcement: https://www.ncsti.gov.cn/kjdt/kjrd/202604/t20260401_242643.html
- Luminar Chapter 11: https://techcrunch.com/2025/12/15/lidar-maker-luminar-files-for-bankruptcy
- Patents: https://patents.google.com/patent/US12140707 ; https://patents.google.com/patent/US12507490B2/en ; https://patents.google.com/patent/US12256578B2/en
- Search-summary only, as disclosed in the folder: Itzler IISW 2019 slides (https://imagesensors.org/wp-content/uploads/2019/05/Mark_Itzler.pdf); Heriot-Watt DCR study (https://researchportal.hw.ac.uk/en/publications/decoupling-the-dark-count-rate-contributions-in-ge-on-si-single-p); Yole iPhone 14 Pro teardown (https://www.yolegroup.com/product/report/iphone-14-pro-under-display-proximity-sensor/); EE Times Japan (https://eetimes.itmedia.co.jp/ee/spv/2506/13/news063_2.html)
