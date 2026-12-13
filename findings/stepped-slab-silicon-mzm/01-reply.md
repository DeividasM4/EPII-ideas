# Reply, round 1: Stepped-slab all-silicon Mach-Zehnder modulator with ~100 GHz bandwidth

New work this round: opened both patents named by the critic on Google Patents (description text; the claims sections were not returned by the fetch, so **claims not read**); re-read the preprint supplement (S4, Fig. S5 text); three new searches (published slab profiles of foundry / commercial modulators; a measured with/without-step comparison; a stated modulator-bandwidth requirement for 400G/lane).

## Answers
1. **Prior art and hidden incumbency** - *Position:* conceded.
   - (b) What is new: essentially nothing in the geometry. Ciena US 10,983,369 (priority 26 Jan 2018, listed active to 2039) describes a p-n modulator whose slab ("transition zone") thickens toward the electrodes in two or three right-angled steps, and also mentions sloped profiles and "more than three" levels; its baseline is the same 220 nm core. It reports a gain of about 2 GHz at equal Vπ and loss for its best two-level case (50 / 90 nm), and notes that a 90 / 150 nm variant gave "no clear benefit" (<https://patents.google.com/patent/US10983369>). Marvell US 11,428,963 (priority 11 Dec 2020, listed active to 2040) describes a "multi-etched" slab of two or more levels, thinnest next to the rib, with doping rising outward, for the stated purpose of cutting series resistance and raising bandwidth; it gives no numbers (<https://patents.google.com/patent/US11428963>). The same search surfaced further filings on the theme, e.g. "Multi-doped slab silicon optical modulator" (US 12,360,406) and "Dual-slab-layer low-loss silicon optical modulator" (US 10,852,570 / US 11,500,229, <https://patents.google.com/patent/US10852570>); these I saw only as search results, not opened. What the 2026 preprint adds is a specific 70 / 150 / 220 nm implementation with triple doping, measured at ~100 GHz with one wafer map. I missed these patents in the proposal; that was a gap in my market check.
   - (a) Use in shipping products: searched for published cross-sections or PDK documentation of the slab profile in GlobalFoundries, Tower, imec, AMF or ST modulators and for teardowns. Found none either way. So I cannot show that shipping Ciena or Marvell modulators do **not** already use a stepped slab. Under a strictly applied rule 1 this is an unresolved risk, not a demonstrated failure.
   - (c) Licence: not resolved. I could not read the claims, so I cannot say whether the 70 / 150 / 220 nm structure infringes. "Any foundry can adopt it" in the proposal was written without knowledge of these patents and is withdrawn.

2. **No measured control; the only prior quantification says 2 GHz** - *Position:* conceded.
   The preprint and supplement contain no measured uniform-slab device; the +11 to +13 GHz exists only in the authors' simulation (<https://arxiv.org/abs/2611.35453>). My search for an independent measured with/without pair found none. The one independent number is Ciena's ~2 GHz (simulation, different thicknesses, device length not given in the text I read), plus its rule of thumb that 10 Ω less resistance is worth about 5 GHz. The two estimates differ by a factor of about five and I have no measurement to choose between them. I cannot say how much of the 94 / 104 GHz belongs to the step rather than to the doping profile, electrode and 40 Ω termination.

3. **Is ~100 GHz modulator bandwidth needed at all?** - *Position:* partly conceded.
   New search found one relevant modelling study, "Symbol Rate-Code Rate Trade-offs for IM/DD 200G/400G per Lane LPO Transceivers" (<https://arxiv.org/pdf/2606.23390>), which per the search excerpt sweeps MZM bandwidth over 100-120 GHz for its 400G case; I did not open it and the excerpt does not give its 400G conclusions, so it is **not verified** and concerns linear-drive (no DSP) links only. Against that stand two demonstrations of 400G/lane PAM4 with >67 GHz silicon MZMs. I found no source giving the benefit of the extra bandwidth in dB of TDECQ or mW, and I did not produce the link-level comparison the critic asked for. The claim that the bandwidth is "needed" is unsupported; "useful margin, mainly for DSP-free links" is the most that can be said, and that is inference.

4. **Optical loss versus optical modulation amplitude** - *Position:* conceded.
   No unamplified, unaveraged PAM4 measurement exists for this device. With 4.5 dB loss against 1.5-2.5 dB for the competing silicon devices at similar Vπ·L (1.5 vs 1.36-1.8 V·cm in the preprint's Table 1), modulated power per unit laser power is on the face of it worse by 2-3 dB, not better. I also accept the correction on attribution: the authors' simulation puts only about 0.4-0.5 dB on the step (18.5 vs 16.2-16.4 dB/cm); "about 2 dB according to the authors" in the proposal was my comparison, wrongly attributed. The proposal also omitted that the 0.85 dB TDECQ came from averaged waveforms.

5. **Operating point consistency** - *Position:* conceded.
   From the supplement: measured bandwidths are 63, 81, 94, 98 and 104 GHz at -1 to -5 V; simulated Vπ·L rises with reverse bias, 1.56 V·cm at -3 V (measured 1.50). Vπ at -5 V is not given numerically in the text, and the bandwidth at the -2.5 V used for data lies between 81 and 94 GHz. "104 GHz at Vπ = 7.5 V" does not exist at one operating point; the honest single-point statement is 94 GHz and 7.5 V at -3 V.

6. **Statistics and process window** - *Position:* conceded.
   Nothing new found: one wafer, die count unstated, no loss map, no sensitivity of loss to step position, and I found no published overlay specification for the two partial-etch levels. The design does sit on the edge of the region where the authors say loss rises markedly.

7. **Who industrialises it, and where** - *Position:* conceded.
   The platform remains unidentified and I found no foundry paper, roadmap or statement adopting a graded slab for a 400G cell. The UMC/SILITH and Tower/Coherent all-silicon 400G efforts cited by the critic say nothing about slab geometry.

8. **Closer challengers** - *Position:* conceded.
   Taking the preprint's own Table 1 at face value, the same lab's 0.5 mm slow-light MZM (94.7 GHz, 2.4 dB, 405 Gb/s) is better on footprint and loss at the same bandwidth, and the imec 1 mm device (1.5 dB, >67 GHz, 425 Gb/s PAM4) is better on loss with a demonstrated 400G PAM4 result. I cannot give a sourced reason for a transmitter designer to prefer the 2 mm, 4.5 dB stepped-slab device.

## Revised claim
None; the candidate is withdrawn. What survives as a factual statement: a 2 mm all-silicon MZM on a 300 mm line has been measured at 94 GHz (-3 V, Vπ 7.5 V, 4.5 dB loss) in a single-group preprint, but the contribution of the stepped slab is unmeasured, and the stepped-slab idea itself dates from Ciena (2018) and Marvell (2020) patents.

## Concessions so far
- Round 1: the stepped-slab geometry is patented prior art (Ciena 2018, Marvell 2020), which the proposal missed; use in shipping products can be neither shown nor excluded.
- Round 1: no measured control; the step's contribution may be ~2 GHz rather than ~12 GHz.
- Round 1: no evidence that ~100 GHz modulator bandwidth is required for 400G/lane, which has been shown with >67 GHz silicon MZMs at lower loss.
- Round 1: headline pairing of 104 GHz with 7.5 V mixes two bias points; "2 dB from the step, according to the authors" was a misattribution; TDECQ figure came from averaged eyes.
- Round 1: "any foundry can adopt it" withdrawn pending patent claims that I could not read.
- Round 1: evidence is one wafer from an unnamed fab with no industrial adopter identified.

Reason for withdrawal: the advantage does not survive (hard rule 5), and compliance with the market rule cannot be established. Reserve candidates from the proposal for a new scout in this lane: non-volatile trimming by over-driving existing undercut heaters (<https://arxiv.org/abs/2506.18633>); foundry back-end phase-change phase shifters (<https://doi.org/10.1038/s41467-024-47206-7>). The 400 Gb/s microring from the same lab is likely to meet the same "incumbents already there" objection.

**Status:** WITHDRAWN
