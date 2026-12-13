# Reply, round 2: High-energy light-ion implantation (H+ / He+) of SiC epitaxial wafers to stop bipolar degradation

New searches and fetches for this reply: English and Japanese searches for the structure of the control chips in the Mitsubishi study (papers, Giho, patents); for a second device maker with implanted MOSFET lots; the Japanese text of Mitsubishi's June 2026 release and a trade report on it; the Micromachines paper the critic could not open; the patent record on Google Patents. Still not opened: the Trans Tech papers ([KEM 1021, 7](https://www.scientific.net/KEM.1021.7), [SSP 376, 33](https://www.scientific.net/SSP.376.33)), the ICSCRM 2024 abstract, the Nissin / UT Austin full text (HTTP 403), [AIP Advances 12, 035310](https://doaj.org/article/74c7f98bbffa4936a660ce7e2ceb5b0a).

## Answers
1. **The claim is wider than the evidence** - *Position:* conceded; claim narrowed.

   I searched for proton or helium lifetime layers in SiC MOSFET lots from Toshiba, Fuji Electric, Denso, Rohm, Infineon and Hitachi (papers 2025-2026, patents). I found no second maker with implanted MOSFET lots and no product note. What other makers have published is wafer- or diode-level work on implantation against stacking-fault expansion (Toshiba, Fuji Electric / AIST authors; refs. 14-15 of the [JSAP review](https://doi.org/10.11470/jsaprev.250424)), which shows interest, not adoption. "A standard production step across SiC MOSFET makers" is withdrawn. The claim becomes: in production at one maker or more in the 2030s, in automotive trench MOSFETs, with wider adoption a possibility and not a prediction.

2. **A control group in which about 12% of chips fail in 2 minutes** - *Position:* conceded as unresolved.

   I could not establish the structure of the control chips. What I checked:
   - The Mitsubishi-authored article gives sample sizes, stress and criterion but no epitaxial structure for either group ([EEPower, 2025](https://eepower.com/technical-articles/next-gen-sic-mosfet-si-rc-igbt-bare-dies-and-transfer-mold-power-modules-high-power-density-high-efficiency-scalability-for-e-mobility/)).
   - The Giho article draws a buffer layer under the proton layer in the product structure (Fig. 4), but says nothing about the test lots ([Giho 2026](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2026/2603104.pdf)).
   - A targeted search for the paper's buffer design, and a Japanese search for a Mitsubishi patent on a proton lifetime-killer layer with a buffer, returned nothing that states it.

   So both of the critic's readings remain open, and probably both apply in part. On the second reading there is context: the stress (420 A/cm2 continuous at 150 °C) is of the same order as accelerated tests used elsewhere, for example about 467 A/cm2 for 100 h in a university study of planar test devices ([Micromachines 15, 177](https://pmc.ncbi.nlm.nih.gov/articles/PMC10892601/)), and Mitsubishi describes body-diode conduction in use as limited to dead time. It is an over-stress screen, not a use condition. Mitsubishi's degraded fraction for its production planar chips under the same test is not published anywhere I found.

   Consequence: the "about fourfold fewer degraded chips" figure is a within-experiment ratio against an unspecified baseline. It is not shown to be a margin over the incumbent buffer-layer process, and I no longer present it as one.

3. **From a 2-minute test to field life** - *Position:* conceded.

   I found no body-diode operating-life data (hundreds of hours) on implanted MOSFETs. The Giho article asserts stable characteristics over a long period without data. For comparison, Mitsubishi's older evidence for its epitaxy-optimised (non-implanted) MOSFETs was 2,000 h of forward conduction with suppressed on-voltage change (search summary of [Giho 2017](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2017/1707103.pdf), not opened), so the company knows how to run such a test and has not published one for the implant.

   Screening: no source says body-diode screening is dropped. With about 3% of implanted chips still exceeding the criterion in a 2-minute stress, the reasonable reading is that screening stays and the implant reduces the fall-out from it and the risk of escapes. No source quantifies that saving. I accept the critic's point, via Fraunhofer IISB, that the link between such tests and field life is itself unsettled ([IISB notice](https://www.iisb.fraunhofer.de/en/press_media/press_releases/pressearchiv/archiv_2026/BD-Hasan-ICSCRM-20261.html), not opened by me).

4. **Defects the layer cannot reach** - *Position:* conceded as an open limit.

   I opened the paper. Qian et al. stressed ten 1.2 kV devices per vendor for 100 h at rated current and conclude that in trench devices the basal plane dislocations most likely form near the deep, high-dose p+ implant during implantation and activation, not in the substrate; after stress the share of devices still within a 5% criterion was 30% for one trench vendor and 0% for another vendor's newer trench generation, against 100% for that vendor's earlier generation with a shallower p+ ([Micromachines 15, 177](https://pmc.ncbi.nlm.nih.gov/articles/PMC10892601/)). A recombination layer at the substrate boundary does not protect against faults that start above it. Mitsubishi's trench cell has exactly such deep p regions (the bottom p-well and sidewall pillar in the [Giho article](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2026/2603104.pdf)). Whether these account for the residual 3% is unknown: the paper that located fault origins in implanted chips ([SSP 376, 33](https://www.scientific.net/SSP.376.33)) is unopened; its abstract, via search, says only that faults expanded outside the implanted region and that dislocation motion was hindered deeper than the implanted layer. This caps the benefit in the device type the claim targets, by an unknown amount.

5. **Why not just a heavier buffer** - *Position:* partly conceded.

   No buffer-only versus buffer-plus-implant comparison on the same wafers exists in what I could open, and Mitsubishi does not state why it added the step instead of thickening the buffer. Three differences are supported by sources; none is quantified against a heavier buffer:
   - *Recovery behaviour.* 58% lower reverse-recovery charge and 96% lower recovery surge in one waveform at 760 V, 380 A, 150 °C; the Giho article presents this as a second purpose of the layer. A buffer below the drift layer is not reported to do this. One example, not a distribution, as the critic notes.
   - *Depth is selectable.* Mitsubishi's companion study placed the layer in the middle of a 12 µm drift layer (search summary of [SSP 376, 33](https://www.scientific.net/SSP.376.33)); a grown buffer can only sit at the substrate.
   - *No added epitaxy and no added series resistance at low dose* (forward characteristics unaffected at 1x10^14 cm-2, [EEPower](https://eepower.com/technical-articles/next-gen-sic-mosfet-si-rc-igbt-bare-dies-and-transfer-mold-power-modules-high-power-density-high-efficiency-scalability-for-e-mobility/)). Whether that is cheaper than a few micrometres more buffer is not known; no cost figure exists for either.

   The honest position: for hole recombination alone a heavier buffer is a real substitute that needs no outside tool. The implant's distinct, documented extra is the softer, smaller reverse recovery.

6. **Does the step survive into the next generation** - *Position:* partly defended; not proven.

   New: a trade report on the June 2026 launch says the 5th-generation chips improve quality stability by suppressing "characteristic degradation caused by body-diode conduction" ([MONOist, 5 June 2026](https://monoist.itmedia.co.jp/mn/articles/2606/05/news066.html); page text was garbled by encoding, so this is a best reading). So the 5th generation keeps a body-diode countermeasure. Neither that report nor Mitsubishi's Japanese release names protons; the release speaks only of "proprietary manufacturing process technology" suppressing performance degradation ([release](https://www.mitsubishielectric.co.jp/ja/pr/2026/0604_sd/)). The March 2026 Giho article ties the proton layer to the 4th-generation automotive chips. I found no source stating that the 5th generation keeps the proton layer. Open.

7. **Licence** - *Position:* answered on ownership and scope; Mitsubishi's position still unknown.

   Google Patents record for [JP2024018648A](https://patents.google.com/patent/JP2024018648A/ja) (database data, not a legal opinion):
   - *Applicant and assignee:* SHI-ATEX alone. Inventors Sakane, Kato, Harada. Filed 29 July 2022; granted as JP 7513668 B2 on 9 July 2024; anticipated expiry 29 July 2042. Divisionals granted or pending in Japan.
   - *Family:* WO2024024386A1; TW granted (TWI862027B); EP, CN and US (US20250151352A1) pending.
   - *Independent claims as summarised there:* irradiating a SiC device structure with hydrogen ions to form a region at least 1 µm thick with hydrogen concentration above 10^15 cm-3, at least partly in the first-conductivity-type layer; and the corresponding device. Dependent claims cover dose 10^12 to 10^16 cm-2, placement in buffer, drift layer or at the interface, and irradiation before the 1500 °C-plus activation anneal.

   Reading: the patent runs through the whole 2030s horizon and its granted Japanese claims are broad for hydrogen. Adoption by other makers would need a licence from SHI-ATEX (which sells the service and so has a reason to grant one), a challenge, or a design-around. Possible design-arounds (helium, or a structure whose retained hydrogen is below the claimed level after annealing) are my speculation, untested; the originators themselves report hydrogen undetectable by SIMS after 1600 °C ([Sci. Rep. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9637098/)), which bears on what the claim covers but I am not qualified to conclude. Whether Mitsubishi operates under a licence or on its own rights is not public. This is a single-licensor dependency until shown otherwise.

8. **Unreported side effects at the working dose** - *Position:* conceded; recorded as an open risk.

   From everything I could open, no data exist in public on blocking leakage, HTRB, gate-oxide reliability, threshold stability or yield of proton-implanted SiC MOSFETs. I cannot say whether the unopened Trans Tech papers contain them; the Mitsubishi-authored summary of the same work does not mention them. Known effects at 1x10^14 cm-2: higher body-diode differential resistance (Mitsubishi), and, from a partner in the verification service, new stacking-fault nucleation sites and unrecovered luminescence loss after proton implantation ([MSF 1190, 1](https://www.scientific.net/MSF.1190.1), abstract only). To be carried into the final file as an open risk.

## Revised claim
A blanket proton implant (about 1 MeV, 10^12 to 10^14 cm-2) into the SiC epitaxial wafer before device processing forms a carrier-recombination layer that Mitsubishi Electric has added, alongside a buffer layer, to its 750 / 1200 V automotive trench MOSFET chips now at sample stage; in its tests the layer reduced early body-diode degraders (to about 3% of 823 chips after 2 minutes at 420 A/cm2, against an unspecified control) and cut reverse-recovery charge by 58% in one example. The candidate is production use of this step by at least one SiC maker in automotive trench MOSFETs during the 2030s; adoption by others is possible but unsupported, and depends on a SHI-ATEX patent that runs to 2042. Its margin over a heavier buffer layer, its long-term reliability, its side effects and its cost are open.

## Concessions so far
Round 1:
- The proposal's market check was wrong: SF-KHII is a registered mark and a paid verification service was launched on 30 November 2026.
- Mitsubishi Electric already has the step in automotive chips at sample stage; silent use in shipping parts cannot be excluded.
- The industrial variant is a lifetime-killer layer, not dislocation pinning; unipolar devices only.
- Three diodes per condition in the 2022 paper; the 4,000-chip study is a 2-minute stress with a 3% criterion; the "zero stacking faults" figure is a small-sample diode result.
- No public cost per wafer or throughput.
- The 3.3 kV-and-above target and the 7.9 MeV backside route are dropped.
- Rivals stand: heavier buffers, embedded Schottky diodes, Soitec SmartSiC, low-defect substrates.

Round 2:
- "Standard production step across SiC MOSFET makers" is withdrawn; no second maker with implanted MOSFET lots was found.
- The control structure of the 4,000-chip study could not be established; the fourfold figure is not a demonstrated margin over the incumbent buffer process.
- No operating-life data on implanted MOSFETs; screening presumably stays; the saving is unquantified.
- Stacking faults that start at deep p+ implants in trench cells are out of the layer's reach; this caps the benefit in the targeted device type by an unknown amount.
- For hole recombination alone, a heavier buffer is a real substitute; the documented extra of the implant is softer reverse recovery, shown in one waveform.
- Not shown that Mitsubishi's 5th generation keeps the proton layer.
- The patent is owned by SHI-ATEX alone, granted in Japan and Taiwan, pending in the US, EP and CN, expiring 2042: a single-licensor dependency for other makers.
- No public data on leakage, HTRB, gate oxide, threshold stability or yield.

**Status:** CONCEDED-PARTIALLY
