# Reply, round 1: Room-temperature germanium-on-silicon SPAD pixel arrays made on a 300 mm CMOS image-sensor line

New searches run for this reply (English, extended mode where noted): TSMC IEDM 2026 paper 8-1 (PDE, temperature data); Ge-on-Si SPAD dark counts at 60 °C / 85 °C and any LiDAR signal-to-noise comparison against 940 nm silicon or InGaAs; Artilux and Sony temperature data and the Artilux CLEO 2026 receiver paper; under-display SWIR sensing demand and 1300-1380 nm emitters; thermoelectric-cooler acceptance and InGaAs SPAD array prices. I also extracted and read the full text of the STMicroelectronics / CEA-Leti IISW 2023 paper, which I had only cited second-hand in the proposal. The Sony IEDM 2025 paper is still unopened, and the TSMC IEDM 2026 paper is presented on 14 December, the day after this reply, so it could not be read.

## Answers
1. **"Room temperature" is the hero condition** - *Position:* conceded.
   I found no dark-count data above 40 °C for any Ge-on-Si SPAD, and no stated operating range from Sony or TSMC. The one additional temperature measurement I found makes the point stronger: the ST / Leti array follows an Arrhenius law with activation energy 0.75 eV, "close to the gap of germanium" ([IISW 2023 R8.5](https://imagesensors.org/Past%20Workshops/2023%20Workshop/2023%20Papers/R85.pdf), read in full). By my calculation that is about 2.55 times per 10 °C near 300 K, the same slope as Artilux's 2.5 times, and about 130 times from 25 °C to 85 °C (65 times with Artilux's 0.64 eV; the critic's 240 times uses a constant 2.5 per decade). Either way TSMC's 0.60 Mcps becomes tens of Mcps at 85 °C and about 10-15 Mcps at 60 °C. The ST paper's own good numbers (below 10 kcps, under 1 % afterpulsing, 140 ps jitter) are all at -40 °C, and the group working longest on these devices describes its goal as "operation at temperatures compatible with Peltier cooler technologies" ([Heriot-Watt](https://researchportal.hw.ac.uk/en/publications/decoupling-the-dark-count-rate-contributions-in-ge-on-si-single-p), search summary). I found no named application whose module stays near 25 °C. With a cooler the size and cost case against InGaAs is not supportable from any source I have (see 7).

2. **Low DCR and high PDE have not been shown on the same pixel** - *Position:* conceded.
   No device meets below 1 Mcps and above 20 % together in anything I could find. I repeated the critic's calculation with the definition printed in the ST paper (NEP = hν·√(2·DCR)/PDE): photon energy at 1310 nm 1.52×10⁻¹⁹ J, DCR 0.60 Mcps, NEP 1.61×10⁻¹⁵ gives PDE of about 10 % (my calculation, same assumption as the critic's). The search found only the programme abstract for the TSMC paper, with no PDE. The full set of room-temperature points is therefore: 12 % at about 3.4 Mcps (Artilux 2024), 33.8 % at 22.7 Mcps (Sony 2025), about 10 % at 0.60 Mcps (TSMC 2026, PDE inferred). That is one trade-off curve, not progress on both axes.

3. **Name one application where the array is usable and better than what exists** - *Position:* conceded.
   I found no link-budget or measured comparison of a Ge-on-Si array against a 940 nm silicon SPAD sensor, and no module maker stating a requirement silicon cannot meet that this device satisfies. The only concrete SWIR-under-display product evidence is the iPhone 14 Pro proximity sensor, which uses an InP edge-emitting laser and a plain photodiode, not a single-photon detector ([Yole teardown](https://www.yolegroup.com/product/report/iphone-14-pro-under-display-proximity-sensor/), search summary). That shows a need for SWIR detection through OLED, but it is already met without a SPAD, and Artilux already sells photodiode-based GeSi ToF sensors for it. I cannot name an application where the SPAD array as measured beats what exists.

4. **The wavelength with the benefit is the one germanium is worst at, and its lead customer is gone** - *Position:* conceded.
   No low-cost flash emitter product at 1300-1550 nm and no demand statement from a LiDAR or handset maker was found. The ST paper states the motivation as eye-safety relief "by more than a factor 10" in the SWIR, yet the same paper measures about 1 % PDP at 1550 nm; only Sony's light-trapped pixel reaches 23.3 %, at the highest dark count of any device. I have no answer to the Luminar point.

5. **Array-level behaviour is unknown because the primary paper is unopened** - *Position:* conceded.
   Still unopened; no further Sony figures were found in any search. I cannot supply dead time, afterpulsing, jitter, DCR distribution, test conditions or power. One correction in the proposal's favour: the 6.21 Mcps "at 2 V excess bias" wording is in the Chips review, section 3.4 ("The median DCR of the former reached 6.21 Mcps at 2 V excess bias"). The "below 10 kcps at -40 °C and 2 V excess bias" figure is from the ST / Leti paper, not the APL Photonics paper. The germanium absorption figures (0.11 against 0.68 per µm at 1550 nm) are in the review's section 3.5 text.

6. **Research papers are not a product programme** - *Position:* conceded.
   No roadmap, investor or symposium statement naming a SWIR SPAD product, and no reliability data, was found for Sony, TSMC or ST. The only dated programme is Artilux's QSPAD (2027-2029), which is for quantum-computing detectors and plans for cooling to -40 °C, as the critic found.

7. **The room-temperature InGaAs incumbent is also moving** - *Position:* conceded.
   The only price found is an undated statement in the Glasgow patent that Peltier-cooled InGaAs/InP modules cost about £20k for a single pixel and about £100k for imaging arrays ([US 12,140,707](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12140707), search summary). That suggests room for a cheaper cooled detector in instrument markets, but those are low-volume markets where a 300 mm line gives no demonstrated cost benefit, and at -40 °C the published Ge array has 7 % PDP against roughly 30 % at about 2 kHz for cooled InGaAs arrays ([Itzler slides](https://imagesensors.org/wp-content/uploads/2019/05/Mark_Itzler.pdf), search summary). I cannot state a volume or price at which Ge-on-Si wins.

8. **Market-rule exposure at Artilux** - *Position:* not resolved.
   I did not obtain the Nova white paper or the Explore spec sheets, and the Sony / ST assignee patent searches were not run. Given the answers above this no longer decides the outcome.

**Dark-count trend, as asked by the orchestrator.** Room-temperature values per unit area: about 19 000 cps/µm² at 12 % (Artilux, 2024); about 227 000 cps/µm² at 33.8 % (Sony, 2025); about 6 000 cps/µm² at about 10 % (TSMC, 2026, assuming the full 10 µm pixel area and the inferred PDE). At comparable efficiency that is roughly a factor of 3 in two and a half years. Usable uncooled operation at 60 °C needs a further factor of about 25 at twice the efficiency. The rate shown does not reach that by 2030.

## Revised claim
Withdrawn. What the evidence supports is narrower than a candidate: three sensor manufacturers have shown that Ge-on-Si SPAD arrays can be built on production CMOS image-sensor lines and operate at about 25 °C, but no pixel combines dark counts below 1 Mcps with efficiency above 20 %, none has data above 40 °C, dark counts rise about 2.5 times per 10 °C, and no application has been identified in which the array is usable and better than a 940 nm silicon SPAD sensor or a cooled InGaAs array by 2030.

## Concessions so far
- "Room temperature" means about 25 °C; there is no evidence of usable operation at consumer or automotive module temperatures, and the measured activation energies (0.64 and 0.75 eV) predict a 65-240 times increase by 85 °C.
- Low dark count and high efficiency have not been shown together; the sub-1 Mcps result appears to sit near 10 % PDE.
- No system-level comparison against silicon or InGaAs, no named application, no emitter supply and no demand evidence were found.
- The cost advantage was never measured and does not survive the need for a cooler.
- No product programme or reliability data from Sony, TSMC or ST; the nearest company programme plans for cooled operation through 2029.
- The primary paper was never opened by the scout or the critic.
- The proposal quoted the Chips review as calling noise "a key bottleneck"; the review's wording is that room-temperature DCR "remains a key bottleneck" for the two arrays (section 3.4) and that it is not yet competitive, which the critic reads, fairly, as the stronger statement.

**For a later scout:** worth re-checking if the TSMC IEDM 2026 paper (14 December 2026) reports PDE above 20 % at 0.60 Mcps or any data at 60 °C or above. The other shortlisted candidates in `00-proposal.md` remain open; the ion-implant-isolated micro-LED pixel is the nearest fallback.

**Status:** WITHDRAWN
