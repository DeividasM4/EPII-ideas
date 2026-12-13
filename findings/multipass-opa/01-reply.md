# Reply, round 1: Multipass optical parametric amplifier with idler rejection and re-timing on every pass

New work for this reply: I extracted and read the full text of the two Stuttgart follow-up letters (Thannheimer et al., Kadriu et al.), downloaded the current Alpha datasheet and an older Alpha flyer and read their file dates, opened the granted patent page, the Light Conversion microscopy page and the Class 5 acquisition notice, and ran searches on power scaling, prices, market size and the Vilnius group. Where a search found nothing I say so.

## Answers

1. **Average-power ceiling** - *Position:* conceded for 20-80 W systems; defended only for a watt-level niche.

   *What limits it.* The only stated mechanism is the authors' own: "The main damage mechanism of PPLN crystals is green-induced infrared absorption", i.e. stray frequency-doubled pump light makes the crystal absorb the infrared beams. Longer signal wavelengths need longer poling periods, which generate more stray green, hence 5.1 W at 1.4 µm but only 3.6 W at 1.7 µm (Thannheimer et al., Opt. Lett. 51, 4268, <https://www.pi4.uni-stuttgart.de/publications/files/2026_optlett_thannheimer.pdf>). The focus is about 50 µm radius in both letters (51 µm in Kadriu et al., <https://www.pi4.uni-stuttgart.de/publications/files/2026_optlett_kadriu.pdf>). At 3 W, 76 MHz and 145 fs that is roughly 6 GW/cm² on axis (my arithmetic: 39 nJ, about 0.25 MW peak, area πw²/2). The papers give no data separating photorefraction, thermal lensing and peak-intensity damage, so I cannot rank them.

   *Scaling argument.* The Nature paper offers one sentence: "By scaling the spot size in the nonlinear crystal, optimization for either higher overall power ... is possible", plus an unquantified reference to large-aperture crystals. Holding intensity constant, 20 W needs a radius about 2.6 times larger and therefore a focus depth about 7 times longer (my arithmetic), which changes the cell from palm-size to something else. Nobody has published this, and green-induced absorption depends on average as well as peak power, so constant intensity may not be enough. This is not a credible quantitative argument and I do not present it as one.

   *Do the other two versions scale differently?* They use bulk crystals without poling: two 1.5 mm KTA crystals (DESY / Class 5) and one 6 mm LBO crystal (Institut d'Optique / Amplitude); neither uses BBO or BiBO. These materials are the ones used in high-average-power parametric amplifiers: a conventional KTA system has delivered 106 W at 1.75 µm (<https://opg.optica.org/ol/abstract.cfm?URI=ol-44-17-4287>, search extract), and a Southampton thesis notes LBO "does not suffer from ... photo-refraction or green-induced IR absorption as in lithium-niobate-based materials" (<https://eprints.soton.ac.uk/210235/1/Kienle_Thesis.pdf>, search extract). That shows the material is not the obstacle. It does not show the multipass cell works at power: the two demonstrations ran at 0.17 W and about 1 W of pump, the lower nonlinearity of these crystals needs microjoule pulses, and the Institut d'Optique claim that repetition rate can rise "arbitrarily beyond 1 MHz" is untested.

   *Any result at 10 W or more?* None found. A search for multipass idler-rejecting amplifiers at 10 W, 20 W or "tens of watts" returned only the five papers already known. The highest pump power applied anywhere is 5.1 W.

   *Share of sold amplifiers pumped at 5 W or less.* I found no figure: no market report, no vendor installed-base number. What I can show is that the segment exists as products. Stuttgart Instruments' own line is of this kind: an older flyer gives the pump as "> 7 W, 40 MHz", shared between the oscillator stage (up to 400 mW out) and the HP power stage (up to 2 W out) (<https://www.meetoptics.com/docs/Stuttgart%20Instruments/Flyer%20Alpha%20V03.pdf>). The multipass oscillator reaches up to 1.5 W signal near its damage limit, which equals the current HP specification of "> 1500 mW" (<https://s-instruments.com/assets/docs/alpha-datasheet.pdf>). Above that the method is already short: Light Conversion's 80 MHz microscopy source specifies > 2.5 W at 900 nm and its three-photon source > 2 W at 1300 nm (<https://lightcon.com/products/microscopy-sources/>).

2. **The incumbent has had idler elimination in-house since 2019 and has not shipped it** - *Position:* conceded; unexplained.

   I searched for a thesis, talk or paper from the Vilnius / Light Conversion authors saying what blocked a product and found only the 2023 proceedings paper and its preprint (<https://preprints.opticaopen.org/articles/preprint/Polarization-Based_Idler_Elimination_Enhancing_the_Efficiency_of_Optical_Parametric_Amplification/22179865>). No doctoral thesis by the first author turned up. The acquisition notice of 20 May 2026 describes Class 5's ARGO as having "market-leading conversion efficiency" and says nothing about multipass amplification (<https://www.class5photonics.com/news/light-conversion-acquires-class-5-photonics-gmbh/>). So the market leader holds the patent, employs its inventor, now owns the DESY partner, and still sells conventional designs. I have no evidence for why. One candidate reason follows from question 5: its products sell signal and idler together, and idler rejection throws half of that away.

3. **Is a multipass stage already inside something sold?** - *Position:* defended on the evidence, without a written answer from the company.

   - The HP module predates the multipass work. The older Alpha flyer already lists "HP module ... up to 2 W"; its file was created on 19 January 2023 (PDF metadata; link above). The Nature paper was received on 6 May 2025.
   - The HP module delivers a usable idler: 2.15-4.50 µm in the 2023 flyer and "500 mW at 3 µm" on today's page (<https://s-instruments.com/products/alpha/>). It also feeds the MIR module, which is offered in "Alpha HP MIR" configurations. An idler-rejecting cell discards the idler at every mirror, so it cannot be what is inside.
   - The HP module is offered with 1.5 ps pump lasers (current datasheet, example configurations). The multipass cell exists to fix walk-off of pulses of about 100 fs.
   - Company staff wrote in July 2026 that for this oscillator type "often a post amplification stage is required ..., increasing size and cost", called the multipass element "novel", and presented removing the post-amplifier as the result (Thannheimer et al.). The HP module is that post-amplifier; it adds 275 mm to the housing (current datasheet).
   - The HP figure has gone from "up to 2 W" (2023) to "> 1.5 W" (October 2026 datasheet), so there is no sign of a redesign for more output.

   Residual doubt: none of this is a statement from the company, and a custom unit could exist without a page. I did not contact the company.

4. **Freedom to operate in Europe** - *Position:* partly conceded; open risk.

   The patent page would not give me the granted claim 1 verbatim. As paraphrased from the B1 text, claim 1 requires at least two amplification stages and a "modification means" between them that *delays the idler pulse in time* so it no longer overlaps pump and signal; the one fragment I can quote is "separating an idler wave (AK) from propagation trajectory of the pump wave (KB) and the signal wave (SB)". Dependent claim 5 makes the modification means a birefringent crystal. According to the same reading, no claim mentions repeated passes through one crystal or dichroic mirrors; those appear only in the description (<https://patents.google.com/patent/EP3798723B1/en>). The Raytheon patent US 9,280,031 is listed among the family citations, so it was before the examiner and does not help.

   A lay reading, not legal advice: the Stuttgart cell removes the idler by transmitting it through the mirror, which is not a delay; the Institut d'Optique cell rejects the idler at dichroic mirrors but also contains a birefringent plate that re-times pump and signal, which sits closer to the claim. I found no licensee; the university's patent page returns 404. Because I could not read claim 1 in full, this stays unresolved. The family has no US or Chinese member, as the critic found.

5. **Efficiency once it is tunable** - *Position:* conceded.

   | Device | Wavelength | Signal only, % of pump power | Signal + idler, % | Source |
   |---|---|---|---|---|
   | Stuttgart multipass oscillator, tunable 1.4-1.85 µm | 1401 nm / 1622 nm | about 29 / about 25 (critic's arithmetic from "around 40%" quantum-normalised, which I accept); drops above 1.7 µm | same, idler discarded | Thannheimer et al. |
   | Stuttgart fixed-wavelength amplifier | 1700 nm | 32 | same | Nature paper |
   | Light Conversion ORPHEUS | peak | > 9 | about 13 | <https://lightcon.com/product/orpheus-f-hybrid-opa> |
   | Class 5 ARGO 2000 | peak | up to 13 | up to 25 | <https://www.class5photonics.com/news/introducing-argo/> (as read by the critic) |
   | Light Conversion TOPAS-PRIME (800 nm pump) | peak | not split | > 25 | <https://lightcon.com/products/topas-prime-opa/> (as read by the critic) |

   A full efficiency-versus-wavelength table for the tunable multipass devices does not exist in print; the two points above are all that is published. On this basis the advantage is about 2x in signal-only power against the best current 1030 nm-pumped product, and nil in total usable light against that same product. The 3-4x headline is withdrawn.

   Product lines that do not need the idler: two- and three-photon microscopy sources (700-1300 nm and 1300/1700 nm signal) and visible extensions made by doubling the signal. Lines that do need it: anything in the mid-infrared, including Stuttgart Instruments' own MIR module.

6. **Unseeded background and pulse contrast** - *Position:* conceded; the "cheaper seed" benefit is withdrawn for noise-sensitive uses.

   With the seed on, the diode-seeded amplifier shows 0.59% rms power noise (seed diode: 1.91% rms). The 110 mW seed-blocked figure is given as an upper bound of about 12%, with the true share "expected to be significantly smaller" by an argument in a supplement I have not read; no measured background fraction with the seed on is published (Kadriu et al.). The same group's oscillator-seeded version measures 0.08% rms over 2 h and intensity noise at the shot-noise limit above about 1.5 MHz, and its authors themselves write that diode-seeded amplifiers "have much worse noise characteristics" (Thannheimer et al.). So the low-noise variant keeps a pulsed, oscillator-type seed. The Amplitude paper still gives no number.

7. **Size of the prize for the system builder** - *Position:* conceded.

   I found no list prices or tender figures for adjacent pump power classes; searches returned only generic price bands from reseller pages, which I will not use. I found no customer or vendor statement that pump cost or heat load limits sales. In the narrowed claim the saving is not a pump power class at all: it is one amplifier module (275 mm of housing and its optics) in a 76 MHz source. I have no price for that module.

8. **Lifetime and alignment** - *Position:* conceded.

   Longest runs remain 24 h (amplifier) and 2 h (oscillator), both on open set-ups. No 500 h run, tolerance analysis or engineered enclosure is published by any of the three groups. The DESY layout with a translation stage per pass is the least product-like.

## Revised claim
A multipass, idler-rejecting PPLN gain stage can replace the separate power-amplifier module in oscillator-pumped, MHz-repetition-rate tunable femtosecond sources of up to about 1.5 W signal output (pump 5 W or less), giving a single-stage source tunable over 1.4-1.85 µm at about 25-29% pump-to-signal power efficiency, roughly twice the signal-only figure of current 1030 nm-pumped products. It does not apply to the 20-80 W amplifiers that make up the higher-power market, it gives no usable idler, and it does not at present allow a cheap diode seed where low noise matters.

Disclosures that go with the revised claim: the segment is real (Stuttgart Instruments sells exactly such a two-stage source) but I could not size it; the one company positioned to ship it is listed with 1-10 employees (<https://www.crunchbase.com/organization/stuttgart-instruments>, search extract); and its largest competitor holds a granted European patent whose reach over this design I could not determine.

## Concessions so far
- No result above 5.1 W pump exists; the PPLN version is damage-limited at 3.6-5.1 W; no quantitative scaling argument exists. The claim no longer covers 20-80 W systems.
- The bulk-crystal versions (KTA, LBO) are in power-tolerant materials but are shown only at 0.17 W and 1 W pump.
- The share of sold amplifiers at 5 W pump or less is unknown; the surviving segment is unsized.
- Efficiency advantage restated to about 2x signal-only and none in total usable light against the best current product; the 3-4x figure is withdrawn. The incumbent range "9-12%" was too narrow: 13% signal (ARGO) and > 25% combined (TOPAS-PRIME) are on sale.
- The idler is lost, which excludes mid-infrared product lines.
- Efficiency falls and output rolls off above 1.7 µm once coatings cover a product-like range.
- The diode-seed simplification carries an unquantified background and worse noise; withdrawn as a benefit for microscopy and spectroscopy.
- "Three independent companies" was wrong after 20 May 2026: Class 5 belongs to Light Conversion.
- "No wavelength-tunable unit has been reported" was out of date; the proposal missed three 2026 papers from the primary group.
- Why Light Conversion has not shipped idler elimination since 2019 is unexplained.
- Freedom to operate in Germany and France is unresolved; granted claim 1 was not read verbatim.
- No price evidence for the saving; no lifetime, tolerance or enclosure data.
- The Alpha HP module check rests on dated documents and inference, not on a statement from the company.

**Status:** CONCEDED-PARTIALLY
