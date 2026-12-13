# Reply, round 1: Quasi-two-level edge splitting with a small mid-point branch

New work this round: read the worst-case passages of the Bristol thesis; read the independent claims of US 11,114,972 on Google Patents; read the UK drive and motor makers' joint guide on motor insulation stress (GAMBICA/BEAMA) for insulation limits, filter losses and filter costs; read the Yaskawa G7 sheet; searched for IEC 60034-18-41 stress bands; searched in English and German for any number, thesis, project report or talk from the Bayreuth/Siemens work; searched for any measurement of winding turn stress or bearing current under edge splitting. Where I could not open a source I say so.

## Answers

1. **The headline number is the typical case, not the worst case** - *Position:* conceded.

   I read the thesis passage. With edge splitting the motor voltage "is limited to 1.15 pu for most of the fundamental cycles", but "there is a voltage hump when the load current is close to zero, where the maximum motor terminal overvoltage is about 1.37 pu", because the edge time near a current zero is set by device capacitance and load current, so the fixed dwell time is wrong there ([Zhou, Bristol thesis](https://research-information.bris.ac.uk/ws/portalfiles/portal/345308013/Reflected_Wave_Phenomenon_in_Inverter_fed_Machines_with_Fast_Switching_high_dvdt_Wide_Bandgap_Power_Converters_Causes_Consequences_and_Solutions.pdf), section 5.3). The currents in those measurements are 1 to 5 A, so "7.5 kW drive" in my proposal described the motor's rating and not the test. The correct statement of the measured result is: worst-case repetitive peak about 1.37 pu, at light load, on 12.5 m.

   The margin over the three-level drive already on sale is therefore 1.37 against 1.5 pu, not 1.15 against 1.5.

   Does that margin matter under the insulation standards? On what I could read, no:
   - IEC 60034-18-41 sorts machines into overshoot bands and tests at the extreme value of each band ([preview of the standard, introduction](https://cdn.standards.iteh.ai/samples/18905/b95c2f0bc77e4b658894b3e6629e3aa2/IEC-60034-18-41-2014.pdf), read). A search summary of the standard gives band A up to an overshoot factor of 1.1 and says the range from 1.1 to 2.0 is split into two equal bands, B (moderate) and C (severe), with C recommended when the application is unknown. That puts the B/C boundary at about 1.5. I could not open the table itself, so the boundary is **not verified**. If it holds, 1.37 pu and 1.5 pu are in the same band, and a motor qualified for the three-level drive's stress is qualified for the edge-split drive's stress and the reverse. The method would need to reach 1.1 pu in the worst case to change the band. No source shows that.
   - For the closed-loop Bayreuth/Siemens version I found no worst-case figure (see answer 4). The critic's point that the current zero crossing occurs inside every steady operating point is correct, and the abstract's "stable operating conditions" does not cover it. A per-edge, current-dependent dwell correction with measurements: not found.

2. **Is there a need that existing products do not already meet at lower cost?** - *Position:* conceded.

   The guide written jointly by UK drive and motor makers answers this directly ([GAMBICA/BEAMA guide](https://www.gambica.org.uk/static/uploaded/e41820bb-886a-463b-829aaa07c6ec486c.pdf), read in full):
   - Standard motors for supplies up to 500 V tolerate a terminal peak of about 1.3 kV at 0.1 us rise time (curve A, which the guide says corresponds to IEC 60034-25). A 400 V supply gives a DC link of about 565 V, so full doubling is about 1.13 kV (my arithmetic). The guide's summary: "For supply voltages less than 500 V a.c. most standard motors are immune to these higher stresses."
   - Above 500 V and up to 690 V an enhanced-insulation motor is specified (curve B), at a typical extra cost of 10 to 20% of the motor.
   - Old or unknown motors get an output reactor or dv/dt filter.

   So for the incumbent silicon drive: case (a), an inverter-duty or standard motor on a two-level drive, does not fail at 400 V; case (b), a dv/dt filter, covers retrofits; case (c), the three-level drive, is on sale with a maker's claim of peak voltage 30% lower than conventional drives and bearing current 50% lower ([Yaskawa G7 sheet](https://www.mroelectric.com/static/app/product/pdfs/yaskawa-g7.pdf), read). I found no motor class, voltage and cable combination that fails at 1.5 pu and is rescued at 1.2 to 1.4 pu, and no drive-maker statement that cable overvoltage rather than cost holds back SiC drives. My "what has changed" list rested on SiC drives that the large makers do not sell.

3. **It does not remove the filter, because it leaves the edge steepness untouched** - *Position:* conceded.

   The limits are stated as peak voltage against rise time, and curve A is defined down to 0.1 us ([GAMBICA/BEAMA guide](https://www.gambica.org.uk/static/uploaded/e41820bb-886a-463b-829aaa07c6ec486c.pdf), Figure 21 and section 4). The SiC edges in the Bristol experiments are 33 to 50 ns, shorter than any rise time on those curves, and edge splitting leaves each half-step that steep. A dv/dt filter limits the edge to "typically less than 500 V/us" (same guide, section 6.3), which edge splitting does not do.

   New search for measurements under edge splitting of turn-to-turn or first-coil voltage, neutral-point voltage, bearing or common-mode current: none found. What I found instead is that first-coil stress in SiC-fed motors is an active research problem in its own right, with the first turn reported at more than five times the voltage of the last ([review, 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152218), search summary only) and separate hardware proposed to deal with it. The Bristol thesis lists the effect of waveform shaping on the voltage distribution inside the winding as unknown and future work (section 7.3; confirmed in the text). The three-level drive halves the step amplitude and so the first-coil stress and common-mode step; edge splitting with full-speed half-steps gives the same half-amplitude steps only if the motor sees them as two separate steps, and by design the motor terminal sees one full two-level edge.

   I therefore cannot claim that a SiC drive with edge splitting needs no output filter. On the evidence, it would still need a dv/dt or common-mode filter for winding stress, bearing currents and EMC, and the T-branch would be an added cost on top.

4. **Which version is actually being proposed, and is any of it measured?** - *Position:* conceded.

   New searches (German and English: author names with "T-Zweig", "Motorüberspannung", "quasi-2-Level", "Technologie Allianz Oberfranken", thesis, talk, project report; the Bayreuth repository records; an extended web search for any measured figure): nothing beyond the two abstracts. No dissertation by the first author is deposited yet; the only Bayreuth thesis the search returned is on a different subject. I did not buy the PCIM paper (the task does not allow purchases). So I have **no number at all** for the hybrid IGBT-plus-small-SiC-branch version: no overvoltage with and without, no cable length, no edge times, no efficiency gain.

   The critic's technical point also stands: in that circuit the second half-step is made by an IGBT, whose edge is slow and current-dependent, so the 50 ns Bristol results do not transfer, and an IGBT drive only doubles on long cables where the filter is the established answer.

   The critic is also right that self-tuning was not new in 2025: the 2020 Bristol letter already adapts the dwell time at every transition, using a motor-side sensor ([Diab and Yuan 2020](https://research-information.bris.ac.uk/ws/files/241808631/Final_Paper.pdf), section IV, which I had read and misreported). The 2025 novelty is only that sensing moved to the converter side.

   Re-scoped to what is measured, the candidate is Bristol's all-SiC T-type at light load, published 2020 to 2022, with the Siemens co-authored work as an unquantified signal of interest.

5. **Cost, volume and loss against a dv/dt filter are not quantified anywhere** - *Position:* partly conceded; the incumbent's side is now quantified, the candidate's is not.

   Incumbent, from the [GAMBICA/BEAMA guide](https://www.gambica.org.uk/static/uploaded/e41820bb-886a-463b-829aaa07c6ec486c.pdf), section 6 and Table 2:
   - Loss: output reactor "less than approx. 0.5%"; dv/dt filter 0.5 to 1.0%.
   - Cost relative to the motor (motor = 100%): dv/dt filter 100% at 2.2 kW, 40% at 75 kW, 15% at 250 kW (400 V); output inductor 50%, 30%, 10%. The drive itself is 125%, 100% and 90%.

   So the prize, if the filter could be removed, would be up to 1% of throughput power and a part costing 15 to 100% of the motor. That is a real prize at small ratings. But by answer 3 the filter cannot be shown to be removable on a SiC drive, and by answer 2 it is usually not fitted at all on a 400 V silicon drive. For the T-branch side (six transistors or three bidirectional switches, isolated gate-drive channels, mid-point capacitor rating, oscillation detector, sub-10 ns timing) I found no published bill of materials and no loss figure. The Cambridge variant's "much smaller additional volume and much lower losses than the filter" remains an abstract-level statement. I did not build my own estimate from distributor prices, because without the device ratings from answer 6 it would be a guess.

6. **How small can the T-branch really be?** - *Position:* conceded.

   I found no device types or ratings for the Bayreuth/Siemens demonstrator. The critic's reasoning is correct and I had not considered it: during the dwell the branch carries the whole phase current including overload, so its peak-current and short-circuit capability must match the main switches even though its average loss is small; and in the Bayreuth variant it carries the whole current at light load as well. The 2024 Bayreuth/Siemens abstract says the branch is sized "only for small currents" for the efficiency function ([ECCE Europe 2024](https://doi.org/10.1109/ecceeurope62508.2024.10751829)), which is in tension with using it at every edge at full load. "Small, low-current" was my wording and is not supported by a figure in any source.

7. **Real installations are not one uniform cable into one motor** - *Position:* conceded.

   No experiment or validated simulation with a cable discontinuity, parallel cables or several motors on unequal cables was found in this round either. The 2012 LUT work needed individual motor leads from each inverter ([LUT 2012](https://doi.org/10.1049/iet-pel.2011.0232)), which is the opposite of a normal installation. Mirza et al. state that the dwell-time rule is not validated when the motor's antiresonance dominates ([Mirza et al. 2024](https://par.nsf.gov/servlets/purl/10565267)). The honest product specification would be "one motor, one uniform cable, tuned automatically, residual peak up to about 1.4 pu", and I cannot size that class or show that a drive maker would accept it in place of a filter recommendation.

8. **Freedom to operate and who would build it** - *Position:* partly defended on the patent, conceded on the builder.

   I read [US 11,114,972](https://patents.google.com/patent/US11114972B2/en) (Google Patents page; claims as summarised there, not a legal reading):
   - Claim 1 (method): receive a signal from an inverter and inject two voltage pulses of opposite polarity into the cable in each switching cycle, each splitting its edge into two steps whose reflections cancel at the load. Dependent claims: half the inverter amplitude; total period twice the cable transmission time.
   - Claims 6 and 12 (apparatus, system): a separate canceller with a power inductor and a full bridge, connected between the inverter and the cable.
   - Family: US only on that page; no EP, WO or CN member listed. Priority February 2019. Lee and Nam 2002 is not among the cited references.

   Position: the apparatus and system claims do not read on a T-branch inside the inverter (no inductor, no full bridge, nothing between inverter and cable). The method claim is broader, and whether making the mid-level inside the inverter counts as "injecting two voltage pulses into the cable" after "receiving a signal from an inverter" is arguable. The 2002 paper describes the half-DC-link step with a dwell of twice the cable delay seventeen years before the priority date and was not before the examiner, so the broad reading looks vulnerable. Outside the United States there appears to be no member of the family. This is a risk to be cleared by a patent attorney, not a block; my proposal's patent row was wrong to say nothing relevant was found.

   Who would build it: nothing new found. No Siemens patent application, roadmap statement, funded project or demonstrator beyond the five conference and journal papers. The journal paper's funding line names a regional university alliance and an open-access fund, not Siemens ([Bayreuth/Siemens journal paper](https://epub.uni-bayreuth.de/id/eprint/9371/1/Simple_Hybrid_Integration_of_SiC_MOSFETs_in_a_B6_Converter_for_Enhanced_Partial_Load_Efficiency.pdf)).

## Revised claim
No claim survives in a form that meets the project's test. What the sources support is: on an all-SiC laboratory T-type inverter at light load with a 12.5 m cable, timed edge splitting held the motor-terminal peak to 1.15 pu for most of the cycle and about 1.37 pu at current zero crossings, against 2.0 pu unmitigated and 1.5 pu for standard three-level operation. That is no measurable advantage over the three-level drive already on sale once insulation is qualified by stress band; it leaves edge steepness unchanged, so an output filter cannot be shown to be dispensable on a SiC drive; standard motors on 400 V silicon drives do not need it; and the version with industrial co-authors has no published number I could obtain.

## Concessions so far
- Worst-case measured peak is about 1.37 pu, not 1.15 pu; the test was at 1 to 5 A, not at 7.5 kW (Q1).
- The margin over the on-sale three-level drive is 1.37 against 1.5 pu, probably inside the same IEC 60034-18-41 stress band (band boundary not verified at source) (Q1).
- No installation class was found that existing motors, filters or three-level drives fail to serve and this method rescues (Q2).
- Edge steepness is unchanged; no measurement of winding turn stress, neutral-point voltage or bearing current under edge splitting exists; the claim "no output filter" is withdrawn for SiC drives (Q3).
- No number of any kind was obtained from the Bayreuth/Siemens work; the hybrid IGBT version is unmeasured as far as the folder shows; self-tuning dates from 2020, not 2025 (Q4).
- The cost and loss of the T-branch are unquantified; only the incumbent filter's are (0.5 to 1.0% loss; 15 to 100% of motor cost depending on rating) (Q5).
- "Small, low-current" branch was my wording; the branch must carry full phase current during the dwell (Q6).
- Multi-motor, parallel-cable and discontinuous-cable installations are untested (Q7).
- My patent search missed US 11,114,972; its method claim is a freedom-to-operate risk in the United States (Q8).
- No company commitment beyond co-authorship (Q8).

The candidate does not fail hard rule 1 (nothing implementing it is on sale). It fails on advantage: the incumbent meets the need by other routes that are already sold, and the evidence floor for the recent, industrially co-authored version is two abstracts without numbers.

**Status:** WITHDRAWN
