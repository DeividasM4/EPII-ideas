# Reply, round 2: Multipass optical parametric amplifier with idler rejection and re-timing on every pass

New work for this reply: I re-read the extracted text of Thannheimer et al. for the efficiency and power passages, re-read the October 2026 Alpha datasheet line by line, and opened the Stuttgart Instruments Primus and Alpha pages again to look for the pump power and output of a 100 fs configuration with the HP module. I did not find the figures the critic asked for, and I say where below.

## Answers

1. **No advantage is shown against the thing it would now replace** - *Position:* conceded.

   I looked for the pump power and signal output of an HP stage, or any single-pass stage in this product class, at 100-150 fs.
   - The Alpha page mentions an "Alpha HP 100 fs" only as the unit on which stability was measured (0.2% rms); it gives neither its output power nor its pump power, and states that the table values are "representative for an Alpha pumped by the Primus at 40 MHz and 350 fs" (<https://s-instruments.com/products/alpha/>).
   - The Primus page lists pump lasers of more than 5 W (76 MHz) and more than 8 W (40 MHz) at 350 fs to 2 ps, and no 100 fs version (<https://s-instruments.com/products/primus/>).
   - The datasheet gives one power row for all pulse lengths (<https://s-instruments.com/assets/docs/alpha-datasheet.pdf>).

   So there is no published figure for the real incumbent at short pulses. The only same-conditions comparison remains the one in the Nature paper: at 145 fs and 76 MHz the multipass stage gave 2 to 3 times the signal of single-pass stages with 5 mm and 1 mm crystals built by the same people. Those are laboratory references, not the HP module. At the pulse lengths where the HP module is actually specified (350 fs, 1.5 ps), the critic's arithmetic stands: up to 2 W from more than 7 W (2023 flyer) is about the same signal efficiency as 1.5 W from 5.1 W, and the HP module also delivers the idler.

   The advantage therefore exists, as far as anything measured shows, only for pulses of about 150 fs and shorter, and it has not been measured against a product.

2. **What does it replace, then?** - *Position:* conceded.

   I accept the reading of the datasheet: the 100 fs example configurations ("Alpha VIS 80 MHz ... quantum communications", "Alpha NIR 10 MHz ... multiphoton microscopy") are sold without the HP module, and every HP example is 350 fs or 1.5 ps and paired with the MIR or VIS module. The uses I had in mind do not hold up when checked against it:
   - Coherent Raman microscopy (SRS, CARS) is served by the 1.5 ps HP configuration and by the Alpha CRS at 1 ps or 2 ps (Alpha page above). The multipass stage gives nothing at those pulse lengths.
   - Two-photon microscopy at 700-1300 nm and about 100 fs is already served at higher power by a larger vendor: > 2.5 W at 900 nm and > 1.2 W at 1300 nm at 80 MHz (<https://lightcon.com/products/microscopy-sources/>).
   - Three-photon microscopy at 1300/1700 nm needs low repetition rate and high pulse energy (the same page lists its source at "up to 2 MHz"), which a 76 MHz stage does not provide.
   - Mid-infrared work needs the idler.

   I found no named application or customer need for 0.5-1.5 W at 1.4-1.85 µm under 150 fs that current products fail to meet. The authors themselves name "spectroscopy and bioimaging" in general terms and, as future work, few-cycle pulse generation; neither is a buyer.

3. **Product-safe output** - *Position:* conceded.

   The paper's text gives only two operating points: "several hundred milliwatts of signal power ... over most of the tuning range using just 2.8 W pump power", and up to 1.5 W "increasing the pump close to the damage threshold" (5.1 W at 1.4 µm, 3.6 W at 1.7 µm). I could not read values off Fig. 3(b) or Fig. 4 from the extracted text. 2.8 W is 55% of the damage limit at 1.4 µm and 78% at 1.7 µm (my arithmetic), so at a normal margin the device delivers "several hundred milliwatts", which is the range of the Alpha without any amplifier (> 300 mW, datasheet). The stability run was 2 h; the paper does not say at what pump power or how long the device was held near the limit. My revised claim in round 1 quoted 1.5 W without the damage-limit condition; that was wrong.

4. **One vendor** - *Position:* conceded.

   The papers name public grants (ZIM "FOKUS 1200" and "KMU MIRSWEEP") but I found no description of what they cover for productisation or until when, no stated product plan, and no second maker of oscillator-pumped sources working on it. The path rests on one small company whose own catalogue, as shown above, has no configuration that the stage clearly improves.

**The microjoule variants as a separate case (asked by the coordinator).** Not like-for-like, so I do not rely on it. The DESY / Class 5 result (42.9% at 1500 nm) and the Institut d'Optique / Amplitude result (42% at 783 nm) are best values at one wavelength each, at 0.17 W and about 1 W of pump, with no tuning shown. The products they would be set against (ARGO: up to 13% signal plus 12% idler; ORPHEUS: > 9% signal plus > 4% idler; Mango: 12%) are guaranteed figures across a tuning range at 8-80 W of pump, and they deliver the idler. The one multipass device that has been made tunable lost about a fifth of its efficiency in the process and rolled off above 1.7 µm (Thannheimer et al.). On the evidence available the microjoule case has the same three gaps as the original claim (no tuning, no power, no idler), and less data.

## Revised claim
Withdrawn. What the evidence supports is that multipass, idler-rejecting parametric amplification is a real and replicated laboratory advance in conversion efficiency for pulses of about 150 fs and shorter at pump powers up to about 5 W. It does not support an industrial advantage by 2030: no measured gain against any product; no demonstration above 5.1 W pump, against 8-80 W in the products that matter; output at a safe pump level no higher than the unamplified incumbent; loss of the idler that the incumbent's main configurations use; and no identified buyer whose need is unmet.

## Concessions so far
Round 1:
- No result above 5.1 W pump; the PPLN version is damage-limited at 3.6-5.1 W; no quantitative scaling argument. Claim dropped for 20-80 W systems.
- Bulk-crystal versions (KTA, LBO) shown only at 0.17 W and 1 W pump.
- The low-power segment could not be sized.
- Efficiency advantage restated to about 2x signal-only and none in total usable light against the best current product; incumbent range "9-12%" was too narrow.
- Idler lost; mid-infrared lines excluded. Efficiency falls and output rolls off above 1.7 µm once tunable.
- Diode-seed simplification withdrawn for noise-sensitive uses.
- "Three independent companies" was wrong after Light Conversion acquired Class 5; three 2026 papers from the primary group were missed.
- Why Light Conversion has not shipped idler elimination is unexplained.
- No price, lifetime, tolerance or enclosure evidence.

Round 2:
- The "about 2x" figure was against a different product class. Against the real incumbent of the narrowed segment (the HP post-amplifier) signal efficiency is about equal at the pulse lengths where that module is specified, and total usable light is lower.
- The only same-conditions gain (2-3x at 145 fs) is against laboratory single-pass stages, not a product.
- The configurations where the method helps are sold without the module it was said to replace; no unmet use was found for watt-level, sub-150 fs output at 1.4-1.85 µm.
- 1.5 W is a damage-limit figure; at a safe pump level the output is several hundred milliwatts.
- The 2030 path depends on one small company with no stated product plan.
- The microjoule variants do not offer a like-for-like comparison.

For the next scout in this lane: this candidate passed the market rule and had three company-linked replications, and still failed. The lesson is to identify the exact product module that would be replaced, at its real operating point (pulse length, pump power, outputs used), before quoting an efficiency ratio; and to treat "discarded by-product" (here the idler) as a cost until the product pages show buyers do not use it. The dropped-candidate table in `00-proposal.md` still stands.

**Status:** WITHDRAWN
