# Lead-free InAs quantum-dot photodiodes for short-wave infrared image sensors on CMOS

- **Slug:** `lead-free-inas-qd-swir`
- **Lane:** Sensing, imaging and displays
- **Primary paper:** M. Chu, W. Song, J. H. Kim, ... S. Guerrieri, P. E. Malinowski (imec), "Wide-Dynamic-Range Lead-Free SWIR Image Sensors Based on InAs Thin-Film Quantum-Dot Photodiodes", *Sensors* 25(23), 7345 (Dec 2025). https://doi.org/10.3390/s25237345 (open access: https://pmc.ncbi.nlm.nih.gov/articles/PMC12694476/)
- **Supporting sources:**
  - imec press release on the first InAs QD image sensor, IEDM 2024 (16 Dec 2024): https://www.imec-int.com/en/press/imec-and-partners-unveil-swir-sensor-lead-free-quantum-dot-photodiodes
  - Shorter version of the primary paper at the 2025 International Image Sensor Workshop: https://imagesensors.org/papers/10.60928/kz3f-bsx4 (listed in search results; not opened by me)
  - W. Song et al. (imec), "RoHS-Compliant InAs CQD Photodiodes for SWIR Imaging", invited talk, MATSUS Spring 2026: https://www.nanoge.org/proceedings/MATSUSSpring26/692868d050ea410a937b2cf7
  - T. Kim, ..., G. Konstantatos (ICFO), "Ligand-Mediated Shape Engineering of SWIR InAs Colloidal Quantum Dots for Photodetector Applications", *Advanced Materials* 38, e74004 (2026): https://doi.org/10.1002/adma.74004 (open access: https://pmc.ncbi.nlm.nih.gov/articles/PMC13486143/)
  - Toronto (Sargent group) InAs QD photodiodes, PNAS 2023: https://www.pnas.org/doi/10.1073/pnas.2305327120 (abstract-level figures from a search summary; publisher page returned 403, so **not verified** by me)
  - Background (older than 2022 rule, cited as background only): Ghent University In(As,P) QD photodiodes to 1400 nm, *Advanced Science* 2022: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9189642/

## One-sentence claim
Replacing the lead sulfide (PbS) absorber in thin-film quantum-dot short-wave-infrared image sensors with indium arsenide (InAs) quantum dots gives a RoHS-compliant sensor that is built with the same spin-coat-on-CMOS process, and has already been shown as a 768 x 512, 5 µm-pitch imager with 28 % external quantum efficiency at 1200 nm and 83.5 dB dynamic range ([Chu et al. 2025](https://doi.org/10.3390/s25237345)) - the advantage is regulatory and market access, not raw performance, which is still below PbS.

## What it is
Short-wave infrared (SWIR, roughly 1000-2000 nm) light is invisible to silicon, whose sensitivity ends near 1100 nm. SWIR cameras therefore need a different absorber on top of, or bonded to, a silicon readout chip (ROIC, the CMOS circuit that collects and digitises the charge from each pixel).

A colloidal quantum dot (QD) is a semiconductor nanocrystal a few nanometres across, made in solution; its absorption edge is set by its size. A thin-film quantum-dot photodiode (QDPD) is a stack of a hole-transport layer, a ~100-200 nm film of QDs and an electron-transport layer plus a transparent top contact, deposited directly on the finished CMOS wafer. Because the film is spin-coated and the contacts are sputtered, no wafer bonding or bump bonding is needed and the pixel pitch is set by the CMOS, not by the absorber.

Today's QD SWIR sensors use PbS dots. The innovation is the same sensor architecture with InAs or In(As,P) dots, which contain no element restricted under the EU RoHS directive (Restriction of Hazardous Substances: lead, cadmium, mercury and others limited in electrical products). In the primary paper the stack is 15 nm hole-transport layer (sputtered), 200 nm InAs QD film (spin-coated), 20 nm electron-transport layer and 100 nm indium tin oxide, on a 0.13 µm-node ROIC with a three-transistor pixel and dual conversion gain ([Chu et al. 2025](https://doi.org/10.3390/s25237345)).

## What it replaces or complements
- **Replaces: PbS quantum-dot SWIR sensors.** Sold as cameras by onsemi (the Acuros line, from its 2024 acquisition of SWIR Vision Systems: https://www.onsemi.com/company/newsroom/news-and-insights/onsemi-enhances-intelligent-sensing-portfolio-with-acquisition-of-swir-vision-systems) and by Emberion (https://www.wevolver.com/article/quantum-dot-based-infrared-cameras-by-emberion-enabling-single-sensor-multi-wavelength-vision), and developed on 300 mm wafers by STMicroelectronics (https://www.imveurope.com/news/sts-quantum-dot-sensor-set-volume-swir-imaging). These are used in machine vision, laser beam profiling and defence.
- **Complements: InGaAs sensors** (e.g. Sony SenSWIR, Gpixel line-scan: https://www.vision-systems.com/cameras-accessories/image-sensors/article/55299358/gpixel-releases-new-swir-line-scan-sensor-series), which keep the high-performance end (about 75 % quantum efficiency at 1500 nm in the Gpixel example). InAs QDs would not displace them on performance.
- **Opens: consumer, automotive in-cabin and AR/VR SWIR sensing** (face recognition, eye tracking, vision through fog), which the imec/ams OSRAM consortium names as the target and for which lead is the stated barrier ([imec press release](https://www.imec-int.com/en/press/imec-and-partners-unveil-swir-sensor-lead-free-quantum-dot-photodiodes)).

## Advantage
| Metric | Incumbent today | This innovation (as measured) | Conditions | Source |
|---|---|---|---|---|
| Restricted substances in absorber | PbS: lead, restricted by RoHS; infrared detectors rely on a time-limited exemption (Annex IV point 1c) whose renewal recommendation covers industrial and medical use | InAs / In(As,P): no RoHS-restricted element | Regulatory status, not a measurement | [Chu 2025](https://doi.org/10.3390/s25237345); [Song 2026](https://www.nanoge.org/proceedings/MATSUSSpring26/692868d050ea410a937b2cf7); exemption: [Laser Components](https://lasercomponents.com/us/photonics-portal/news/rohs-exemption-industry-initiative-approaching-goal), [Annex IV text](https://legislation.gov.uk/eudr/2011/65/annex/IV/2020-12-31/data.pdf) |
| Integration route | PbS QDPD: monolithic on CMOS (ST: 300 mm, 1.62 µm pitch) | Same route: spin-coated film on 0.13 µm ROIC, 768 x 512 pixels, 5 µm pitch, ~19 frames/s | Prototype imager | [Chu 2025](https://doi.org/10.3390/s25237345); [ST via Imaging & Machine Vision Europe](https://www.imveurope.com/news/sts-quantum-dot-sensor-set-volume-swir-imaging) |
| External quantum efficiency (EQE, electrons out per photon in) | PbS: 60 % at 1400 nm (ST) | 28 % at 1200 nm; 4.8 % at 1400 nm | Imager-level; bias convention in the paper is ambiguous | same as above |
| EQE, single photodiodes from other groups | - | 19.1 % at 1300 nm, 17.3 % at 1410 nm, 13.9 % at 1470 nm | -1 V, 3.14 mm² lab device | [Kim 2026](https://doi.org/10.1002/adma.74004) |
| Dark current density | PbS: not found in a source I could open | 23.6 µA/cm² (1200 nm dots), 80 µA/cm² (1400 nm dots); ICFO single device 15.7 µA/cm² at -1 V | Room temperature | [Chu 2025](https://doi.org/10.3390/s25237345); [Kim 2026](https://doi.org/10.1002/adma.74004) |
| Dynamic range | - | 83.5 dB with dual conversion gain (62.8 dB high gain, 69 dB low gain) | Full well 71.9 ke- / 782 ke-, read noise 52.2 e- / 276 e- | [Chu 2025](https://doi.org/10.3390/s25237345) |
| Specific detectivity | - | 2.5 x 10^11 Jones at 1210 nm | -1 V, optimised imec photodiode | [Song 2026](https://www.nanoge.org/proceedings/MATSUSSpring26/692868d050ea410a937b2cf7) |
| Air stability of unencapsulated stack | - | > 300 h (imec, 2024 prototype); 26 h (ICFO device) | Ambient | [imec PR](https://www.imec-int.com/en/press/imec-and-partners-unveil-swir-sensor-lead-free-quantum-dot-photodiodes); [Kim 2026](https://doi.org/10.1002/adma.74004) |
| Cost versus InGaAs | InGaAs sensors: hundreds to thousands of dollars; QD-on-CMOS could reach single dollars (ST's claim for PbS) | Inferred to be the same cost structure as PbS, because the process flow is the same; **not measured** | Inference | [ST via IMV Europe](https://www.imveurope.com/news/sts-quantum-dot-sensor-set-volume-swir-imaging) |

Read plainly: on EQE the innovation is 2x worse than PbS at 1200 nm-class wavelengths and roughly 4-12x worse at 1400 nm, depending on which InAs result is taken. The case rests on lead-free access to markets PbS cannot serve, at QD-on-CMOS cost.

## Why it matters
- **Buyers:** image-sensor makers that already run or are developing QD-on-CMOS lines (ams OSRAM is a partner in the imec work; STMicroelectronics and onsemi have PbS lines) and their customers in phones, AR/VR headsets, driver monitoring and robotics.
- **Problem solved:** a SWIR sensor at silicon-like cost exists in principle (PbS QD), but its absorber is a lead compound. imec states that PbS is incompatible with RoHS ([Song 2026](https://www.nanoge.org/proceedings/MATSUSSpring26/692868d050ea410a937b2cf7)); the QD supplier Quantum Science states that lead-based QDs are "prohibited by many major semiconductor manufacturers" (supplier-written article, so treat as an interested party's claim: https://www.electronicdesign.com/leaders/test-measurement/article/21277825/quantum-science-lead-free-quantum-dots-bring-swir-closer-to-consumers). ams OSRAM's project lead called replacing lead "our key goal" ([imec PR](https://www.imec-int.com/en/press/imec-and-partners-unveil-swir-sensor-lead-free-quantum-dot-photodiodes)).
- **Why SWIR at all for those users:** 1300-1400 nm illumination is less visible in sunlight background and passes through fog and smoke better than 940 nm; the primary paper shows imaging through smoke ([Chu 2025](https://doi.org/10.3390/s25237345)).

## Path to industry by ~2030
- **Current maturity (TRL estimate and why):** TRL 4-5. A complete imager on a CMOS ROIC exists and has been characterised (array, noise, dynamic range), made in a research pilot environment by imec with an industrial partner. No reliability qualification data and no product.
- **What still has to be shown:**
  1. EQE of at least ~30-40 % at the application wavelength (1350-1450 nm), i.e. roughly 3-8x above the current imager value at 1400 nm.
  2. Dark current down by about an order of magnitude; a 2025 Northwestern/Toronto study concludes devices are limited mainly by contacts and interfaces rather than by the dots themselves, which is an engineering target rather than a materials dead end (https://light.northwestern.edu/wp-content/uploads/2025/11/revealing-additional-size-dependent-defect-suppression-channels-governing-detectivity-in-inas-colloidal-quantum-dot.pdf; I saw only the search summary of this paper).
  3. Lifetime under heat, humidity and illumination after encapsulation; the primary paper reports none.
  4. Pixel non-uniformity (photo-response non-uniformity is 8.1 % at 1200 nm in the primary paper).
  5. Large-dot synthesis yield and batch consistency (ICFO reports ~30 % chemical yield above 1500 nm and only a two-fold scale-up).
- **Who could industrialise it:** ams OSRAM (project partner), STMicroelectronics and onsemi (existing PbS QD lines where the absorber ink is the main change), imec as process developer, and QD ink suppliers QustomDot and ChemStream (project partners) or Quantum Science.
- **Fit with existing manufacturing:** High. The absorber is a drop-in change to an existing thin-film-on-CMOS flow: spin coating, sputtering, standard ROIC. No new fab type, no standards cycle. The wafer size used in the primary paper is not stated.
- **Rough timeline:** 2024 first imager (IEDM); 2025 dual-gain 768 x 512 imager; imec says it is working on a second generation; 2027-2028 would have to deliver the EQE and reliability targets for a 2029-2030 industrial sensor. This is believable but not assured; the efficiency gap is the pacing item.

## Market check
| Searched for | Found | Purchasable today? | Link |
|---|---|---|---|
| "lead-free" / "heavy-metal-free" QD SWIR sensor or camera, "now available", "sampling" (2026) | Only prototypes and papers (imec, ICFO) | No | https://www.imec-int.com/en/press/imec-and-partners-unveil-swir-sensor-lead-free-quantum-dot-photodiodes |
| onsemi / SWIR Vision Systems Acuros cameras | On sale through distribution (about $15k-$35k list); these are CQD cameras of the PbS generation, not described as lead-free | Yes, but lead-based incumbent | https://www.onsemi.com/products/sensors/image-sensors/acuros-1280-gige-001 ; https://www.futureelectronics.com/p/semiconductors--analog--sensors--cameras-camera-modules/acuros-1280-usb3-001-onsemi-8194017 |
| STMicroelectronics QD SWIR sensor | PbS, shown at IEDM 2021 with evaluation kits promised; no catalogue product found in my search | Not found; lead-based in any case | https://www.imveurope.com/news/sts-quantum-dot-sensor-set-volume-swir-imaging |
| Emberion QD cameras | PbS QD cameras on sale | Yes, but lead-based incumbent | https://www.wevolver.com/article/quantum-dot-based-infrared-cameras-by-emberion-enabling-single-sensor-multi-wavelength-vision |
| Qurv Technologies (ICFO spin-out) lead-free sensor | Silver telluride QD imager as a proof of concept (Nature Photonics 2024); no product page or launch found | No (none found) | https://doi.org/10.1038/s41566-023-01345-3 ; https://www.eenewseurope.com/en/startup-uses-graphene-for-quantum-dot-swir-sensor/ |
| Quantum Science "INFIQ" lead-free QD inks | The company markets QD **inks** (a material, lead-based and lead-free variants), claims 16 % EQE at 1400 nm at -1 V for lead-free devices; announced a joint development agreement (Jan 2025) and a commercial supply agreement with an unnamed European infrared imaging company (1 Dec 2026). Neither article says whether the supplied dots are lead-free, and no sensor product is named | Ink: apparently yes. Sensor using lead-free dots: none found | https://compoundsemiconductor.net/article/126008/Quantum_Science_announces_Tier_1_SWIR_contract ; https://compoundsemiconductor.net/article/120861/Quantum_Science_signs_QD_technology_deal ; https://www.electronicspecifier.com/news/quantum-science-confirms-industry-leading-position/ |
| InAs QD SWIR sensor at Sony, Samsung, ST, ams OSRAM (IEDM 2025/2026) | No product; ams OSRAM appears only as imec's research partner | No | https://optics.org/news/15/12/28 |

**Conclusion:** I found no image sensor, camera or foundry option with a lead-free QD SWIR absorber that can be bought. The nearest purchasable things are (a) PbS QD cameras, which are the incumbent this would replace, and (b) lead-free QD inks from Quantum Science, a raw material rather than a device. The main disclosure: Quantum Science's 1 Dec 2026 supply agreement "for commercial product manufacturing" could, if it concerns lead-free dots, put a lead-free sensor on the market before long; the critic should probe this.

## Known weaknesses
1. **Performance is below the incumbent.** 4.8 % EQE at 1400 nm on the imager against 60 % for ST's PbS sensor. The best single-device InAs values I could open are 17-19 % at 1300-1410 nm. Without a several-fold gain the product is not competitive even with the regulatory advantage.
2. **The regulatory driver is not fully pinned down.** RoHS Annex IV point 1c exempts lead in infrared detectors; I could confirm the exemption exists and that a 2022 expert panel recommended continuing it for industrial and medical use, but I could not open an authoritative source for its current status for consumer products. If consumer PbS sensors are, or become, exempt, the advantage shrinks to customer policy.
3. **Arsenic.** InAs is not RoHS-restricted, but arsenic precursors are toxic in manufacturing and "environmentally friendly" is the consortium's wording, not an independent assessment.
4. **No reliability data** in the primary paper; 300 h air stability comes from a press release.
5. **Evidence is concentrated in one industrial consortium** at imager level (imec and partners). Other groups (ICFO, Toronto, Ghent) show single photodiodes only.
6. **Market-rule risk** from the Quantum Science supply agreement described above.
7. **Dark current rises and EQE falls steeply with wavelength** (larger dots), so reaching 1550 nm, where eye-safe LiDAR operates, is further off than 1350-1400 nm.
8. Minor: the primary paper's bias values are internally inconsistent (5 V top-contact bias in the text, -3.2 V in a table footnote), and one author-supplied comparison table could not be read reliably.

## Candidates considered and dropped
| Candidate | Reason dropped | Link |
|---|---|---|
| Silver telluride (Ag2Te) QD SWIR image sensor (ICFO / Qurv) | Same market logic but less industrial backing than InAs and a spin-out already attached; kept as fallback | https://doi.org/10.1038/s41566-023-01345-3 (paywalled, not opened; details from press coverage: https://www.laserfocusworld.com/lasers-sources/article/14303466/nontoxic-colloidal-quantum-dots-enable-swir-photodetectors-image-sensors) |
| GeSn-on-silicon 320 x 256 focal plane array for extended SWIR | Images demonstrated only at 150 K, and it uses indium bump bonding; cooling removes the cost advantage | https://www.arxiv.org/pdf/2409.12814 |
| Vertically stacked perovskite colour photodetectors (no colour filter array), ETH/Empa, Nature 2025 | Pixels are 0.5-1 mm; needs lead halide perovskite on CMOS, no existing fab route; not credible by 2030 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12176651/ |
| Perovskite direct-conversion X-ray flat-panel detectors | Thick-film scaling still called the main bottleneck in 2025; spin-out Perotech active, product status unclear, so market-rule risk | https://holstcentre.com/insights/news/next-generation-x-ray-technology/ ; https://giving.unc.edu/stories/unc-chapel-hill-startup-disrupts-x-ray-imaging |
| Ge-on-Si single-photon avalanche diodes for SWIR LiDAR | Best efficiency (38 % at 1310 nm) reported at 125 K; no recent near-room-temperature result found | https://link.springer.com/10.1038/s41467-019-08830-w |
| Metasurface colour routers replacing Bayer filters; Phlux-type low-noise InGaAs avalanche photodiodes | Excluded from memory as already commercial; **not re-checked in this session**, so treat as unverified | - |
