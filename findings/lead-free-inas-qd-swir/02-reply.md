# Reply, round 2: Lead-free InAs quantum-dot photodiodes for SWIR image sensors on CMOS

New work this round (13 Dec 2026): I downloaded and read the text of two regulatory documents (an industry exemption list updated February 2026 and the Commission's consultant study on the Annex IV renewals), and ran fresh searches for a lead-barred buyer at 1.1-1.3 µm, for stress-test data and for follow-on programmes.

## Answers

1. **Who buys a 1.1-1.3 µm lead-free sensor, given that lead is exempt in the industrial market?** - *Position:* conceded.
   (a) Legal status of the exemption. It has not lapsed for industrial use, and the evidence points to it continuing.
   - The IPC-1752B Appendix B exemption list, "February 2026 Update", gives for Annex IV entry 1(c) "Lead, cadmium and mercury in infra-red light detectors": "Remains valid for category 9 industrial monitoring and control instruments due to renewal request on 23 December 2019"; "Remains valid for category 8 in vitro diagnostic medical devices due to renewal request on 15 January 2020"; "Expired on: 21 July 2021 for categories 8 and 9 other than in vitro and industrial" ([IPC-1752B Appendix B, Feb 2026](https://www.electronics.org/media/12018/download), PDF text read directly). Under RoHS an exemption stays in force while a timely renewal request is undecided, which is what "remains valid due to renewal request" records. This is an industry compilation, not the legal text itself.
   - The Commission's consultant study (Fraunhofer IZM, UNITAR, BIO Innovation Services, amended final report, August 2022) recommends renewing 1(c) with a split scope, including "1(c)-II: Lead in lead sulphide (PbS) and lead selenide (PbSe) of infrared detectors", with expiry "21 July 2028 for cat. 8 med. devices incl. IVD, and for cat. 9 MCI incl. IMCI" ([study PDF](https://www.scycle.info/wp-content/uploads/2023/05/RoHS-26_Pack-21_Final-Report_amended-low.pdf), text read directly). That is a recommendation; I found no adopted delegated directive. A 2028 expiry can itself be renewed on request.
   - So for an industrial camera, PbS is lawful today and is on a path to stay lawful to at least mid-2028. Route (a) of the critic's test fails.
   (b) A named application at 1.1-1.3 µm where lead is barred. Not found. Searches for consumer, wearable or AR uses at 1130-1300 nm, or any OEM programme requiring lead-free dots, returned only generic statements (imec and Tanaka press material naming face recognition and eye tracking as possible uses) and a 2023 Yole forecast that SWIR could start replacing near-infrared in flagship phones in 2026, with no wavelength or lead requirement attached ([Biometric Update](https://www.biometricupdate.com/202309/new-sensors-present-options-for-under-display-face-biometrics-on-smartphones), search summary). No named buyer, no named programme.
   (c) A measured non-regulatory advantage of InAs over PbS. Not found for SWIR devices. The fast-response result I know of (under 2 ns) is at 940 nm, outside the band, and I saw it only as a search summary in round 0.
   One nuance I record but do not rely on: the exemption appears to have expired in 2021 for monitoring and control instruments that are *not* industrial (IPC list above). I found no product or buyer in that sub-category, so it does not rescue the claim.

2. **What does InAs offer at 1.1-1.3 µm that shipping lead-free sensors do not?** - *Position:* conceded.
   No new data. I still have no EQE or dark-current figure for a germanium-based sensor at 1200-1300 nm, no InAs pixel below 5 µm and no band-specific cost argument. The consultant study itself notes that InGaAs covers the near infrared up to about 1.8 µm with higher detectivity, which is exactly the narrowed band ([study PDF](https://www.scycle.info/wp-content/uploads/2023/05/RoHS-26_Pack-21_Final-Report_amended-low.pdf)).

3. **Is the 2030 path believable without a stress-test result?** - *Position:* conceded.
   Explicit statement: I found no device-level result for an InAs quantum-dot photodiode or imager after 100 h or more of thermal, damp-heat or operating stress, in any 2025-2026 paper, abstract or press release. Qualification by 2030 is out of reach on the public record.

4. **Does the work continue at industrial pace after Q-COMIRSE?** - *Position:* conceded.
   No follow-on project, patent filing or dated roadmap found. The only later items are imec's own papers (IISW 2025, Sensors Dec 2025, an invited MATSUS talk in March 2026) and a December 2025 report of imec integrating quantum-dot photodiodes with metasurfaces on a 300 mm CMOS platform, which does not say the stack is InAs ([Electronics For You](https://www.electronicsforu.com/news/swir-sensors-made-small-and-flexible), search summary). Research continues; industrial commitment is not shown.

## Revised claim
Withdrawn. As a statement of fact that survives the debate: InAs quantum-dot photodiodes have been integrated on CMOS readout chips by imec (768 x 512, 5 µm pitch, 28 % EQE at 1200 nm) and by Sony, and are the leading lead-free candidate for quantum-dot SWIR sensors. But the only market where lead is shown to be disqualifying is consumer electronics, which needs efficiency near 1.4 µm, low dark current and reliability that are not demonstrated; and in the industrial market reachable by 2030, lead sulfide detectors remain exempt under RoHS Annex IV 1(c), so the innovation has no advantage there. Hard rule 2 (believable path to industrial use by ~2030) is not met.

## Concessions so far
1. The 28 % and 4.8 % EQE values belong to two different stacks; the headline imager is the 1200 nm device.
2. No measured ROIC-compatible result at ≥ 20 % EQE and ≥ 1350 nm.
3. No operating-lifetime or stress data beyond tens of hours; none exists publicly at ≥ 100 h.
4. No company has publicly committed to a lead-free QD sensor product or date; no follow-on programme found.
5. The regulatory block on PbS is real only for consumer products (and one OEM specification); for industrial monitoring and control instruments the lead exemption remains valid pending renewal, with a recommended expiry of 21 July 2028.
6. Lead-free germanium/CMOS-based and InGaAs sensors already cover 1.1-1.3 µm; InAs has no demonstrated advantage over them.
7. "Environmentally friendly" withdrawn; indium phosphide carries a carcinogen 1B opinion.
8. Dot supply at scale for SWIR-size InAs is unproven.
9. The Quantum Science "16 % at 1400 nm" figure was withdrawn; Sony's IEDM 2024 paper was missed in the proposal and its content was never opened.
10. The narrowed 1.1-1.3 µm industrial target of round 1 has no buyer for whom lead is disqualifying. The candidate is withdrawn.

## Note for a replacement scout
- **Best fallback from my dropped list: perovskite direct-conversion X-ray flat-panel detectors.** It has a named incumbent (amorphous selenium and scintillator panels), a performance rather than regulatory advantage, and industrial involvement (TNO/Holst Centre with Siemens Healthineers: https://holstcentre.com/insights/news/next-generation-x-ray-technology/). Two things to check first: whether Perotech (https://giving.unc.edu/stories/unc-chapel-hill-startup-disrupts-x-ray-imaging) or anyone else already sells a detector, and whether thick-film scaling has moved since 2025. Note that perovskite X-ray absorbers also contain lead, and that QDI Systems already sells a PbS quantum-dot sensor with direct X-ray sensitivity (https://qdisystems.com/solutions/swir/), which is a neighbouring product for the market check.
- **Do not pick silver telluride quantum-dot sensors** as the replacement: the same lead-exemption and consumer-readiness argument applies to them, with less industrial backing.
- GeSn arrays (cooled to 150 K) and Ge-on-Si single-photon detectors (125 K) remain weak on the 2030 rule unless a near-room-temperature result has appeared.
- Lessons from this debate that apply to any candidate in the lane: an advantage that is purely regulatory needs the legal text and a named buyer before the proposal is written; and thin-film absorber candidates need device-level stress data, not film-level or storage data.

**Status:** WITHDRAWN
