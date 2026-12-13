# Polycrystalline perovskite direct-conversion X-ray flat-panel detectors on standard TFT backplanes - final summary

- **Slug:** `perovskite-direct-xray-fpd` | **Lane:** Sensing, imaging and displays | **Debate rounds:** 1 | **Critic's last verdict:** REJECT | **Outcome: REJECTED** - hard rule 1 (not on the market): CapeSym Imaging's Products page says it "currently offers perovskite-based panel X-ray imagers in limited quantities for evaluation"

Written by a neutral summariser from the files in this folder only; nothing new was searched. The debate stopped at the critic's REJECT, so there is no scout reply and the scout made no concessions; the claim below is the proposal's, as checked by the critic.

## Claim after debate
A lead-halide perovskite layer a few hundred micrometres thick, coated directly on an ordinary TFT backplane, gives a direct-conversion X-ray panel with charge sensitivity of 2.24 x 10^4 µC Gy⁻¹ cm⁻² (amorphous selenium: about 20) and a measured DQE(0) of 75.3 % on a 256 x 256 industrial backplane, against 78-80 % for commercial caesium-iodide panels ([Song 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10611698/)). The critic confirmed these numbers but found the device already offered for evaluation by a company.

## Replaces / complements
Would replace amorphous-selenium direct panels and compete with caesium-iodide (CsI) indirect panels in dynamic, dental and industrial imaging; complements CdTe/CZT detectors. Backplane and readout are unchanged.

## Advantage that survived scrutiny
- Sensitivity about 1000 times amorphous selenium, at radiography tube voltages (confirmed in Song 2023).
- Resolution near the pixel limit: 0.51 line pairs per pixel at 150 µm pitch; 4.3 lp/mm at 100 µm pitch (BOE, read from a line-pair card); 6 lp/mm at 508 ppi (Siemens/TNO).
- Panels made by a display maker (BOE, 1024 x 1024) and on a detector maker's backplane (iRay).

## Advantage that did not survive
- **DQE against CsI is parity, not a gain;** the 87.6 % figure is calculated for a single device. The beam quality of the 75.3 % measurement is not clearly stated.
- **21.8 lp/mm** in the primary paper is an object-plane figure at 5x magnification; the detector's sampling limit is about 4 lp/mm (critic's division).
- **Stability and sensitivity were quoted at different operating points** (2000 s test at 3.33 V/mm; sensitivity at 167 V/mm).
- **Dynamic imaging:** no panel-level lag, ghosting or dark-current data; the primary paper runs at 200 ms per frame.
- **RoHS:** the proposal said lead is exempt pending renewal; the Commission's consultants declined to recommend renewal for lead in perovskite detectors, and a revocation request was in consultation in 2026.
- **OEM programme:** PEROXIS closed in December 2023 at 5 x 5 cm demonstrators; no successor found.

These points were raised by the critic and not answered.

## Path to industry and timeline
Proposal: TRL 4-5; full-size engineering panels 2027-2028; first industrial, security, veterinary or dental products 2028-2030; hospital radiography after 2030. Largest direct-conversion imaging panel found is about 10 x 10 cm against 35 x 43 cm needed. The critic's fallback view, had the market rule not applied, was UNSATISFIED.

**Nearest surviving narrower claim:** none identified in the debate.

## Remaining risks (ranked)
1. Already offered for evaluation (the deciding point).
2. Legal status of lead in perovskite detectors in the EU for 2028-2030.
3. No lag, ghosting or realistic stress data at panel level.
4. Area scaling and yield (cracking, film defects, "black noise spots").
5. Competing routes: CsI on IGZO/CMOS; the ITRI/InnoCare 14 x 17 inch perovskite scintillator panel; CdTe/CZT.

## Market status
CapeSym Imaging (Natick, Massachusetts) lists "Perovskite-Based Flat Panel X-Ray Imagers" on its Products page as currently offered "in limited quantities for evaluation", with a sales contact. Its own paper describes blade-coated polycrystalline MAPbI3 and CsPbBr3 films, 200 µm thick, on a 512 x 512 amorphous-silicon TFT array, with more than 100 detectors made. The scout's market check did not find this. Not established by the critic: price, datasheet, model number, a completed sale, or whether evaluation units are paid; the page is undated. The critic flagged that free loan units would need the orchestrator's ruling; no ruling is in this folder. No second purchasable product was found in English, Chinese, Japanese or Korean searches.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1 Improvement / usefulness | Sensitivity 2.24 x 10^4 vs about 20 µC Gy⁻¹ cm⁻² (a-Se); DQE(0) 75.3 % vs 78-80 % (CsI), parity; resolution 0.51 lp/pixel against a 0.56 limit; dose-reduction figures are authors' estimates on lab rigs |
| 2 Replacement difficulty | Unmodified a-Si or IGZO TFT backplanes and catalogue readout chips; replaces the CsI evaporation step; hospital use needs medical clearance |
| 3 Time to industry | TRL 4-5 (scout's estimate); scout's timeline is first non-medical products 2028-2030; industrial interest since 2017 without a product from Samsung or Siemens |
| 4 Development cost | No cost figure in folder; coating equipment types known from displays and perovskite photovoltaics; PEROXIS was about EUR 6 million |
| 5 Unit price at volume | No panel cost figure; scout infers lower cost from removing photodiode and scintillator; only numbers are bulk-crystal costs (CZT USD 0.9-1.2 per cm³ vs projected below USD 0.3 for perovskite) |
| 6 Manufacturability | Blade, spray and soft-sinter routes on standard backplanes; largest panel about 10 x 10 cm with visible defects; review cites 83 % fracture/delamination without adhesive interlayer, 9 % with it |
| 7 Evidence quality | Several groups and companies (HUST/iRay, BOE, Jilin, Siemens/TNO, CapeSym with over 100 detectors and 240-420 days of sensitivity data); no lag, ghosting, 85 °C/85 % or kGy-dose panel data |
| 8 Incumbent's own roadmap | CsI panels on IGZO at 99 µm pitch are catalogue items, CMOS panels above them; CdTe/CZT photon-counting detectors shipping |
| 9 Market size and pull | Siemens Healthineers names radiography, fluoroscopy, angiography, mammography; a market-research page quotes USD 70-98 million for 2025 without naming a product |
| 10 Open space | Not open: CapeSym offers evaluation units; Perotech, Clarity Sensors, Siemens, BOE and Samsung have prototypes |
| 11 Supply chain and regulation | Contains lead; consultants declined to recommend renewing the RoHS exemption for lead in perovskite detectors; revocation request for entry 1 in consultation in 2026; medical clearance for hospital use |

## Sources
- Primary: Han et al., Nature Communications 17, 12240 (2026): https://doi.org/10.1038/s41467-026-79831-9
- Song et al., Nature Communications 14, 6865 (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10611698/
- BOE, SID 2025 Digest 99-3: https://sid.org/Portals/sid/Files/SID-Digest/docs/99-3.pdf
- Holst Centre (Siemens Healthineers / TNO): https://holstcentre.com/insights/news/next-generation-x-ray-technology/
- PEROXIS: https://cea.fr/cea-tech/leti/english/Pages/Leti/Projects%20supported/PEROXIS.aspx ; https://cordis.europa.eu/project/id/871336/reporting
- Song et al., Frontiers of Optoelectronics 17, 32 (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC11427676/
- Li et al., Materials Futures 5, 032103 (2026): https://iopscience.iop.org/article/10.1088/2752-5724/ae726c
- Biophysics Reviews 2025: https://pmc.ncbi.nlm.nih.gov/articles/PMC11756926/
- CapeSym Imaging products page: https://www.capesymimaging.com/products ; research page: https://www.capesymimaging.com/research-portfolio
- Dunham, Motakef, Datta (CapeSym), Adv. Mater. Technol., Dec 2025: https://pmc.ncbi.nlm.nih.gov/articles/PMC13290278/
- Pack 21 consultant report (RoHS): https://www.scycle.info/wp-content/uploads/2023/05/RoHS-26_Pack-21_Final-Report_amended-low.pdf
- Öko-Institut 2026 consultation: https://rohs.exemptions.oeko.info/exemption-consultations/2026-consultation-1
- IPC-1752B Appendix B, Feb 2026: https://www.electronics.org/media/12018/download
- ITRI perovskite scintillator panel: https://www.itri.org.tw/english/ListStyle.aspx?DisplayStyle=01_content&SiteID=1&MmmID=1217776043317126222&MGID=1255026115332563121
- Detection Technology X-Panel 3030z brochure: https://www.deetee.com/wp-content/uploads/Detection-Technology-X-Panel-3030z-FDM-TG-X-IGZO-TFT-X-ray-flat-panel-detector-brochure.pdf
- Mordor Intelligence report page: https://www.mordorintelligence.com/industry-reports/perovskite-x-ray-imaging-detectors-market
- Perotech: https://giving.unc.edu/stories/unc-chapel-hill-startup-disrupts-x-ray-imaging ; Clarity Sensors: https://www.enterprise.cam.ac.uk/case-studies/clarity-sensors-enabling-low-dose-ct-scans-for-preventative-disease-screening/
- Abstract-only or search-summary, as disclosed in the folder: He et al., Nature Photonics 2024 (https://doi.org/10.1038/s41566-024-01506-y); Adv. Funct. Mater. 2026 ghosting figure (https://advanced.onlinelibrary.wiley.com/doi/10.1002/adfm.202504208)
