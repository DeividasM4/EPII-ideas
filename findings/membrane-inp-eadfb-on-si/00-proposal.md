# Membrane InP electro-absorption-modulated lasers on silicon photonics, driven at 0.5 V

- **Slug:** `membrane-inp-eadfb-on-si`
- **Lane:** Integrated photonics
- **Primary paper:** T. Aihara, T. Hiraki, Y. Maeda, T. Fujii, M. Ota, T. Sato, S. Matsuo (NTT, Atsugi), "4-ch × 400-Gbps PAM4 O-band Membrane InGaAlAs EA-DFB Laser Array on a Si Photonics Platform", OFC 2026 postdeadline paper Th4A.1, <https://opg.optica.org/abstract.cfm?uri=OFC-2026-Th4A.1> (DOI 10.1364/OFC.2026.Th4A.1). **I could read only the abstract page, not the full paper.**
- **Supporting sources:**
  - S. Matsuo et al. (NTT), "Membrane III-V Photonic Devices on Silicon Photonics Platform for Short-Distance Optical Interconnections", 2026 Symposium on VLSI Technology and Circuits, DOI 10.1109/VLSITECHNOLOGYANDCIR65830.2026.11577289. Read through a third-party summary, not the paper itself: <https://www.simpletechtrend.com/en/post/ntt-membrane-iii-v-eam-silicon-photonics-vlsi2026-en>
  - T. Hiraki et al. (NTT), "Over-67-GHz-Bandwidth Membrane InGaAlAs Electro-Absorption Modulator Integrated With DFB Laser on Si Platform", J. Lightwave Technol. 41, 880 (2023), <https://ieeexplore.ieee.org/document/9947212/> (numbers taken from a search excerpt of the abstract; page itself did not load).
  - "Uncooled Operation of Membrane InGaAlAs MQW Electro-absorption Modulator on Si Platform", IEEE Silicon Photonics Conf. 2023, <https://ieeexplore.ieee.org/document/10141948> (search excerpt only).
  - NTT process description: <https://www.rd.ntt/e/research/JN202206_18502.html>
  - Baseline (marketed competitor), OFC 2026 panel report: <https://www.simpletechtrend.com/en/post/ofc2026-400g-lane-optical-modulators-siph-inp-panel-en>
  - NTT roadmap: <https://xenospectrum.com/en/ntt-pec-staged-roadmap/>, <https://xtech.nikkei.com/atcl/nxt/column/18/03120/032600007/>, <https://ai.watch.impress.co.jp/docs/news/2149645.html>

## One-sentence claim
A 230 nm-thick ("membrane") InP laser-plus-modulator bonded and regrown on a silicon photonics wafer has been measured sending 400 and 448 Gb/s per lane with a 0.5 V drive swing from a 100 µm modulator, against 2.25 V for the heterogeneous InP modulator that is on sale today, which would let a plain CMOS inverter replace the separate high-swing driver chip in a co-packaged transmitter.

## What it is
An *electro-absorption modulator* (EAM) is a short piece of semiconductor whose optical absorption changes with applied voltage; put after a *distributed-feedback (DFB) laser* it makes an EA-DFB, or EML, the standard high-speed transmitter of data-centre optics.

In a conventional EML, and in the heterogeneous InP-on-silicon devices sold today, the diode is vertical: p-contact on top, absorber in the middle, n-contact below, in a mesa roughly 2 µm tall. NTT's version differs in two ways (process as described by NTT, <https://www.rd.ntt/e/research/JN202206_18502.html>):

1. **Thin.** An InP quantum-well layer is directly bonded to the oxide above a finished silicon waveguide, etched into islands, and then InP is *regrown* around them and doped sideways, giving a *lateral* p-i-n diode in a film about 230 nm thick. NTT states the film is thin enough to survive the thermal-expansion mismatch with silicon during regrowth, so regrowth is done at wafer scale and aligned to the silicon waveguides with a stepper.
2. **Small capacitance, tight confinement.** The junction area of a lateral diode in a thin film is small, and light is squeezed between oxide and air. The VLSI 2026 paper gives 26 fF for a 150 µm membrane EAM against about 100 fF for a conventional high-mesa III-V EAM (via <https://www.simpletechtrend.com/en/post/ntt-membrane-iii-v-eam-silicon-photonics-vlsi2026-en>).

Low capacitance and strong absorption change per volt together are what allow a 0.5 V swing. The laser sits on the same silicon waveguide, so no external laser, lens or isolator is coupled to the chip for that lane.

## What it replaces or complements
The transmitter in co-packaged optics (CPO: optical engines mounted on the switch or accelerator package) and in 400 G-per-lane pluggables. Today's options:

- **Heterogeneous InP EAM plus laser on silicon** (OpenLight design kit on Tower Semiconductor's PH18DA process). 200 G-per-lane parts are in volume orders and a 400 G EAM evaluation board is offered (<https://www.semiconductor-today.com/news_items/2026/mar/openlight-tfc-230326.shtml>, <https://convergedigest.com/openlight-heterogeneous-silicon-photonics-volume-production-ai/>). This is the closest incumbent and the one the claim is measured against.
- **Silicon microring modulators** with external lasers (TSMC, NVIDIA, Broadcom). Compact and low-voltage, but each ring needs a heater to hold its wavelength; TSMC quoted heater power below 150 mW in measured samples and called temperature and process sensitivity the main pain point (<https://www.simpletechtrend.com/en/post/ofc2026-400g-lane-optical-modulators-siph-inp-panel-en>).
- **Discrete InP EMLs** (Lumentum, Coherent, Broadcom), currently supply-constrained along with the rest of InP (<https://xenospectrum.com/en/lumentum-inp-ai-optics-shortage/>).

It would complement, not replace, the silicon photonics wafer itself: the membrane is added on top of standard silicon waveguides.

## Advantage
| Metric | Incumbent today | This innovation (as measured) | Conditions | Source |
|---|---|---|---|---|
| Drive swing for 400 Gb/s PAM4 per lane | 2.25 Vpp (OpenLight heterogeneous InP EAM; extinction ratio 1.8 dB) | 0.5 V swing, 400 and 448 Gb/s PAM4, 4 channels | NTT: 100 µm modulator, O-band; extinction ratio, equalisation and temperature **not seen** (abstract only). OpenLight: panel presentation, <100 µm active section | <https://opg.optica.org/abstract.cfm?uri=OFC-2026-Th4A.1>; <https://www.simpletechtrend.com/en/post/ofc2026-400g-lane-optical-modulators-siph-inp-panel-en> |
| Junction capacitance | 67 fF (OpenLight); ~100 fF (conventional high-mesa EAM, NTT's figure) | 26 fF | NTT device 150 µm long, VLSI 2026 | same panel report; <https://www.simpletechtrend.com/en/post/ntt-membrane-iii-v-eam-silicon-photonics-vlsi2026-en> |
| Driver | Separate driver IC (OpenLight demo used a MACOM driver) | Three-stage CMOS inverter driver; transmitter estimated at 0.75 pJ/bit | 64 Gb/s PAM4 only, 12-tap equaliser, TDECQ 4.2 dB; packaged chiplet bandwidth ~18 GHz | <https://openlightphotonics.com/newsroom/openlight-to-showcase-breakthrough-iii-v-heterogenous-integrated-silicon-photonics-innovations-and-production-capabilities-for-ai-cloud-and-high-speed-networking-at-ofc-2026>; VLSI summary above |
| Edge ("shoreline") density | not found for the incumbent | 3.2 Tb/s per mm | 4 × 400 G array | OFC abstract above |
| Wavelength control | Microring: heater per ring, <150 mW (TSMC samples) | EAM is not resonant; 100 Gb/s NRZ shown uncooled from 25 to 80 °C | earlier device, static extinction >2.9 dB, insertion loss <6.2 dB | panel report; <https://ieeexplore.ieee.org/document/10141948> |

**My inference, not a measurement:** switching energy scales as capacitance × swing². 26 fF × (0.5 V)² against 67 fF × (2.25 V)² is a ratio of about 1 : 50. The two capacitances and the two swings come from different devices and different test conditions, so treat this as an order of magnitude at best. The safer statement is the measured one: a 4.5-fold lower swing at the same line rate.

## Why it matters
Buyers are the makers of CPO engines and 3.2 T modules (Broadcom, NVIDIA, Marvell, Coherent, Lumentum, module houses) and the foundries serving them. Their stated problems at 400 G per lane are driver power and impedance matching, which the OFC 2026 panel agreed now need package-level co-design, and for rings, thermal control (<https://www.simpletechtrend.com/en/post/ofc2026-400g-lane-optical-modulators-siph-inp-panel-en>). A modulator that a 0.5 V CMOS stage can drive removes the SiGe driver and its supply rail. An integrated laser removes the external laser module, its fibre and its isolator. A thin membrane also uses far less InP per lane than a discrete EML at a time when InP substrates are short.

## Path to industry by ~2030
- **Current maturity (TRL estimate and why):** TRL 4-5. Four-channel arrays at target line rate, a packaged transmit/receive chiplet with CMOS driver, and uncooled data to 80 °C exist, all from one laboratory. No reliability data and no yield statistics were found.
- **What still has to be shown:** laser ageing at 80-105 °C (none found); optical output power (the 2023 device gave about -2 dBm in fibre, <https://ieeexplore.ieee.org/document/9947212/>); the 0.5 V result with a real CMOS driver in a package (the packaged chiplet so far runs 64 Gb/s, not 400); wafer size and yield of the bonding and regrowth steps (not stated in anything I read).
- **Who could industrialise it:** NTT Innovative Devices is the declared route. NTT plans membrane lasers and modulators in its "PEC-3" optical chiplet, with commercial samples in fiscal 2028 and deployment around 2030 (<https://xenospectrum.com/en/ntt-pec-staged-roadmap/>, <https://eetimes.itmedia.co.jp/ee/articles/2511/25/news080_3.html>). On 20 Oct 2026 NTT, NTT Innovative Devices, Japan Semiconductor, Furukawa Electric and Shinko Electric were selected for a NEDO programme on manufacturing technology for optical chiplets, targeting tenfold productivity over the R&D stage (<https://ai.watch.impress.co.jp/docs/news/2149645.html>); that article does not name the membrane structure. Nikkei reported in April 2025 that NTT was considering work with major foundries (<https://xtech.nikkei.com/atcl/nxt/column/18/03120/032600007/>). Outside NTT, Tower/OpenLight, Intel and Sumitomo Electric already bond InP to silicon and could adopt a lateral-junction membrane; none has said so.
- **Fit with existing manufacturing:** built on standard silicon-on-insulator photonics; the added steps are direct bonding, MOCVD regrowth and lateral doping. Bonding of InP to silicon is in production elsewhere; regrowth on a bonded film is the non-standard step.
- **Rough timeline:** 2026-27 manufacturing development under NEDO; 2028 samples; ~2030 deployment (NTT's own dates).

## Market check
| Searched for | Found | Purchasable today? | Link |
|---|---|---|---|
| NTT / NTT Innovative Devices membrane product (English and Japanese: メンブレン, 光チップレット, PEC-3) | Roadmap only: samples FY2028, use ~2030 | No | <https://eetimes.itmedia.co.jp/ee/articles/2511/25/news080_3.html> |
| NTT PEC-2 optical engine | Commercial samples FY2026. Sources I read do not say it contains membrane devices; **not verified either way** | Unknown for membrane content | <https://xenospectrum.com/en/ntt-pec-staged-roadmap/> |
| Heterogeneous InP EAM on silicon (nearest product) | OpenLight / Tower PH18DA; 400 G EAM evaluation board OLP-PM13306. Vertical-junction device at 2.25 Vpp, not a membrane | Yes, but a different structure with 4.5× the swing | <https://www.semiconductor-today.com/news_items/2026/mar/openlight-tfc-230326.shtml> |
| Chinese suppliers (硅基 薄膜 InP 膜激光器 电吸收调制 横向pin) | No company or product; only OpenLight coverage and flip-chip EML research | No | <https://arxiv.org/abs/2602.08284> |
| Sumitomo Electric InP-on-silicon | OFC 2026 research paper reported second-hand; no product, structure not stated | No | <https://photoncap.net/p/i-read-24-papers-the-press-releases> |
| Patents (lateral p-i-n membrane EAM with DFB on Si waveguide) | No third-party patent found in one search; NTT is the originator. Ghent University earlier showed an EAM made from the taper of a bonded DFB laser. **Claims not read** | n/a | <https://www.rd.ntt/e/research/JN202206_18502.html> |

**Conclusion:** no membrane lateral-junction EA-DFB on silicon is offered for sale; the originator's own schedule puts first samples in 2028. The nearest purchasable thing is OpenLight's vertical-junction EAM, which is the baseline, not the same device. The open item is whether NTT's PEC-2 samples contain any membrane device.

## Known weaknesses
1. **I did not read the full primary paper.** Extinction ratio, TDECQ, equalisation, bias, temperature and output power of the 0.5 V result are unknown to me. A 0.5 V swing with a very low extinction ratio or heavy receiver equalisation would be worth much less.
2. **No reliability data found.** Regrown InP on a bonded film, with a laser running hot next to a switch chip, is exactly where ageing matters, and the CPO industry has so far preferred external, replaceable lasers.
3. **Low optical power.** About -2 dBm in fibre in the 2023 device and 1-2 mW membrane lasers in NTT's own description. Link budget at 400 G is tight (Coherent reports about 5 dB sensitivity loss going from 200 G to 400 G, per <https://photoncap.net/p/i-read-24-papers-the-press-releases>).
4. **The baseline comparison is not like for like.** OpenLight's 2.25 V figure is a panel slide at 1.8 dB extinction; NTT's is an abstract.
5. **One originator, long history.** NTT has published membrane devices since about 2013 without a product. The stated reason is that the package-level optical chiplet needs integration precision the board-level product does not and "has to be built from scratch" (<https://xenospectrum.com/en/ntt-pec-staged-roadmap/>); I found no independent account.
6. **The packaged result is far from the headline.** With a real CMOS driver the chiplet shows 64 Gb/s and ~18 GHz, not 400 Gb/s.
7. **Process unknowns:** wafer diameter, yield and who runs the regrowth are not public in what I read.
8. **Rings may be good enough.** If microring CPO reaches 400 G per lane with acceptable heater power, the need is met another way.

## Candidates considered and dropped
| Candidate | Reason dropped | Link |
|---|---|---|
| Laser mass transfer of thin InP chips onto silicon photonics (Toray / Toray Engineering, with Tyndall at ECTC 2026) | 6,000 chips/min vs 4 for flip-chip at ±2 µm, but device operation after transfer not shown in anything I could open, stamp-based micro-transfer printing already does parallel placement, and the tool derives from machines already sold for micro-LED | <https://compoundsemiconductor.net/article/120422/Toray_develops_high-speed_III-V_chip_mounting_technology> |
| InP-on-silicon engineered substrates for lasers (SIMIT ion-cut; Soitec InPOSi in R&D) | Addresses the InP shortage, but lasers only match bulk InP (155 vs 164 mW), 100 mm only with a 2-inch donor, no donor-reuse or ageing data; 6-inch InP is the competing fix | <https://doi.org/10.1038/s41377-024-01389-2> |
| Single-mode polymer waveguide fibre-to-chip interface at 50 µm pitch (IBM) | Best evidence in the lane (JEDEC stress, <1.2-2 dB), but IBM calls it ready for commercial use at Bromont and plans licensing, Shinko lists a polymer-waveguide substrate "under development", and IBM has worked on it for a decade; market rule too risky | <https://arxiv.org/abs/2412.06570>, <https://www.shinko.co.jp/product/package/substrate/co-pkg.php> |
| Integrated magneto-optic isolators on silicon (Kyocera / Tohoku laser-annealed garnet; wafer-scale Ce:YIG preprint) | Real need (Faraday-rotator supply), industrial co-author, but 13.6 dB isolation and film loss of 69-91 dB/cm; new material in the fab; below the evidence floor | <https://www.newelectronics.co.uk/content/news/kyocera-and-tohoku-university-advance-silicon-photonics-with-integrated-optical-isolator-technology>, <https://arxiv.org/abs/2608.09003> |
| Glass substrates with ion-exchanged waveguides and detachable glass connectors (Corning, GlobalFoundries, Intel, Fraunhofer IZM) | Several incumbents already productising; needs the glass-core substrate ecosystem | <https://semiengineering.com/packaging-technologies-redefine-ai-and-hpc-scalability-limits-at-ectc-2026/> |
| Wafer-level edge-coupled test probes (NTT planar-lightwave-circuit probe; FormFactor/IHP) | Already commercial: FormFactor sells automated edge coupling at under 5 s per die | <https://www.formfactor.com/blog/2025/redefining-wafer-test-fully-automated-edge-coupling-for-silicon-photonics/> |
| Heaterless microring wavelength control (NewPhotonics) | Company announcement with no published measurements | <https://convergedigest.com/newphotonics-introduces-heaterless-micro-ring-modulator/> |
