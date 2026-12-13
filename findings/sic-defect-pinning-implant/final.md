# High-energy light-ion implantation (H+ / He+) of SiC epitaxial wafers to stop bipolar degradation - final summary

- **Slug:** `sic-defect-pinning-implant` | **Lane:** Power electronics (device process / reliability) | **Debate rounds:** 1 (critique only, no scout reply) | **Critic's last verdict:** REJECT | **Outcome: REJECTED** on hard rule 1 (the implant is offered as a paid contract service by its originators)

## Claim after debate
Rejected; the claim stands as proposed and was not revised, since the debate stopped at the critique. As proposed: one MeV-class proton or helium implant into a standard SiC epitaxial wafer before device processing (about 0.96 MeV H+ or 3.6 MeV He+ for a 10 µm layer) suppresses the stacking-fault growth behind bipolar degradation, with expanded stacking-fault density reaching zero under some conditions after 425 A/cm2 pulsed stress for 2 h ([JSAP Rev. 2025](https://doi.org/10.11470/jsaprev.250424)).

## Replaces / complements
Would complement recombination-enhancing buffer layers and low-defect substrates plus body-diode screening, and could remove the need for SBD-embedded MOSFET cells in new designs.

## Advantage that survived scrutiny
- The critic confirmed the 2022 diode result against the full text: 4-inch wafer, 10 µm epitaxy, doses 10^12 to 10^16 cm-2, 212.5 A/cm2 for 2 h, current-voltage curve almost unchanged at 10^12 cm-2, cost expected "similar to" aluminium implantation ([Sci. Rep. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9637098/)).
- Tool availability, flagged as unverified by the scout, was resolved in the candidate's favour: SHI-ATEX runs a proton and helium line at 260-2400 keV for 6 / 8 / 12-inch wafers ([SHI-ATEX PDF](https://www.shi-atex.com/wp/wp-content/uploads/2025/08/SHI-ATEX_Business_introduction.pdf)).
- The critic stated the candidate "does not fail on technical grounds".

## Advantage that did not survive
- **Not on the market.** On 30 November 2026 Tokyo Electron Device, SHI-ATEX and ITES began providing the "Zero SSF contract platform service", built on SHI-ATEX's proton implantation (SF-KHII), with paid sample evaluation and a quotation form ([TED release](https://www.teldevice.co.jp/pro_info/2026/press_261130.php); [service page](https://www.inrevium.com/general/sic-latent-defect-visualization)). SHI had advertised SF-KHII irradiation services since February 2026 ([SHI notice](https://www.shi.co.jp/english/info/2026/6kgpsq0000003yy1.html)). The proposal's statement that no service page exists was wrong.
- **"Any SiC fab could adopt it."** SHI-ATEX lists patent JP 2024-018648 A under SF-KHII ([patent list](https://www.shi-atex.com/research/)); a licence or design-around would be needed. Claim scope was not checked.
- **Depth of evidence.** The 2022 result rests on three stressed diodes per condition. The Mitsubishi study of about 4,000 MOSFET chips was not opened by scout or critic.

## Path to industry and timeline
Not tested in debate. The scout estimated TRL 4-5 and first products in 2029-2030. The service launch shows the originators are already commercialising; the critic notes it is framed as verification for device developers, with an intention to extend to mass-production process verification.

## Remaining risks (ranked)
Open questions the critic recorded, not decisive for the verdict:
1. Mechanism unresolved (dislocation pinning, carrier-lifetime reduction or carbon vacancies); dose windows depend on it.
2. Thin statistics; no qualification-style reliability data on implanted product-grade die.
3. Side effects reported by ITES (new nucleation sites, lasting luminescence loss), abstract only.
4. Soitec SmartSiC as a rival delivering the same benefit.
5. Licence position.

## Market status
On the market as a paid contract service, which hard rule 1 names explicitly. Limits recorded by the critic: no price, wafer diameter or volume is published; the TED page loaded with corrupted encoding, so wording was taken from the [Nikkei copy](https://www.nikkei.com/article/DGXZRSP715943_Q6A131C2000000/) and the service page; no SiC device on sale was found that declares the implant. Soitec SmartSiC was judged a different product (the implant is a by-product of layer transfer) and not a ground for rejection by itself.

**Nearest surviving narrower claim:** none identified in the debate.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1. Improvement / usefulness | Stacking-fault expansion suppressed in PiN diodes (zero under some conditions at 425 A/cm2, 2 h); -85% forward-voltage drift at 800 A/cm2 (Nissin / UT Austin record). Scout: a reliability and cost-of-quality gain, no like-for-like against a modern buffer layer |
| 2. Replacement difficulty | Blanket maskless implant on the incoming epi wafer, no design change; works only after epitaxy and before device processing |
| 3. Time to industry | Paid contract service launched 30 November 2026; scout's product estimate was 2029-2030 |
| 4. Development cost | Existing SHI-ATEX tandem line handles 6 / 8 / 12-inch wafers; the 7.9 MeV backside variant needs a tandem accelerator; no cost figure in folder |
| 5. Unit price at volume | Authors expect cost "similar to Al implantation"; not a costed figure; service price not published |
| 6. Manufacturability | One implant followed by the existing 1600 °C anneal; front-side energy grows with epitaxial thickness |
| 7. Evidence quality | Three stressed diodes per condition (2022); about 4,000 MOSFET chips at Mitsubishi Electric from an abstract only; mechanism unresolved |
| 8. Incumbent's own roadmap | Buffer layers, screening and SBD-embedded MOSFETs in production; Wolfspeed reports no bipolar degradation at 10 kV; SmartSiC in customer qualification |
| 9. Market size and pull | Buyers are SiC device makers; problem grows with voltage class; no market size or saving quantified |
| 10. Open space | Originator holds patent and trademark and sells the service; SmartSiC is a rival route |
| 11. Supply chain and regulation | no evidence in folder |

## Sources
- Primary: https://doi.org/10.11470/jsaprev.250424 (critic could load only the abstract: https://www.jstage.jst.go.jp/article/jsaprev/2025/0/2025_250424/_article/-char/en)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9637098/
- https://iopscience.iop.org/article/10.35848/1882-0786/acb585 (abstract only)
- Mitsubishi Electric: https://www.scientific.net/KEM.1021.7 ; https://www.scientific.net/SSP.376.33 (full texts not opened)
- Nissin / UT Austin: https://scholarworks.sjsu.edu/faculty_rsca/6515/ ; https://scholarworks.sjsu.edu/faculty_rsca/6719
- https://compoundsemiconductor.net/article/124281/SiC_Enhancing_reliability_with_ion_implantation
- Side effects and mechanism: https://www.scientific.net/MSF.1190.1 ; https://www.scientific.net/MSF.1190.49 (abstracts via search)
- Service: https://www.teldevice.co.jp/pro_info/2026/press_261130.php ; https://www.nikkei.com/article/DGXZRSP715943_Q6A131C2000000/ ; https://www.inrevium.com/general/sic-latent-defect-visualization ; https://www.shi.co.jp/english/info/2026/6kgpsq0000003yy1.html ; https://www.iitvillach2026.com/partners/
- SHI-ATEX: https://www.shi-atex.com/wp/wp-content/uploads/2025/08/SHI-ATEX_Business_introduction.pdf ; https://www.shi-atex.com/research/
- SmartSiC: https://eepower.com/technical-articles/fighting-bipolar-degradation-with-high-performance-sic-substrates/ ; https://www.vde-verlag.de/proceedings-en/566541201.html ; https://www.eejournal.com/industry_news/stmicroelectronics-and-soitec-cooperate-on-sic-substrate-manufacturing-technology/
- Wolfspeed: https://www.wolfspeed.com/company/news-events/news/wolfspeed-introduces-industrys-first-commercially-available-10000v-silicon-carbide-power-mosfet/
