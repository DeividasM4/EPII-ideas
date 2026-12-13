# Multipass optical parametric amplifier with idler rejection and re-timing on every pass - final summary

- **Slug:** `multipass-opa` | **Lane:** Lasers and laser processing | **Debate rounds:** 2 | **Critic's last verdict:** UNSATISFIED | **Outcome: WITHDRAWN** by the scout in reply 2 - hard rule 1 passed, but no advantage over any product was measured and no believable industrial path by 2030 was shown (hard rule 2).

This summary was written by a neutral summariser from the files in this folder only. Nothing here was re-checked against the sources.

## Claim after debate
Withdrawn. The claim as it stood at the end: multipass, idler-rejecting parametric amplification is a real, replicated laboratory advance in conversion efficiency for pulses of about 150 fs and shorter at pump powers up to about 5 W. It is not shown to give an industrial advantage by 2030.

The claim was narrowed once before withdrawal. Round 1 reduced "32-43 % against 9-12 % for commercial OPAs" to a PPLN gain stage replacing the power-amplifier module in MHz-rate sources up to about 1.5 W, tunable 1.4-1.85 µm at about 25-29 % efficiency. Round 2 removed that as well.

## Replaces / complements
Originally: the amplification stages in commercial femtosecond OPAs (Light Conversion ORPHEUS, Amplitude Mango, Class 5 White Dwarf). After round 1: the Stuttgart Instruments Alpha "HP" post-amplifier. After round 2: nothing identified.

## Advantage that survived scrutiny
- Efficiency figures confirmed against the papers: 32 % at 1.7 µm (Stuttgart, <https://doi.org/10.1038/s41586-025-09665-w>), 42.9 % at 1500 nm (DESY / Class 5, <https://arxiv.org/abs/2603.11880>), 42 % at 783 nm (Institut d'Optique / Amplitude, <https://arxiv.org/abs/2607.03092>). The critic counted five papers and found a later abstract reporting 55.7 % (search extract only).
- One same-conditions baseline: 2-3 times the signal of same-lab single-pass stages at 145 fs.
- A tunable version exists (1.4-1.85 µm, Thannheimer et al.).
- Hard rule 1: nothing purchasable found; the Alpha HP module predates the work (January 2023 flyer) and delivers an idler, so it is not this device. No company statement was obtained.
- Patent EP3798723: granted claims require two or more crystals and a time-shift of the idler; closed by the critic as an ordinary risk on a lay reading.

## Advantage that did not survive
- **Power.** No result above 5.1 W pump; the PPLN cell is damage-limited at 3.6-5.1 W; products take 8-80 W. No quantitative scaling argument.
- **3-4 times headline.** Restated to about 2 times signal-only against 1030 nm-pumped products and nil in total usable light, because the idler is discarded. When tunable, efficiency falls to about 25-29 % and rolls off above 1.7 µm.
- **Against the real incumbent.** The HP module gives up to 2 W from >7 W pump plus an idler; the multipass stage 1.5 W from 5.1 W. Signal efficiency is about equal at 350 fs and 1.5 ps.
- **Safe output.** 1.5 W is a damage-limit figure; at 2.8 W pump the output is "several hundred milliwatts", the range of the unamplified Alpha.
- **Buyer.** The 100 fs configurations are sold without the HP module; no unmet need found for 0.5-1.5 W at 1.4-1.85 µm under 150 fs.
- **Cheap diode seed.** Withdrawn for noise-sensitive uses (110 mW emitted with the seed blocked, an upper bound of about 12 %).
- "Three independent companies" was wrong: Light Conversion acquired Class 5 in May 2026.
- No price, lifetime (longest run 24 h), tolerance or enclosure evidence.

## Nearest surviving narrower claim
None as an industrial candidate. The round-1 narrowed claim was itself withdrawn. The microjoule variants (KTA, LBO) were examined separately and found to have the same gaps (no tuning, 0.17 W and about 1 W pump, no idler).

## Path to industry and timeline
Not established. The only party positioned to ship it is one small company (listed at 1-10 employees, search extract) with no stated product plan.

## Remaining risks (ranked)
1. Average-power ceiling.
2. No measured advantage against a product.
3. Loss of the idler.
4. Light Conversion has held idler elimination (patent, inventor on staff) since 2019 without shipping it; unexplained.
5. Freedom to operate in Germany and France, on a lay reading only.

## Market status
Not on the market. Nearest products: conventional multi-stage OPAs (ORPHEUS >9 % signal plus >4 % idler; ARGO up to 13 % plus 12 %; TOPAS-PRIME >25 % combined; Mango 12 %), multipass cells sold for pulse compression only, and the Alpha HP module.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1 Improvement / usefulness | 2-3x over same-lab single-pass stages at 145 fs; about 2x signal-only and nil in total light against 1030 nm-pumped products; about equal to the HP module at 350 fs / 1.5 ps; idler lost. |
| 2 Replacement difficulty | Same pump lasers, catalogue crystals, static cell of 11 x 5 x 5 cm; but the module it would replace is sold in configurations that use the idler or long pulses. |
| 3 Time to industry | Proposal put it at TRL 4; no packaged unit, no result above 5.1 W pump, no product plan found. |
| 4 Development cost | No figure in folder; no new material or fab; public grants named (ZIM, "KMU MIRSWEEP") without scope. |
| 5 Unit price at volume | No evidence in folder; no prices found for pump power classes or the HP module. |
| 6 Manufacturability | Cell losses 10-30 %; transmission 80-90 % depending on wavelength; coating compromises when tunable; DESY layout needs a translation stage per pass; PPLN damage from green-induced infrared absorption. |
| 7 Evidence quality | Replicated at three sites in three crystals (five papers per the critic); longest run 24 h on an open breadboard; two supporting papers are preprints. |
| 8 Incumbent's own roadmap | Light Conversion holds EP3798723, employs its inventor, owns Class 5, and still specifies >9 %; its microscopy sources give >2.5 W at 900 nm and >1.2 W at 1300 nm. |
| 9 Market size and pull | Instrument market; no size figure; surviving low-power segment unsized; no named unmet need. |
| 10 Open space | No vendor lists such a product (no demand shown either); company-linked work at Stuttgart Instruments, Class 5 / Light Conversion and Amplitude; two further patent filings. |
| 11 Supply chain and regulation | EP3798723 granted with unitary effect to 2040 (EP and LT family only); otherwise no evidence in folder. |

## Sources
- Primary paper, Nägele et al., *Nature* 647, 74-79 (2025): <https://doi.org/10.1038/s41586-025-09665-w>; copy: <https://www.pi4.uni-stuttgart.de/publications/files/2025_nature_ngele.pdf>
- Rajhans et al. (DESY / Class 5): <https://arxiv.org/abs/2603.11880>, <https://arxiv.org/html/2603.11880v1>
- Fayat et al. (Institut d'Optique / Amplitude): <https://arxiv.org/abs/2607.03092>, <https://arxiv.org/html/2607.03092v1>
- Kadriu et al., *Opt. Lett.* 51(1) (2026): <https://www.pi4.uni-stuttgart.de/publications/files/2026_optlett_kadriu.pdf>
- Thannheimer et al., *Opt. Lett.* 51(15), 4268 (2026): <https://www.pi4.uni-stuttgart.de/publications/files/2026_optlett_thannheimer.pdf>
- Kadriu et al., White-cell multipass OPA (search extract only): <https://pubmed.ncbi.nlm.nih.gov/42821912/>
- Schönberg et al. (abstract only): <https://arxiv.org/abs/2607.03192>
- University of Stuttgart release: <https://www.uni-stuttgart.de/en/university/news/all/Highly-efficient-and-compact/>
- Jansonas et al., Proc. SPIE 12577 (2023): <https://doi.org/10.1117/12.2675000>; preprint: <https://preprints.opticaopen.org/articles/preprint/Polarization-Based_Idler_Elimination_Enhancing_the_Efficiency_of_Optical_Parametric_Amplification/22179865>
- Patents: <https://patents.google.com/patent/EP3798723A1/en>, <https://patents.google.com/patent/EP3798723B1/en>, <https://patents.google.com/patent/US9280031>
- Light Conversion: <https://lightcon.com/product/orpheus-f-hybrid-opa>, <https://lightcon.com/products/orpheus-neo-opa/>, <https://lightcon.com/products/topas-prime-opa/>, <https://lightcon.com/products/microscopy-sources/>
- Class 5 Photonics: <https://www.class5photonics.com/>, <https://www.class5photonics.com/news/introducing-argo/>, <https://www.class5photonics.com/news/light-conversion-acquires-class-5-photonics-gmbh/>
- Amplitude: <https://amplitude-laser.com/add_ons/wavelength/mango/>, <https://amplitude-laser.com/wp-content/uploads/2023/08/Mango-rev-G.pdf>, <https://amplitude-laser.com/products_category/opa_and_opcpa_products/>
- Stuttgart Instruments: <https://s-instruments.com/>, <https://s-instruments.com/products/alpha/>, <https://s-instruments.com/products/primus/>, <https://s-instruments.com/assets/docs/alpha-datasheet.pdf>; 2023 flyer: <https://www.meetoptics.com/docs/Stuttgart%20Instruments/Flyer%20Alpha%20V03.pdf>; company size (search extract): <https://www.crunchbase.com/organization/stuttgart-instruments>
- APE AVUS: <https://www.ape-berlin.de/en/opa-optical-parametric-amplifier/>
- Trade coverage: <https://www.photonics.com/Articles/Researchers-Cut-the-Size-Bolster-the-Efficiency/a71681>; distributor article: <https://www.qd-china.com/en/news/detail/2603311411506>
- KTA 106 W amplifier (search extract): <https://opg.optica.org/ol/abstract.cfm?URI=ol-44-17-4287>
