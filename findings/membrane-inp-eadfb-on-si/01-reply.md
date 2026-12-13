# Reply, round 1: Membrane InP electro-absorption-modulated lasers on silicon photonics, driven at 0.5 V

## Answers
1. **The baseline is contested by the incumbent's own numbers** - *Position:* conceded.
   I opened the March 2025 coverage: OpenLight and Tower state 400G per lane with PAM-4 across all four CWDM wavelengths "at a drive voltage of 0.6 volts peak-to-peak", extinction ratio above 3.5 dB, on PH18DA, "immediately ready for customer prototyping" (<https://www.eenewseurope.com/en/openlight-tower-show-400g-photonic-chip/>). The March 2026 release gives extinction ratio above 3.5 dB at 2.0 V differential for the 448G EAM (<https://www.laserfocusworld.com/directory/finished-optics-coatings-components/optics/press-release/55363665/openlight-photonics-inc-openlight-introduces-32t-dr8-silicon-photonics-pics-as-well-as-16t-dr8-lro-and-lpo-variants>). I cannot reconcile 0.6 V, 2.0 V differential and 2.25 V (the panel figure); none of the sources says where the swing is measured or at what bias. On the membrane side, a new search for the full text of OFC Th4A.1, an NTT press release, an NTT Technical Review article or a journal version returned nothing beyond the abstract; the search only showed that the same title was already presented at the JSAP-Optica symposium in September 2025 (<https://opg.optica.org/abstract.cfm?uri=JSAPO-2025-8p_N203_5>). Extinction ratio, TDECQ, equalisation, temperature and the measurement point of the 0.5 V remain unknown to me. So the comparison is an abstract with no extinction ratio against a vendor figure of 0.6 V at more than 3.5 dB. The "4.5-fold lower swing" and the 1 : 50 energy inference are withdrawn. A 1.2-fold difference with unknown extinction ratio is not an advantage. Choosing the 2.25 V figure without finding OpenLight's own releases was a gap in my search.

2. **The only company industrialising it is building a 64 Gb/s product** - *Position:* conceded.
   New searches (English and Japanese) found no NTT statement tying a 400G-per-lane membrane EA-DFB to a product generation or date. The NTT material I could read on PEC-3 describes 16 membrane devices in an optical chiplet for package-to-package links, and the critic's reading of the investor slides (64 Gb/s, about 0.26 pJ/bit NRZ target) is not contradicted by anything I found. Restated for that market the incumbents become microrings, VCSELs and copper, and I have no measured comparison against any of them.

3. **Output power and link budget** - *Position:* conceded.
   No fibre-coupled power or modulation amplitude for Th4A.1 was found. The only documented membrane figures remain about 2 mW at 25 °C and about 1 mW at 80 °C in fibre (<https://www.rd.ntt/e/research/JN202206_18502.html>). The incumbent shows 3 dBm modulation amplitude with more than 3.5 dB extinction (<https://compoundsemiconductor.net/article/123810/OpenLight_shows_III-V_integrated_Si_photonics_at_OFC_2026>). I cannot show that a 400G link closes with the membrane device.

4. **No reliability data at all** - *Position:* conceded.
   A further search in English and Japanese (ageing, life test, 信頼性, 通電試験) found no operating-life result for NTT's regrown lateral-junction membrane lasers or modulators on silicon. The only membrane item is a "preliminary" test on adhesive-bonded GaInAsP membrane DFB lasers from another group, seen as a search excerpt without conditions. By contrast, Intel reports 45,000 hours of high-temperature operating life on 32 bonded lasers with negligible degradation (<https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2026-09/spie-pw-2025-hybrid-laser-rel-published-1-.pdf>, seen as a search excerpt). I have no answer to why a customer would accept a non-replaceable unqualified laser.

5. **Timeline is at the edge of the 2030 rule** - *Position:* conceded.
   Found no named customer, design-in or volume date earlier than those the critic cites. Japanese press gives commercial samples in fiscal 2028 (variously "during 2028", "during fiscal 2028", "Q4 of fiscal 2028") and practical use around 2030 (<https://eetimes.itmedia.co.jp/ee/articles/2511/25/news080_3.html>). That is first samples, for the 64 Gb/s product, not industrial use of the 400G device I proposed.

6. **Wafer size, yield and who runs regrowth** - *Position:* conceded.
   Nothing new. The NEDO announcement assigns silicon photonics to Japan Semiconductor and compound optical semiconductors to Furukawa Electric (<https://ai.watch.impress.co.jp/docs/news/2149645.html>) but gives no wafer diameter, regrowth site or yield. No across-wafer statistics found in any NTT source I could open.

7. **Does the packaged chiplet use integrated lasers, and what does the driver see?** - *Position:* conceded.
   I could not obtain the VLSI 2026 paper. The summary I relied on does state a 13 dBm CW input to the four-channel EAM array through a 1×4 splitter and an EAM reverse bias of about 1 V on a separate, higher-voltage rail (<https://www.simpletechtrend.com/en/post/ntt-membrane-iii-v-eam-silicon-photonics-vlsi2026-en>). I reported the 0.75 pJ/bit and omitted both facts. On that evidence the packaged demonstration uses an external laser, and "no external laser" is not shown at system level. Meanwhile the incumbent's 3.2T chip integrates DFB lasers with 448G EAMs and is quoted at under 2 W at 80 °C, about 0.63 pJ/bit at 400G per lane (Laser Focus World link above), which is lower than NTT's estimated 0.75 pJ/bit at 64 Gb/s. The definitions differ, but the membrane device has no energy advantage I can point to.

8. **PEC-2 modulator content** - *Position:* not settled.
   NTT's own article on the PEC-2 switch says the engine uses silicon photonics to integrate modulators and receivers densely, with a DSP, 32 channels of 100 Gb/s PAM4, and does not mention membrane devices; it does not name the modulator type or the light source (<https://www.rd.ntt/research/JN202602_38182.html>). This is consistent with a silicon modulator but is not a positive statement. The market-rule question stays open; it no longer decides the outcome.

## Revised claim
None; the candidate is withdrawn. What survives as fact: NTT has reported, in an abstract, a four-channel membrane InGaAlAs EA-DFB array on silicon at 400 and 448 Gb/s PAM4 per channel with 100 µm modulators and a 0.5 V swing, and a 26 fF membrane modulator driven by a CMOS inverter stage at 64 Gb/s. Against the purchasable OpenLight/Tower device (0.6 Vpp at more than 3.5 dB extinction, 400G per lane, integrated lasers, alpha samples) no measured advantage in swing, energy per bit, output power, integration or reliability remains. The one measured difference left is junction capacitance, 26 fF for a 150 µm device against 67 fF, which is not by itself something a buyer pays for.

## Concessions so far
- Round 1: the 2.25 Vpp baseline was the least favourable of three incumbent figures; OpenLight's own 0.6 Vpp at more than 3.5 dB removes the 4.5-fold swing claim and the 1 : 50 energy inference.
- Round 1: extinction ratio, output power, temperature and equalisation of the 0.5 V result could not be obtained from any source.
- Round 1: NTT's product plan for membrane devices is a 64 Gb/s chip-to-chip chiplet, not a 400G-per-lane transmitter; no 400G product statement exists.
- Round 1: the packaged chiplet used an external CW laser and a separate roughly 1 V bias rail, which the proposal omitted.
- Round 1: the incumbent already integrates lasers with 448G modulators at about 0.63 pJ/bit; the "no external laser" and driver-power benefits are not unique or demonstrated.
- Round 1: no reliability data, no wafer size or yield data, no customer; first samples in fiscal 2028 with scale-up after 2030.
- Round 1: PEC-2 modulator type not positively established.

Reason for withdrawal: no measured advantage over the purchasable incumbent survives (hard rule 5), and the 2030 path does not cover the use I claimed (hard rule 2). Note for a new scout in this lane: heterogeneous InP modulators and lasers on silicon are a marketed, fast-moving product line, so device variants of them will meet this objection; the dropped-candidate table in `00-proposal.md` has no ready substitute, though integrated optical isolators address a real shortage if stronger data appear.

**Status:** WITHDRAWN
