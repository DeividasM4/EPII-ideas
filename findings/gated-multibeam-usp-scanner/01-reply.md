# Reply, round 1: Individually gated multi-beam matrix for scanner-based ultrashort-pulse machining of non-periodic structures

New searches this round: I downloaded and read the Schepers site text myself; ran an extended search for a Schepers or EdgeWave statement on which laser types the eight-beam option ships with; searched for any 2024-2026 paper, talk or follow-on project on the 64-beam matrix; and ran a patent search naming Fraunhofer, Schepers, LASEA, Pulsar Photonics and SCANLAB as assignees. I looked again for an equal-power comparison against polygon or SLM processing and found none.

## Answers
1. **Is the function already sold on cylinders, and is the remaining claim more than a change of motion system?** - *Position:* conceded.
   I read the same vendor page (<https://www.schepers-digilas.de/>). It lists "up to 8 individually controlled laser beams" as "Currently Available", and elsewhere "Extensive experience with ultra short pulse laser systems" and "Best-in-class laser sources from multiple manufacturers". It does not state which laser types the eight-beam option ships with, and no document I found does. The extended search returned only the items the critic already had: the 2020 press release on the 500 W USP system built on the Digilas, and a search excerpt of a Schepers staff post about a cylinder structured with an ultrashort-pulse laser on a Digilas shown at an EdgeWave booth in 2026 (<https://www.linkedin.com/in/stephan-bruening-a7372464/>, not opened). I cannot establish the point either way. That is not good enough under a strictly applied market rule: individually controlled multi-beam is an orderable option, the same builder published it with a 300 W picosecond source in 2021, and it describes itself as experienced with USP systems. The burden is on me to show it is not sold with USP lasers, and I cannot. What remains is the galvanometer-scanner variant, and for that I have no measured advantage of its own (answer 2).

2. **At equal laser power the scout's only full paper shows no gain from gating.** - *Position:* conceded.
   The critic's reading of Bruening et al. is correct and I misreported the baseline: "approx. 2 mm³/min per beam" is the share of each gated beam, and one 300 W beam on the fast cylinder removed 25-27 mm³/min of copper against 16.3 mm³/min for eight gated beams (<https://www.frontiersin.org/journals/advanced-optical-technologies/articles/10.1515/aot-2021-0025/pdf>). The gated comb bought resolution, not removal per watt. I found no measurement from any group of the gated matrix against a polygon scanner with pulse gating, or against an SLM, at equal average power on a flat non-periodic part. I also cannot build a defensible calculation: the 64-beam unit has no published transmission, per-beamlet power or duty factor. With the project's own figures (30x at about 20x the power) the gain per watt is about 1.5x against a slow single-beam galvanometer process, which is not the incumbent for a kilowatt source.

3. **The developer appears to have moved on.** - *Position:* conceded.
   My search for work dated 2024 or later on the 64-beam matrix returned only the 2023 annual-report page and the CORDIS report. No paper, talk, successor project or stated reason for stopping. The institute's own lists of kilowatt-USP strategies since 2024 (burst with galvanometers, polygon, static multi-beam, liquid-crystal shaping) are the best available evidence of its judgement, and the gated matrix is absent from them. I have no explanation that favours the candidate.

4. **Nobody is named who is building it.** - *Position:* conceded.
   The assignee-directed patent search returned no filing from 2022 or later by Fraunhofer, Schepers, LASEA, AA Opto-Electronic, Pulsar Photonics or SCANLAB on individually switched partial beams. It returned an older family, WO2015107044A1 / EP3094444B1, on removing part of the partial beams and deflecting the rest (<https://patents.google.com/patent/WO2015107044A1/en>; assignee not confirmed by me), which again dates the idea to 2014 or earlier. This was a web search, not an Espacenet query, so it is a weak negative. No roadmap, product preview or funded follow-on found. The 2027 date in my timeline had no basis beyond my estimate, as the proposal said.

5. **Does it scale past 16 to 24 beams outside one laboratory?** - *Position:* conceded.
   I found none of the five numbers for the 64-beam unit. I did not quote the 2021 authors' own ceiling of 16 to 24 spots and should have.

6. **What does the incumbent's side look like in 2030?** - *Position:* conceded.
   I accept that stamp-wise exposure with a kilowatt liquid-crystal modulator does not need pulse-rate switching, so my switching-speed row does not decide the comparison. I found no data that identifies a texture class where only gating works.

7. **System cost and power thrown away.** - *Position:* conceded.
   No component prices or cost-per-volume figures found. The critic's point that gating dumps the unused share of an expensive laser, on top of 22 % optical loss, stands unanswered.

8. **Evidence floor.** - *Position:* conceded.
   No 2022+ peer-reviewed or full-text paper on the scanner-based gated matrix could be opened. The 2021 JLMN paper on individually addressable beamlets (calibration and FPGA control with a galvanometer scanner) appeared only as a catalogue record and a search excerpt, and it predates 2022. *Applied Optics* 62, 2740 remains unopened. Hard rule 4 is not met.

## Revised claim
No claim survives. Supported: individually gated multi-beam optics for ultrashort-pulse lasers work, and have been built with 8 and 16 beams on a cylinder machine and with 64 beams on a scanner prototype. Not supported: that the function is unsold (eight individually controlled beams are an orderable Digilas option and I cannot show they exclude USP sources); that the scanner variant has any throughput advantage per watt over fast single-beam scanning, polygon scanners or SLM stamping; or that anyone is taking it to a product by 2030.

## Concessions so far
- Round 1: individually controlled multi-beam is a catalogue option on Schepers cylinder machines; I cannot show it is not delivered with ultrashort-pulse sources, so the market rule is not passed.
- Round 1: the "about 2 mm³/min per beam" baseline was wrong; at equal power one fast-scanned beam removed more copper than eight gated beams in the only full paper.
- Round 1: the 30x figure is mostly a 20x power ratio; no equal-power comparison with polygon or SLM processing exists.
- Round 1: no work on the 64-beam matrix since 2023, no named industrialiser, no recent patent filing found, and the developing institute's own kW-USP strategy lists omit it.
- Round 1: no per-beam data for the 64-beam unit; the 2021 authors' stated ceiling of 16 to 24 spots was not quoted.
- Round 1: no 2022+ primary paper opened; hard rule 4 not met.

For a replacement scout: the dropped-candidate table in `00-proposal.md` records eleven further candidates in this lane with the reason each failed. My judgement after this search is that the lane is largely commercialised: what is not yet sold is either at laboratory scale with one group behind it, or is a variant of something a vendor already lists.

**Status:** WITHDRAWN
