# Multipass optical parametric amplifier with idler rejection and re-timing on every pass

- **Slug:** `multipass-opa`
- **Lane:** Lasers and laser processing (wavelength conversion inside ultrafast laser sources)
- **Primary paper:** J. H. Nägele, T. Steinle, J. Thannheimer, P. Flad, H. Giessen (University of Stuttgart; Steinle also SI Stuttgart Instruments GmbH), "Dispersion-engineered multipass optical parametric amplification", *Nature* 647, 74-79 (6 Nov 2025), <https://doi.org/10.1038/s41586-025-09665-w>. Read in full from the institute's copy: <https://www.pi4.uni-stuttgart.de/publications/files/2025_nature_ngele.pdf> (supplementary information not read).
- **Supporting sources:**
  - S. Rajhans et al. (DESY, Universität Hamburg, Lund University, **Class 5 Photonics**), "Optical parametric multi-pass cell amplifier", arXiv:2603.11880 (March 2026), <https://arxiv.org/abs/2603.11880>; full text read at <https://arxiv.org/html/2603.11880v1>. Published as *Optica* 13(7), 1303 (2026) according to the repository file name <https://repository.gsi.de/record/368919/files/optica-13-7-1303.pdf>; the published version could not be opened, so volume/page are **not verified** and all numbers below come from the preprint.
  - M. Fayat et al. (Institut d'Optique / Laboratoire Charles Fabry, **Amplitude**), "Free-space multipass optical parametric amplifier", arXiv:2607.03092 (July 2026), <https://arxiv.org/abs/2607.03092>; full text read at <https://arxiv.org/html/2607.03092v1>. Preprint, not yet peer reviewed as far as I could see.
  - F. Kadriu, J. Thannheimer, P. Flad, T. Steinle, H. Giessen, "Continuous-wave injection-seeded multipass OPA for direct 1 W, 76 MHz, sub-50 fs pulse generation at 1.5-1.7 µm", *Optics Letters* 51(1) (2026). Known to me only from the reference list and description in Fayat et al.; **not opened**.
  - A. Schönberg et al. (DESY), "Efficient broadband second-harmonic generation in a multi-pass cell", arXiv:2607.03192, <https://arxiv.org/abs/2607.03192> (abstract only). Same principle applied to frequency doubling.
  - University of Stuttgart press release, <https://www.uni-stuttgart.de/en/university/news/all/Highly-efficient-and-compact/>.
  - G. Jansonas, R. Budriūnas, G. Valiulis, A. Varanavičius (Vilnius University), "Polarization-based idler elimination: enhancing the efficiency of optical parametric amplification", Proc. SPIE 12577, 1257705 (2023), <https://doi.org/10.1117/12.2675000> (abstract via search extract only). A different route to the same goal.

## One-sentence claim
Passing pump and signal 6 to 20 times through one short nonlinear crystal, while mirrors throw away the idler and re-time the pulses after every pass, converts 32-43% of the pump power into a clean tunable femtosecond signal, against the 9-12% that current commercial optical parametric amplifiers specify, as shown independently by three groups in 2025-2026, each with a co-author from a company that sells such amplifiers.

## What it is
An **optical parametric amplifier (OPA)** is the standard way to turn the fixed-wavelength output of an industrial ytterbium femtosecond laser (1030 nm) into a tunable wavelength. In a nonlinear crystal a pump photon splits into a *signal* photon (the wanted wavelength) and an *idler* photon (the remainder of the energy). It is a wavelength-conversion module bolted to the laser, not a laser itself.

Its efficiency is limited by two effects. First, **back-conversion**: once the idler is strong, signal and idler recombine into pump light, and because a Gaussian beam converts faster in its centre than at its edges, some part of the beam is always back-converting. Second, **temporal walk-off**: pump and signal travel at different speeds in the crystal, so femtosecond pulses slide apart, which forces short crystals and therefore low gain per pass.

The usual remedy is a chain of two to four separate crystal stages with delay lines and filters between them. The new approach folds that chain into one crystal inside a **multipass cell** (two mirrors facing each other so the beam crosses the same focus many times; such cells are already sold for pulse compression). Two things happen at every mirror bounce:

1. The idler is removed, either because the mirror coating transmits it (Stuttgart, Institut d'Optique) or because the beams cross at an angle so the idler walks out of the cell (DESY).
2. Pump and signal are brought back into step, either by a mirror coating with a designed wavelength-dependent delay ("dispersion-engineered", Stuttgart) or by a thin birefringent plate (Institut d'Optique).

Each pass therefore starts with no idler and with overlapped pulses, so conversion keeps going forward. The Stuttgart demonstrator consists of a curved mirror, folding mirrors and a 1 mm periodically poled lithium niobate (PPLN) crystal; the paper gives its size as 11 x 5 x 5 cm and counts five parts, all static (Nature paper, introduction and Fig. 1).

## What it replaces or complements
It replaces the amplification stages inside commercial femtosecond OPAs and OPCPAs (the chirped-pulse variant), which are sold as add-ons to industrial Yb lasers:

- Light Conversion ORPHEUS family (pumped by PHAROS / CARBIDE), <https://lightcon.com/product/orpheus-f-hybrid-opa>
- Amplitude Mango, <https://amplitude-laser.com/add_ons/wavelength/mango/>
- Class 5 Photonics White Dwarf (pumped by Coherent Monaco), <https://www.class5photonics.com/>
- Coherent Opera-F, <https://www.coherent.com/operaf.html> (page not opened)
- Stuttgart Instruments Alpha and Piano, <https://s-instruments.com/>

They are used in multiphoton microscopy (1300 and 1700 nm for three-photon imaging), ultrafast spectroscopy, mid-infrared analytics, drivers for attosecond and extreme-ultraviolet sources, and two-photon lithography (Class 5 lists a "White Dwarf TPA" for nanolithography on the page above). The pump laser, the crystals and the mirror-coating technology stay the same; only the amplifier head changes.

## Advantage
| Metric | Incumbent today | This innovation (as measured) | Conditions | Source |
|---|---|---|---|---|
| Pump-to-signal power conversion, all losses included | ORPHEUS: "> 9% @ peak (Signal)" for 20-400 µJ pump; ORPHEUS-ONE: "> 9% ... @1550 nm"; footnote "conversion efficiency at peak is 10% for signal and idler combined" | **32%** at 1.7 µm signal | 1030 nm pump, 3 W, 145 fs, 76 MHz (about 39 nJ per pulse, my arithmetic); 6 passes through 1 mm PPLN; seed 40 mW from an optical parametric oscillator | Incumbent: <https://lightcon.com/product/orpheus-f-hybrid-opa> (opened Dec 2026). Innovation: Nature paper, "Saturated regime" |
| Same, against a measured baseline | Single-pass amplifiers built by the same authors with identical focus: 1 mm crystal and 5 mm crystal | Multipass gives 3x (vs 1 mm) and 2x (vs 5 mm) the signal power | Same pump, same seed, same lab | Nature paper, Fig. 2 and text |
| Same, higher pulse energy | Authors' statement: state-of-the-art femtosecond OPAs "typically capped" near 20% | **42.9%** at 1500 nm, 74.5 µJ out | 1030 nm pump (Light Conversion Pharos), 174 µJ, 227 fs, 1 kHz; 20 passes, two 1.5 mm KTA crystals, in air; white-light seed | <https://arxiv.org/html/2603.11880v1> |
| Same, green pump | Amplitude Mango datasheet: 12% "at the peak" (2023 revision, search extract; not opened) | **42%** at 783 nm, 0.8 µJ out | 515 nm pump, 1.9 µJ, 330 fs, 500 kHz; 7 passes through 6 mm LBO | Incumbent: <https://amplitude-laser.com/wp-content/uploads/2023/08/Mango-rev-G.pdf>. Innovation: <https://arxiv.org/html/2607.03092v1> |
| Fraction of the physical limit (a pump photon cannot give more than pump wavelength / signal wavelength of its energy to the signal) | Mostly below 30% of the limit for 1030 nm-pumped OPAs in the DESY survey (their Fig. 7) | 52% (Stuttgart), about 62% (DESY: 42.9 / 68.7), 64% (Institut d'Optique) | As above | The three papers |
| Small-signal gain in one amplifier head | Same-lab single-pass references (1 mm and 5 mm crystal): lower by factors of 106 and 1,560 | **41 dB** with 12 THz bandwidth; **about 80 dB** from a continuous-wave diode seed | Stuttgart: 45 µW seed saturates the amplifier. Institut d'Optique: 50 mW CW diode at 783 nm | Nature paper, "Small-signal regime"; Fayat et al. |
| Output quality | Not degraded, which is the usual price of pushing a single stage hard | M² 1.13 x 1.20; 1.29 x 1.01; 1.35 x 1.23. Pulses 60 fs, 48 fs, 160 fs, near transform limit | At maximum pump depletion | The three papers |
| Power stability | Not compared | 0.1% rms over 24 h at full output | Stuttgart | Nature paper, Fig. 2a |
| What a system builder gains (my inference, not measured) | Class 5 White Dwarf for three-photon microscopy: 60 W Coherent Monaco pump for "> 4 W" at 1300 nm, i.e. about 7% | At 30-40% the same 4 W would need a pump of roughly 10-15 W | Scaling by ratio only; the product is a < 50 fs OPCPA, a harder case than the demonstrations | Distributor listing <https://pr.mono.ipros.com/en/sun-ins/product/detail/2000551613> (search extract) |

The Stuttgart press release quotes "more than twice as efficient as previous systems" and states that current technology reaches "about 35%" while 80% is "fundamentally possible". Those are photon-conversion figures before losses; the power figures in the table are the ones a buyer would see.

## Why it matters
The pump laser is the expensive part of a tunable femtosecond source, and commercial OPAs waste about 90% of it. A threefold gain in conversion means either a pump laser one power class smaller for the same output, or three times the output from the installed pump, in a head that is smaller and has fewer stages to align. The high gain per head also lets a cheap continuous-wave laser diode replace the white-light or oscillator seed stage (Fayat et al.; Kadriu et al., not opened), which removes another sub-assembly.

Evidence that buyers have the problem:
- Vendors specify efficiency on their product pages and pump powers of up to 80 W are accepted to reach watt-level tunable output (Light Conversion page above).
- Three-photon microscopy needs high-energy pulses at 1300/1700 nm, normally from an OPA behind a second laser; a vendor white paper sets out these laser requirements (<https://www.coherent.com/web-resources/white-paper/two-photon-three-photon-laser-requirements-wp>, search extract only).
- Three OPA manufacturers (Stuttgart Instruments, Class 5 Photonics, Amplitude) have put their own staff on the three papers, and two patent applications have been filed (competing-interest statement in the Nature paper; disclosure in Fayat et al.).

Buyers of the module would be the OPA makers named above; end users are laboratories, microscope builders and, to a smaller extent, industrial users of wavelength-specific ultrafast processing. This is an instrument market, not a mass market; I did not find a market-size figure and do not claim one.

## Path to industry by ~2030
- **Current maturity (TRL estimate and why):** TRL 4. Three laboratory breadboards at three sites, three crystal materials (PPLN, KTA, LBO), three pump regimes (39 nJ at 76 MHz, 1.9 µJ at 500 kHz, 174 µJ at 1 kHz), one 24-hour stability run. No packaged unit and no wavelength-tunable unit has been reported.
- **What still has to be shown:**
  1. Tuning. Products tune over hundreds of nanometres; the mirror coatings must reflect pump and signal, pass the idler and give the right delay over that whole range. The Nature paper shows operation at 1.61 and 1.69 µm; the Optics Letters follow-up title says 1.5-1.7 µm. Fayat et al. did not measure tuning.
  2. Average power. The highest pump power shown is 3 W. Products accept up to 80 W. None of the papers reports crystal heating or beam distortion at higher average power, so this is simply untested.
  3. Pulse energy at the millijoule level (so far simulation only, DESY).
  4. Linear losses: 30% in the Stuttgart cell, 13.3% at DESY, about 10-12% at Institut d'Optique. These are why power efficiency sits well below photon conversion.
  5. A usable idler. The schemes discard the idler in many small beams; users who buy an OPA for the mid-infrared idler need a variant that amplifies the idler instead (proposed, not shown).
  6. Lifetime and alignment tolerance in a sealed housing.
- **Who could industrialise it:** Stuttgart Instruments (two authors are employees, two hold equity; the company already sells OPO/OPA systems), Class 5 Photonics (sells OPCPAs and a multipass-cell compressor, "ARGO MPC"), Amplitude (sells Mango). A fourth route comes from Vilnius University (see patents below); Light Conversion is also based in Vilnius, but I did not verify a formal link. Multipass-cell hardware is an existing product category.
- **Fit with existing manufacturing:** Standard catalogue crystals; dielectric multilayer mirror coatings, which I take to be the same family as the chirped mirrors used for pulse compression in the DESY set-up (my inference; the Stuttgart coatings were made in-house by one author); unchanged pump lasers (the DESY and Institut d'Optique experiments used commercial pump lasers). No new material, no new fab.
- **Rough timeline (my estimate):** 2027, tunable engineering prototypes at 10 W-class pump; 2028-2029, first use as the power stage in an existing product line of one of the three companies; 2030, available from more than one vendor if the patent position allows.

## Market check
| Searched for | Found | Purchasable today? | Link |
|---|---|---|---|
| Stuttgart Instruments product list | Alpha, Alpha CRS, Piano, Primus. None described as a multipass amplifier; the Nature result is not mentioned on the site | No | <https://s-instruments.com/> |
| Class 5 Photonics product list | White Dwarf variants, ARGO, Supernova, Black Dwarf, THORA; "ARGO MPC" is a multipass cell for pulse compression, not a parametric amplifier | No | <https://www.class5photonics.com/> |
| Amplitude OPA products, "multipass OPA product 2026" | Mango family only; no multipass announcement | No | <https://amplitude-laser.com/products_category/opa_and_opcpa_products/> |
| Light Conversion ORPHEUS current page | Efficiency still specified at > 9% signal, 10% combined; nothing about multipass idler rejection | No | <https://lightcon.com/product/orpheus-f-hybrid-opa> |
| Chinese: 多通 光参量放大器, 多通腔 OPA, 闲频光 滤除, 产品 | Only academic papers (including the three above and a Dalian OPA at just over 20%); no supplier page | No | search only |
| Product launch news, "Stuttgart Instruments multipass OPA 2026" | Only the November 2025 press coverage of the paper | No | <https://www.photonics.com/Articles/Researchers-Cut-the-Size-Bolster-the-Efficiency/a71681> |
| Older products that pass the beam more than once through one crystal | Light Conversion's classic TOPAS is described in an old brochure as a "travelling wave single crystal, four amplification stage configuration" (search extract). This is multi-stage use of one crystal without per-pass idler rejection in a cell; its efficiency is the incumbent figure | Yes, but it is the incumbent, not this method | <https://pdf.directindustry.com/pdf/light-conversion/topas/126513-585528.html> |
| Patents on the core idea | (a) Vilnius University, EP3798723 (priority Sept 2019, inventor R. Budriūnas, granted): removing the idler between successive stages; the main embodiment uses separate crystals with birefringent delay plates, and a further embodiment (Fig. 4) passes the beams repeatedly through one crystal with dichroic mirror pairs. (b) Raytheon, US 9,280,031 (2014): idler extraction with beam-displacer crystals, including a double-pass stage. (c) Stuttgart: "a patent based on this technology has been filed" (Nature paper); not found in a search. (d) Institut d'Optique / Amplitude: "a patent has been filed" (Fayat et al.). (e) US 5,751,472 (1998), "Multi-pass optical parametric generator": surfaced in search, not opened | n/a | <https://patents.google.com/patent/EP3798723A1/en>; <https://patents.google.com/patent/US9280031> |
| Who tried before | Vilnius group reported 40% pump-to-signal efficiency and 68% pump depletion in 2023 with alternating crystal types to eliminate the idler. I found no product using it, and Light Conversion's specification has not moved | No | <https://doi.org/10.1117/12.2675000> |

**Conclusion:** No vendor lists an amplifier of this type as of December 2026; all three company-linked demonstrations are laboratory set-ups described in papers, and two are covered by pending patent applications. The nearest things on sale are conventional multi-stage OPAs (9-12% specified) and multipass cells sold for pulse compression. Disclosure: the method is being developed by companies that sell OPAs, so a product announcement before 2030 is likely and could arrive during this evaluation.

## Known weaknesses
1. **Prior patent.** The 2019 Vilnius patent already describes repeated passes through one crystal with idler-rejecting mirrors as an embodiment. The check "patented years ago, so either in products or judged not worth it" applies. My reading is that it is neither: I found no product using it, the Light Conversion specification is still about 10%, and the first published single-crystal multipass results with re-timing came only in 2025-2026. I could not find out why the Vilnius route has not reached a product, and freedom to operate between four parties is unresolved.
2. **Small, specialised market.** Buyers are instrument makers and research users. The lane's larger markets (cutting, welding, micromachining) are not touched unless tunable ultrafast processing grows.
3. **Low demonstrated average power.** 3 W pump at most, against 20-80 W in products. Thermal and photorefractive limits of the crystals in a many-pass focus are untested.
4. **Tunability not shown at product level.** A fixed-wavelength amplifier is much less useful than a tunable one, and the coating that does three jobs at once is the hard part.
5. **Efficiency comparisons are partly unlike-for-unlike.** Product figures are guaranteed minimum values over a tuning range, including seed generation; the paper figures are best values at one wavelength with a prepared seed. Only the Stuttgart paper has a same-lab baseline (2-3x). A fair expectation for a product is perhaps 2x, not 3-4x; that is my judgement, not a measurement.
6. **The idler is discarded**, which removes the mid-infrared output many users buy an OPA for.
7. **Two of the three supporting papers are recent preprints** (one reportedly now in *Optica*, not verified), and the supplementary information of the primary paper was not read.
8. **Losses of 10-30% per cell** eat a large share of the gain and depend on coating quality that has to be reproduced in volume.

## Candidates considered and dropped
| Candidate | Reason dropped | Link |
|---|---|---|
| Broad-area pump diodes with a built-in grating instead of an external volume Bragg grating (FBH: 500 W module at 976 nm, 1.2 nm spectrum, > 50% efficiency) | Fails the market rule: on-chip wavelength-stabilised high-power multimode diodes and fibre-coupled modules are sold (QPC "BrightLock", 976 nm, up to 120 W listed). FBH's gain is an efficiency increment | <https://fbh-berlin.de/forschung/forschungsnews/compact-976-nm-pump-module-for-200-um-fibers-based-on-dbr-stabilized-double-emitter-stacks>; <https://www.laserdiodesource.com/shop/976nm-25W-fiber-coupled-module-QPC-Laser-Operations> |
| Spindle-shaped (core widens then narrows along its length) ytterbium fibre against mode instability and Raman scattering (6 kW, M² 1.5, diode-pumped) | The incumbent already meets the need by another route: 10 kW single-mode lasers with tandem pumping are cited by the same literature; no like-for-like test against a uniform fibre; no supplier found in a Chinese-language search but tapered active fibres are an existing product class (not verified in detail) | <https://m.researching.cn/articles/OJe617943aeb2f52a0> |
| Photonic-lantern adaptive mode control of large-core fibre amplifiers (kilowatt level in a 42 µm core, M² 1.97) | First shown at 1.27 kW by MIT Lincoln Laboratory in 2017 with no product since; beam quality as measured is worse than standard single-mode lasers | <https://www.cambridge.org/core/journals/high-power-laser-science-and-engineering/article/mode-adaptive-control-of-a-kilowattlevel-large-mode-area-fiber-laser-based-on-51-photonic-lantern/567AE5F0E43F94A689E87036B797FE77>; <https://www.ll.mit.edu/r-d/publications/photonic-lantern-kw-class-fiber-amplifier> |
| Pump-current modulation to suppress transverse mode instability in fibre lasers (electronics-only change) | Shown at 180 W raised to 310 W, an order of magnitude below industrial single-mode powers; output is modulated; no industrial author | <https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2023.1212811/full> |
| Mode-locked thin-disk oscillators as amplifier-free industrial femtosecond sources (ETH Zurich: 550 W, 100 µJ, 852 fs, 5.5 MHz) | Amplified kilowatt-class ultrafast lasers are already sold, so the advantage is simplicity only; fixed repetition rate; no industrial co-author found | <https://indico.cern.ch/event/1382917/contributions/6028689>; <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9113671/> |
| Yb:Lu2O3 ceramic thin disks in place of Yb:YAG (1.19 kW continuous wave, 64% optical efficiency) | As measured it does not beat the incumbent crystal; the thermal advantage has not been turned into a kilowatt ultrafast result | <https://link.springer.com/content/pdf/10.1007/s00340-024-08231-y.pdf> |
| Single-stage Yb:LuAG slab amplifier (242 W, 1.37 mJ, 360 fs from a 1 W seed) | One group, no industrial author, no measured baseline against the Yb:YAG slab amplifiers on sale | <https://opg.optica.org/abstract.cfm?URI=ol-50-18-5606> |
| Kilowatt-per-bar diode laser bars with 66% efficiency (FBH with TRUMPF) | Main results date from 2017-2020 (recency rule); whether they are already inside TRUMPF pump modules cannot be checked from outside | <https://www.fbh-berlin.de/forschung/forschungsnews/higher-efficiency-and-narrower-far-field-in-kilowatt-class-diode-laser-bars> |
| Multimode fibre amplifier made focusable by wavefront shaping at the seed (168 W, eightfold brightness gain) | Too early for 2030: needs a spatial light modulator and a feedback loop, shown at 168 W by one group | <https://opg.optica.org/spotlight/summary.cfm?id=589064> |
| Spectrally combined thulium fibre lasers at 2 µm (Fraunhofer IOF, 1.91 kW) | Power scaling of an existing product class for defence and free-space links; I found no evidence of industrial buyers needing more than is sold | <https://iof.fraunhofer.de/en/pressrelease/2025/New-generation-of-thulium-fiber-lasers-achieves-world-record-performance.html> |
