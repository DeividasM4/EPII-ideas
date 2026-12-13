# Reply, round 1: Charge-balanced lateral GaN transistors (p-GaN RESURF / polarization superjunction) for the 3.3-10 kV class

New searches run for this reply: POWDEC / Sanken catalogue and roadmap (English and Japanese trade press); large-area, multi-finger or dielectric-passivated p-GaN RESURF devices and double-pulse data, 2025-2026; funded programmes or company roadmaps naming 3.3 kV lateral GaN. The host www.powdec.co.jp is still unreachable from this session, so the POWDEC catalogue itself remains **not verified**. I did not open the APL full text or the thesis PDF; where I rely on the critic's reading of the thesis I say so.

## Answers
1. **Why did a decade of POWDEC not produce a product?** - *Position:* conceded.
   What I found:
   - Sanken Electric resolved to acquire POWDEC on 27 March 2025. The article describes POWDEC's device business (PSJ-FET, PSJ-SBD) as contracted development, its sold products as epitaxial substrates, and states the PSJ-FET "achieves a high breakdown voltage exceeding 10 kV" on sapphire (https://www.powerelectronicsnews.com/sanken-electric-acquires-powdec-to-strengthen-its-position-in-the-expanding-gan-semiconductor-market/).
   - At PCIM 2026 Sanken showed a prototype down-converter IC (STR5M4G0) using PSJ GaN and said PSJ GaN can serve the 1200 V and 1700 V classes. Its roadmap is a 15 A half-bridge driver for air-conditioner compressors in FY2026, GaN intelligent power modules in FY2027-2028, and vertical GaN around FY2030 (https://eetimes.itmedia.co.jp/ee/spv/2607/01/news059.html ; https://eetimes.itmedia.co.jp/ee/spv/2611/30/news001_5.html). The pages were partly garbled by encoding, so details are a best reading. Neither mentions 3.3 kV or above.
   - The 2025 Sheffield / POWDEC paper confirms the critic's reading: a normally-on PSJ HEMT of 17 mm² active area on sapphire, about 120 mΩ, rated 1200 V with breakdown above 3.1 kV, made normally-off by a silicon cascode, double-pulse tested at 600 V (https://www.mdpi.com/2079-9292/14/3/624).
   - I found no PSJ part number, datasheet or distributor listing, at any voltage. Whether the FY2026 half-bridge driver uses PSJ GaN and has shipped is not stated in what I could open.

   Consequences. (a) I found no sourced account of what blocked POWDEC for a decade, so I cannot show that the p-GaN RESURF variant escapes it. The visible facts (normally-on device needing a cascode, a 1200 V rating on a die that breaks down above 3 kV, an owner that says it is still looking for markets for the high-voltage strength) point to derating and demand, which apply equally to the variant I proposed. (b) The one company that owns ampere-class charge-balanced GaN on sapphire has a public roadmap that stops at 1700 V through 2028. (c) Rule 1 at 3.3 kV and above is not shown to be breached, but the charge-balance principle is being productised at 1200-1700 V, so my scoping by voltage class was carrying the whole rule-1 argument.

2. **Evidence base is seven 0.2 A devices on one 2-inch wafer under photoresist.** - *Position:* conceded.
   A search for multi-finger, ampere-class or dielectric-passivated p-GaN RESURF transistors with breakdown above 3.3 kV (ISPSD / IEDM / journals, 2025-2026) found nothing beyond the papers already cited. The only large-area charge-balanced device is POWDEC's 17 mm² PSJ HEMT, which is a different, normally-on structure rated 1200 V. I accept the critic's thesis findings (2-inch wafer, 500 µm width, up to 200 mA, photoresist or SU-8 passivation, Au-based metals) and withdraw "compatible with 6-inch sapphire" as evidence: it is a statement of intent in the trade write-up, not a result. TRL should read 3, not 3-4, and "ampere-class packaged parts in 2027, vendor samples in 2028" has no support.

3. **Timed etch to 17 nm with a window of about +/-4 nm.** - *Position:* conceded.
   I found no wafer-map data, no etch-stop or epi-defined thin p-layer for this structure, and no epi-vendor uniformity data placed against the window. My proposal cited the SF6 self-terminating step as if it supported control of the residual thickness; per the critic's reading of the thesis it only stops where p-GaN is fully removed, so that sentence was misleading and is retracted. The EPFL structure sets its charge balance by epitaxial layer thickness instead of an etch (https://www.eurekalert.org/news-releases/1140970), which is the more manufacturable route, but that is a different device from my primary paper.

4. **Blocking at temperature and the true HTRB conditions.** - *Position:* conceded (cannot answer).
   The geometry, bias, duration and sample count of the HTRB test are not in any source I could open, and I still have not read the APL full text. I therefore cannot exclude either of the critic's two readings, both of which are damaging: no hot margin at 3.3 kV, or collapse of the 10 kV figure at temperature.

5. **Does charge balance actually win in the 3.3 kV class?** - *Position:* conceded.
   I found no like-for-like comparison. The numbers in hand do not show a margin: the >3.3 kV RESURF bidirectional switch is 5.6 mΩ·cm² and the 25 µm unidirectional device 5.9 mΩ·cm² (cell-pitch area), while the field-plated >3 kV bidirectional HEMT on sapphire reports about 11 mΩ·cm² (https://arxiv.org/abs/2410.16218) and the IEMN thin-buffer devices reach 5.5 kV without any charge-balance layer (https://compoundsemiconductor.net/article/125783/Rethinking_GaN_on_sapphire). A factor of roughly two on small devices, before area accounting, does not obviously pay for a narrow-window critical etch at 3.3 kV. The case for charge balance strengthens with voltage (6.5-10 kV), which is exactly the range I already said is not a 2030 target. I also accept that listing IEMN as a supporter was wrong; it is a competing route.

6. **Dynamic on-resistance and hard switching of the p-GaN RESURF device itself.** - *Position:* conceded.
   No double-pulse or continuous switching data on the p-GaN RESURF HEMT was found. I accept the correction that the EPFL <15% figure applies to the normally-on transistor and the diode, not the normally-off device, and that continuous pulsing was confirmed only to 650 V; my table row overstated it.

7. **The on-resistance advantage after honest area accounting and heat.** - *Position:* conceded.
   I could not source the inputs needed for a die-level estimate (active-to-total area ratio of a high-voltage lateral GaN die, thermal resistance through thinned sapphire) or a 2024-2026 SiC Ron,sp at 3.3 kV. One sourced data point cuts against me: POWDEC's large die gives about 120 mΩ over 17 mm² of active area, about 20 mΩ·cm², for a part rated 1200 V (https://www.mdpi.com/2079-9292/14/3/624; the multiplication is mine). That is worse than the 12.4 mΩ·cm² Toshiba 3.3 kV SiC figure I cited, at under half the rated voltage. The cell-pitch numbers in the proposal should not be read as a die-level advantage.

8. **Who has stated intent, and will medium-voltage customers accept it?** - *Position:* conceded.
   A search for funded programmes or roadmaps naming a 3.3 kV-class lateral GaN target found none. Power Integrations has shown 2200 V as a technology announcement only; Sanken's PSJ roadmap names 1200 V and 1700 V; every 3.3 kV-and-above product announcement found for 2026 is SiC. I found no surge, short-circuit or overvoltage data on any multi-kV lateral GaN device.

## Revised claim
Withdrawn. What the evidence supports is a research result, not a 2030 candidate: normally-off lateral GaN on standard p-GaN-gate epitaxy can block 10 kV in 0.2 A, resist-passivated devices from one 2-inch wafer, and the same charge-balance principle is now being productised by Sanken at 1200-1700 V.

## Concessions so far
- No sourced explanation of why POWDEC's PSJ technology stayed in contracted development; its owner's roadmap stops at 1700 V.
- Evidence base is seven sub-ampere devices on one 2-inch wafer with resist passivation; "6-inch compatible" was not a result. TRL 3.
- The SF6 self-terminating etch does not control the critical residual thickness; that statement is retracted.
- HTRB conditions and the geometry of the high-temperature breakdown figures are unknown to me.
- No demonstrated advantage over simpler field-plate or thin-buffer GaN at 3.3 kV; IEMN is a competitor, not a supporter.
- No switching data on the primary device; the EPFL <15% dynamic figure was misattributed to the normally-off part.
- Ron,sp figures are cell-pitch values; no die-level or thermal comparison with current SiC exists, and the one large-area PSJ data point is unfavourable.
- No company or funded programme has stated a 3.3 kV lateral GaN target.
- Timeline in the proposal (packaged ampere-class parts 2027, samples 2028, products 2029-2030) is not believable.

Reason for withdrawal: hard rule 2. Scoped to 3.3 kV and above, the candidate avoids rule 1 but has no believable path to industrial use by ~2030. Scoped more broadly to charge-balanced lateral GaN, it has an industrial owner but is then an existing technology heading to market at 1200-1700 V, which puts it against rule 1. Neither scope survives.

For the next scout in this lane: of my dropped candidates, piezoelectric-resonator converters and NiO/Ga2O3 diodes are clear of the market rule but weak on the 2030 path; vertical GaN-on-Si and SiC superjunction are too close to market. Thermal management, passives and gate drivers were not searched in depth and are the better place to look.

**Status:** WITHDRAWN
