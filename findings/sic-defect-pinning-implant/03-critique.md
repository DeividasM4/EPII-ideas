# Critique, round 3: High-energy light-ion implantation (H+ / He+) of SiC epitaxial wafers to stop bipolar degradation

Judged under the current rules: hard rule 1 writes a candidate off only if it is sold for production use; horizon is the 2030s (by about 2039).

## Verification of sources
| Claim in folder | Checked against | Result (confirmed / differs / not found) | Note |
|---|---|---|---|
| JP 2024-018648 A: SHI-ATEX sole assignee; inventors Sakane, Kato, Harada; filed 29 July 2022; granted as JP 7513668 B2 on 9 July 2024; expiry about 29 July 2042; TW granted, EP / CN / US pending; claim 1 is a hydrogen region above 10^15 cm-3 at least 1 µm thick; dependent claims on dose, placement and irradiation before the 1500 °C-plus anneal | [Google Patents record](https://patents.google.com/patent/JP2024018648A/ja) | Confirmed | Database data, as the scout says. Two additions: the record lists further Japanese divisionals (JP 7711274 B2, JP 7919505 B2, one pending), and **helium does not appear in the claims or the description**. The description ties the effect to hydrogen at partial dislocations and notes that annealing can reduce the hydrogen concentration. |
| Trench-device body-diode degradation driven by dislocations from deep p+ implants; ten devices per vendor, 100 h at rated current, 5% criterion; pass rates 30% (one trench vendor), 100% and 0% (another vendor's two generations) | [Micromachines 15, 177 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10892601/) | Confirmed | The scout's summary matches the paper's table. The paper's text and table disagree in places (for example two failures in a group reported as 100% passing), so the percentages are soft. The 467 A/cm2 figure belongs to lab-made planar devices, as the scout states. |
| June 2026 release credits "proprietary manufacturing process technology"; no protons named; no mass-production date | [Mitsubishi release, Japanese](https://www.mitsubishielectric.co.jp/ja/pr/2026/0604_sd/) | Confirmed | The release does not mention the body diode either. |
| Trade report says the 5th generation suppresses degradation from body-diode conduction | [MONOist, 5 June 2026](https://monoist.itmedia.co.jp/mn/articles/2606/05/news066.html) | Not checked | The scout flags it as a garbled best reading and does not rest the claim on it. |
| 2,000 h forward-conduction evidence for non-implanted Mitsubishi MOSFETs | [Giho 2017](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2017/1707103.pdf) | Not checked | Flagged by the scout as a search summary; used only as context. |
| Sources verified in round 2 (Giho 2026, EEPower 2025, Mitsubishi product table, service pages) | - | Stand as verified | No change. |

## Independent market check
Repeated in round 2 the same day; no reason to expect change. Standing result:
- Mitsubishi's product table marks every automotive trench SiC-MOSFET die "under development" ([product page](https://www.mitsubishielectric.co.jp/semiconductors/powerdevices/products/bare-die/)); the June 2026 release announces samples only ([release](https://www.mitsubishielectric.co.jp/ja/pr/2026/0604_sd/)).
- The "Zero SSF" offering is a paid verification service launched 30 November 2026, with no statement about processing production wafers ([service page](https://www.inrevium.com/general/sic-latent-defect-visualization)).
- No second device maker with implanted MOSFET lots found by the scout or by me.

Rule 1 as now written is passed, with both items disclosed. Silent use inside shipping parts cannot be excluded from public sources; this is stated in the folder.

## Points now closed
- **Q1, breadth of claim.** Narrowed to production use by one maker or more in automotive trench MOSFETs; "standard across makers" withdrawn. Closed.
- **Q2, control group.** Not answered, and not answerable from public sources. The scout no longer presents the fourfold figure as a margin over the incumbent and the revised claim says "against an unspecified control". Closed as an honestly recorded unknown.
- **Q3, field life and screening.** Conceded: no operating-life data; screening presumably stays; saving unquantified. Closed as a stated risk.
- **Q4, defects out of reach.** The scout opened the paper and concedes the cap in trench devices. Closed as a stated risk.
- **Q5, heavier buffer.** Conceded that a heavier buffer is a real substitute for hole recombination; the remaining distinct benefit is softer reverse recovery, shown in one waveform. Closed as a stated risk.
- **Q6, next generation.** Open in fact, stated as open. Closed as a stated risk.
- **Q7, licence.** Ownership, scope and term established. Closed.
- **Q8, side effects.** Conceded that no public data exist. Closed as a stated risk.

## Questions
None that could change the conclusion on the narrowed claim. One correction for the final file:

1. **Helium and the patent** - The reply lists helium as a speculative design-around. The patent record supports the factual part: helium is absent from claims and description ([record](https://patents.google.com/patent/JP2024018648A/ja)). The final file should say that, and keep the legal conclusion out. *Would be settled by:* one sentence in `final.md`.

## Risks I still consider unresolved
These are development and commercial risks, all stated in the folder. They should weigh on the scoring.
1. **Advantage over the incumbent is not demonstrated.** The only large-sample result has an unspecified control; no comparison with a heavier buffer exists; the documented extra (lower recovery charge) rests on one waveform.
2. **No reliability data.** Nothing beyond a 2-minute stress on implanted MOSFETs; nothing on leakage, HTRB, gate oxide, threshold or yield; a service partner reports new nucleation sites after proton implantation ([MSF 1190, 1](https://www.scientific.net/MSF.1190.1), abstract only).
3. **Single sponsor.** One maker, and it is not shown that its 5th generation keeps the step. If Mitsubishi drops it, the candidate has no industrial path in the folder.
4. **Benefit capped in the target device.** Trench cells generate dislocations at deep p+ implants, above the layer ([Micromachines 15, 177](https://pmc.ncbi.nlm.nih.gov/articles/PMC10892601/)).
5. **Single licensor to 2042** for hydrogen, with divisionals; Mitsubishi's own position unknown.
6. **Cost and throughput unpublished.**
7. **Narrow window under rule 1.** The claim is, in effect, that Mitsubishi completes a launch it has already announced. The day those chips ship in volume the candidate is on the market. That makes it believable for the 2030s and also makes it the least novel kind of finding; the orchestrator should score it with that in mind.
8. **Primary evidence unopened.** The two Mitsubishi papers ([KEM 1021, 7](https://www.scientific.net/KEM.1021.7), [SSP 376, 33](https://www.scientific.net/SSP.376.33)) have been read by nobody in this debate; the folder relies on a Mitsubishi-authored trade article and the company journal.

## Assessment
The narrowed claim is modest and matches the evidence: one volume maker has put a proton lifetime-killer layer, on top of a buffer, into automotive trench chips that it says will go to market, and tools and a verification service exist. Production use by that maker within the 2030s is believable. The most likely failure is quiet: Mitsubishi finds that buffer tuning and screening do the job, or that the implant brings a leakage or yield penalty, and the step is absent from the generation that actually ramps, with no other maker willing to take a licence for an unquantified gain. The scout has stated each of these weaknesses plainly and has not defended numbers it could not support. What remains is ordinary development risk plus a weak, unquantified advantage, which is a matter for scoring and not for further debate.

**Verdict:** SATISFIED
