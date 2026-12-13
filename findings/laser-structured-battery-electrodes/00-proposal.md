# Roll-to-roll ultrafast-laser structuring of lithium-ion battery electrodes

- **Slug:** `laser-structured-battery-electrodes`
- **Lane:** Lasers and laser processing
- **Primary paper:** R. J. Tancin et al. (NREL with partners), "Demonstration of and future perspective on scaling ultrafast-laser-ablation microstructuring of Li-ion battery electrodes to roll-to-roll production and large-format cells", *EES Batteries*, 2025, issue 6, DOI 10.1039/d5eb00149h, <https://pubs.rsc.org/en/content/articlelanding/2025/eb/d5eb00149h>. **Access note:** the publisher's site returned HTTP 403 to my fetches, so I did not read the full text. Numbers attributed to this paper below come from its abstract and from search-engine extracts of the open-access HTML, and are marked "abstract / extract, full text not verified".
- **Supporting sources:**
  - A. Meyer, P. Zhu, A. Smith, W. Pfleging (KIT), "Gaining a New Technological Readiness Level for Laser-Structured Electrodes in High-Capacity Lithium-Ion Pouch Cells", *Batteries* 9, 548 (2023), <https://doi.org/10.3390/batteries9110548> (read).
  - Y. Sterzl, W. Pfleging (KIT), "Optimizing Structural Patterns for 3D Electrodes in Lithium-Ion Batteries for Enhanced Fast-Charging Capability and Reduced Lithium Plating", *Batteries* 10, 160 (2024), <https://doi.org/10.3390/batteries10050160> (read).
  - M. Soldera et al., "Laser Processing for Energy Applications", review chapter in *Scaling of Laser Processing* (Springer, 2026), preprint <https://arxiv.org/abs/2611.21024> (battery sections 5.9, 5.10 and outlook read).
  - Y. Sterzl et al. (KIT), "Roll-to-roll ultrafast laser structuring of electrodes for high-power 4690 cylindrical lithium-ion battery cells", Proc. SPIE Photonics West 2026, DOI 10.1117/12.3080708, record at <https://publikationen.bibliothek.kit.edu/1000193836> (abstract read).
  - L. Hille et al. (TU Munich), "Picosecond laser structuring of graphite anodes - Ablation characteristics and process scaling", *J. Laser Appl.* 35 (2023), <https://doi.org/10.2351/7.0001087> (abstract seen only through a search extract; not verified).
  - ASME news article on the NREL "BatMan" project, 28 March 2024, <https://www.asme.org/topics-resources/content/batman-s-breakthrough-in-ev-battery-manufacturing> (read).
  - Fraunhofer ILT press release on the NextGenBat roll-to-roll multi-beam system, 3 February 2023, <https://ilt.fraunhofer.de/en/press/press-releases/2023/2-3-nextgenbat-mobile-energystoragesystems.html> (read).

## One-sentence claim
Cutting a pattern of roughly 35-60 µm wide channels into finished battery electrode coatings with an ultrashort-pulse laser, in line on the existing roll-to-roll coating line, lets thick (about 4 mAh/cm²) electrodes charge about 3.6 times faster to 80 % state of charge and has given a roughly three-fold cycle-life gain in 15-20 Ah pouch cells, for a modelled added manufacturing cost of about $1.3-2 per kWh (about 2 %).

## What it is
A lithium-ion electrode is a porous coating (graphite on copper foil for the anode, a metal oxide on aluminium foil for the cathode) soaked with liquid electrolyte. During charging, lithium ions have to travel through the winding pores of the coating. The thicker and denser the coating, the more energy the cell stores, but the longer and more winding the ion path. If ions cannot get in fast enough, metallic lithium deposits on the anode surface ("lithium plating"), which destroys capacity and is a safety problem. This is the main reason high-energy cells charge slowly.

Laser structuring removes a small fraction of the coating in a regular pattern of lines, grids or holes that reach down toward the metal foil. These channels act as straight "highways" filled with electrolyte, so ions reach the bottom of the coating directly. The laser is an ultrashort-pulse (USP) laser, meaning pulses of femtoseconds to picoseconds; such pulses evaporate material with almost no heat damage to the neighbouring particles or the foil. The step sits after coating, drying and calendering (the rolling step that compresses the coating) and before the electrode is slit and assembled, so it is an add-on station on a moving web rather than a new process chain.

What is new in 2023-2026 is not the idea, which dates from the 2010s, but the scale: roll-to-roll (R2R) processing of hundreds of metres of double-sided electrode and assembly into cells of the size used in vehicles.

## What it replaces or complements
It **complements** the standard electrode line (slot-die coating, drying, calendering) used by every cell maker, and it **replaces** the usual ways of buying fast charging:

- Thinner, lower-loading electrodes, which charge faster but lower the energy density of the cell because more foil and separator are needed per unit of stored energy. The review chapter notes that the thick-electrode concept could raise cell-level energy density by 20-30 % but is held back by ion transport, which structuring is meant to fix (<https://arxiv.org/abs/2611.21024>, outlook section).
- Long electrolyte filling and soaking steps for thick, dense electrodes.

Alternative ways to make the same channels (mechanical embossing, printing, templating) have been studied only at lab scale according to the same review (section 5.10).

## Advantage
| Metric | Incumbent today (unstructured electrode) | This innovation (as measured) | Conditions | Source |
|---|---|---|---|---|
| Time to 80 % state of charge | 85.57 min (80 % reached only at 1C) | 24.07 min at 2C, a factor of 3.6 | Graphite anode 4.3 mAh/cm², line pattern 300 µm pitch, lab full cells; anode only structured | <https://doi.org/10.3390/batteries10050160> |
| Onset of lithium plating | from 1C | from 3C (line pattern) | Same study, detected from voltage relaxation | <https://doi.org/10.3390/batteries10050160> |
| Ionic resistance of the anode | 30.0 Ω cm² | 21.0-23.7 Ω cm² | Symmetric cells, impedance spectroscopy | <https://doi.org/10.3390/batteries10050160> |
| Cycle life at 1C | 80 % capacity after 96, 117, 123 cycles (3 cells) | 89 % capacity after 350 cycles (2 cells); abstract states "three-fold" | 15-20 Ah pouch cells, NMC 622 / graphite, about 4 mAh/cm², both electrodes line-structured R2R | <https://doi.org/10.3390/batteries9110548> |
| Capacity kept from C/10 to 3C | 20 % (about 20 Ah to 4 Ah) | 31 % in the paper's own summary (about 15 Ah to 10 Ah) | Same 15-20 Ah cells | <https://doi.org/10.3390/batteries9110548> |
| Capacity accepted during 6C charge | baseline | more than 30 % more | 27 Ah prismatic cells, 700 m double-sided graphite anode structured R2R, NMC 111 cathode | Primary paper (abstract / extract, full text not verified) |
| Electrolyte soaking time | baseline | at least 60 % shorter | Same 27 Ah cells | Primary paper (abstract / extract, full text not verified) |
| Added manufacturing cost | 0 | about $1.3/kWh (about 2 %), modelled; an independent TU Munich estimate is about $1.96/kWh | Techno-economic models, not factory data | Primary paper abstract; <https://doi.org/10.2351/7.0001087> (not verified) |

Costs of the method, measured in the same papers:

| Penalty | Value | Source |
|---|---|---|
| Coating removed (mass loss) | 9.7-12.4 % for anode patterns; 8.9 % anode and 22.3 % cathode in the 20 Ah study | <https://doi.org/10.3390/batteries10050160>, <https://doi.org/10.3390/batteries9110548> |
| Cell capacity when both electrodes are structured | about 20.4 Ah falls to about 15.4 Ah | <https://doi.org/10.3390/batteries9110548> |
| Energy density | about 6 % lower for 11 % anode mass loss (authors' extrapolation to an 80 Ah pouch cell) | <https://doi.org/10.3390/batteries10050160> |

My inference, not a measured result: the sensible product is an anode-only structure with around 10 % anode mass loss on a thicker electrode, which trades a few percent of energy density for 2-3 times faster charging and longer life. Structuring the cathode as well, as in the 20 Ah study, costs too much capacity.

## Why it matters
Buyers are cell manufacturers and the machine builders that supply their electrode lines. Their problem is that fast charging and high energy density pull the electrode design in opposite directions, and that electrolyte filling and soaking is a slow, capital-intensive step. A drop-in laser station addresses both without changing the cell chemistry, which avoids requalifying materials. The life gain also matters for stationary storage and for high-power cells; KIT's 2026 work targets large cylindrical 4690 cells with a commercial lithium iron phosphate electrode (<https://publikationen.bibliothek.kit.edu/1000193836>).

## Path to industry by ~2030
- **Current maturity (TRL estimate and why):** TRL 5-6. KIT claims TRL 6 on the basis of R2R structuring and 15-20 Ah pouch cells (<https://doi.org/10.3390/batteries9110548>); the 2026 review says TRL 5 and that "transfer to pilot plants" is the subject of current work (<https://arxiv.org/abs/2611.21024>). NREL structured 700 m of anode and built 27 Ah cells with an industrial battery maker (Clarios) and a laser maker (Amplitude) as partners (<https://www.asme.org/topics-resources/content/batman-s-breakthrough-in-ev-battery-manufacturing>). KIT's own 2026 abstract still says the benefits are demonstrated "at the laboratory level".
- **What still has to be shown:**
  1. Throughput. The NREL line ran at about a third of a metre per minute, while the primary paper takes 50 m/min as the state-of-the-art web speed and the ASME article quotes 100-200 m/min (<https://www.asme.org/topics-resources/content/batman-s-breakthrough-in-ev-battery-manufacturing>). That is a gap of two to three orders of magnitude. Closing it needs kilowatt-class USP power split into many beams (TU Munich abstract, <https://doi.org/10.2351/7.0001087>, not verified), polygon scanners reaching 800-1000 m/s scan speed, and burst-mode ablation, which has given 2.5 to 5 times higher ablation rates (review, section 5.10).
  2. Full-width processing at speed with registration between the two sides of the web.
  3. Removal and reuse of the ablated dust, which is about 10 % of the anode material.
  4. Long cycle-life and safety data on large cells from more than a handful of samples.
- **Who could industrialise it:** USP laser makers and battery machine builders together with a cell maker. Named participants in public projects so far are Amplitude and Clarios (NREL BatMan), Pulsar Photonics with a 24-beam optics module on a 300 mm web (Fraunhofer ILT, <https://ilt.fraunhofer.de/en/press/press-releases/2023/2-3-nextgenbat-mobile-energystoragesystems.html>), and EdgeWave, whose 300 W femtosecond laser KIT uses (<https://doi.org/10.3390/batteries10050160>).
- **Fit with existing manufacturing:** Good. It is a non-contact station on the existing web between calendering and slitting; lasers are already used on these lines for notching and cutting. No new materials, no change to cell assembly. NREL's project lead said the engineering "could take 1 to 2 years from a company's commitment" (ASME article, 2024).
- **Rough timeline (my estimate):** 2026-2027 multi-beam, kilowatt-class demonstrators at metres per minute; 2027-2028 pilot line at a cell maker at 10 m/min or more on a premium fast-charge cell; 2029-2030 first production line, most likely anode only and on a lower-volume product (high-power or premium cells) before mainstream lines.

## Market check
| Searched for | Found | Purchasable today? | Link |
|---|---|---|---|
| "laser structured electrodes" with "series production" / "commercially available", 2026 | Only academic and institute sources; 2026 review states pilot-plant transfer is still research | No | <https://arxiv.org/abs/2611.21024> |
| Arbor Battery Innovations / Arbor Batteries (University of Michigan spin-out, 2023) | Website describes a patented 3D electrode architecture, "TRL 5", cells up to 20 Ah, a roll-to-roll demonstration, and a contact form. No product, price, licence terms or named customer | No sellable product found (spin-out, disclosed) | <https://arborbatteries-com.pages.dev/technologies> |
| TRUMPF battery pages; Coherent, Laserax, Manz, 4JET, LG Energy Solution, CATL with "electrode structuring" | TRUMPF lists cutting, welding, marking, cleaning and a generic mention of "structuring"; no electrode-structuring system found. Nothing found for the others | Not found | <https://www.trumpf.com/en_GB/solutions/industries/automotive/e-mobility/battery-cells-and-modules/> |
| Pulsar Photonics multi-beam optics | 24-beam "MultiBeamMultiScanner" built for the Fraunhofer research line; 2023 release says the company was "still looking for partners and applications" | General-purpose multi-beam optics are a component, not the electrode process; no electrode-structuring product found | <https://ilt.fraunhofer.de/en/press/press-releases/2023/2-3-nextgenbat-mobile-energystoragesystems.html> |
| Chinese equipment makers, in Chinese (electrode laser pore-forming equipment, orders, fast charge) | Delong Laser reports orders for an electrode scoring / insulation machine and customer trials of an ultrafast electrode-cutting machine; Hymson, Yifi and Lyric results concern drying, tabs and cutting. No pore-forming or structuring machine with orders found | Not found | <https://news.metal.com/newscontent/103388306> |
| Wired Co., Ltd. (Niigata, Japan; co-author of a 2023 paper on a roll-to-roll laser machine for through-holed electrodes at 100,000 holes/s) | **Nearest thing on the market.** The company offers trial and contract laser perforation of about 10 µm through-holes on its own roll-to-roll machine and builds custom machines on request. Its site does not list battery electrodes as a perforation target | **Partly: see conclusion** | <https://wired.jp.net>, <https://doi.org/10.1088/2631-7990/acd917> |
| Research tools used in the papers | KIT used a commercial laser patterning tool (M-SOLV MSV203, per a search extract of a KIT paper) and EdgeWave lasers. These are general micromachining tools running at lab throughput | Yes, as general lab tools, not as a production process | <https://doi.org/10.3390/batteries10050160> |

**Conclusion:** I found no production machine, no foundry-style service and no commercial cell that uses ultrafast-laser channel structuring of coated electrodes at production web speed. Every building block (USP lasers, scanners, multi-beam optics, lab patterning tools) can be bought, which is why the path is believable, but the integrated process at line speed does not exist as a product.

The honest weak point of this check is Wired Co. It sells contract laser perforation and custom roll-to-roll machines, and its academic partners have published through-holed battery electrodes. I judge this to be a different process: it punches about 10 µm holes through the whole electrode including the metal foil (developed for current-collector perforation and pre-doping of lithium-ion capacitors), not blind channels in the coating that leave the foil intact, and I found no evidence it is sold or used for fast-charge electrode structuring in lithium-ion cells. A critic applying hard rule 1 strictly should test this point; I could not confirm from the company what it would accept as an order. Company product pages were also searched in English and Chinese only through a search engine, not vendor by vendor, so an unlisted offering is possible.

## Known weaknesses
1. **Throughput gap of 150 times or more.** Demonstrated about 0.33 m/min against 50 m/min or more needed. The scaling arguments (kilowatt lasers, multi-beam, polygon scanners, bursts) are each shown separately, but no one has published them combined at line speed.
2. **Market rule exposure.** Wired Co.'s contract perforation service and custom machines (above), and a spin-out (Arbor) whose commercial terms I could not see.
3. **Primary paper not read in full.** The publisher blocked access; the 6C and soaking-time numbers rest on search extracts. The NREL pages that could confirm them (nrel.gov) are outside this session's allowed network.
4. **It removes paid-for active material.** About 10 % of the anode coating becomes dust, costing about 6 % energy density; structuring both electrodes cost about a quarter of the capacity in the 20 Ah study.
5. **Thin evidence at cell scale.** The 20 Ah study has 2 structured and 3 reference cells, the reference cells aged unusually fast (80 % after about 100 cycles), and the paper has internal inconsistencies in loading and cycle counts.
6. **Not a new idea.** The concept is more than a decade old and has not been adopted; the claim rests on the 2023-2026 scale-up results and on kilowatt-class USP lasers now existing, not on new physics.
7. **Competing routes to fast charging** (silicon-containing anodes, electrolyte additives, embossing or templating of the wet coating) may reach the same goal without a laser station.
8. **Battery-industry investment risk.** A 2026 Chinese disclosure found in the market search reports battery laser-equipment projects paused or cancelled for customer funding reasons (<https://epaper.cs.com.cn/zgzqb/images/2026-06/24/B035/zqB03524.pdf>, seen through a search extract only).

## Candidates considered and dropped
| Candidate | Reason dropped | Link |
|---|---|---|
| Laser slicing of GaN substrates for substrate reuse in vertical GaN power devices (Nagoya / Hamamatsu / MIRISE, 2024) | Fails market rule: DISCO announced a GaN-optimised KABRA laser slicing process (2023) and the DKL7640 automatic laser saw for GaN wafers (December 2024) | <https://doi.org/10.35848/1882-0786/ad269d>, <https://www.disco.co.jp/eg/news/corp/20241210_1.html> |
| High-brightness photonic-crystal surface-emitting lasers (50 W single-mode continuous wave from one chip) as a replacement for fibre and disk lasers | Kilowatt-class output needed for cutting is not shown, so 2030 is doubtful; lower-power PCSELs are being commercialised by several companies, which exposes it to the market rule (product availability not verified) | <https://pmc.ncbi.nlm.nih.gov/articles/PMC10284696/>, <https://optics.org/news/vector-photonics-set-to-commercialize-its-pcsel-semiconductor-lasers> |
| Two-step-absorption 3D laser nanoprinting with a 405 nm continuous-wave diode instead of a femtosecond laser | No commercial printer found, but the primary paper is from 2021 (recency rule), the market for such printers is small, and later work is still improving writing speed | <https://www.nature.com/articles/s41566-021-00906-8>, <https://www.pubmed.gov/37582017/> |
| Deep-ultraviolet (274 nm) AlGaN laser diodes as a replacement for frequency-converted solid-state and gas lasers | Asahi Kasei announced sample shipment for 2025 and commercialisation for 2026, so it is likely on the market or about to be; no lifetime data found | <https://www.asahi-kasei.com/news/2022/e221125.html> |
| Mamyshev-oscillator femtosecond fibre lasers (megawatt peak power without a separate amplifier) | No product found, but the authors themselves cite practical issues (starting, stability) and the advantage over existing amplified fibre lasers is a cost saving I could not quantify | <https://opg.optica.org/OL/abstract.cfm?uri=ol-47-4-762> |
| Laser annealing to activate implanted dopants in silicon carbide without a carbon cap and 1700 °C furnace | Published results show surface damage and conversion to other crystal forms; no recent paper showing device-grade activation found | <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6829506/> |
