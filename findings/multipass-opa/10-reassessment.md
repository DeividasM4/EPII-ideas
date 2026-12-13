# Reassessment under the 2030s horizon: Multipass optical parametric amplifier with idler rejection and re-timing on every pass

- **Slug:** `multipass-opa` | **First-run outcome:** WITHDRAWN in reply 2. Hard rule 1 passed. The scout conceded that no result exists above 5.1 W pump (products take 8-80 W), that no gain was measured against any product, that the idler is lost, that the safe output of the PPLN version is no higher than the unamplified incumbent, and that no buyer with an unmet need was identified for the narrowed 76 MHz segment.

Written from the files in this folder only. No new sources were opened and no new claims are made.

## Claim under the wider horizon
An idler-rejecting multipass stage, in a bulk crystal such as KTA or LBO, used as the signal power stage of femtosecond OPAs and OPCPAs in product lines that sell only the signal (multiphoton-microscopy sources, visible extensions by doubling the signal), offered by at least one OPA maker in the first half of the 2030s at roughly twice the signal-only efficiency of today's 1030 nm-pumped products. This returns to the microjoule variants that reply 2 set aside; the reason is the horizon, because two of the three gaps named there (no tuning, no power) are gaps of maturity. The claim holds only if average-power scaling is shown, and it does not cover mid-infrared lines or the 76 MHz PPLN stage withdrawn in round 2.

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| Average-power ceiling: nothing above 5.1 W pump; PPLN damage-limited at 3.6-5.1 W by green-induced infrared absorption (<https://www.pi4.uni-stuttgart.de/publications/files/2026_optlett_thannheimer.pdf>) | partly | For PPLN the limit is a material mechanism and time does not remove it. For the KTA and LBO versions the gap is that nobody has tried: they ran at 0.17 W and about 1 W. Reply 1 cites, from search extracts the critic did not check, a conventional KTA amplifier at 106 W and LBO's freedom from this damage mechanism, and itself says this "does not show the multipass cell works at power". Thirteen years is ample to find out; the outcome is open. |
| No tunable unit at product level; efficiency drops to about 25-29 % and rolls off above 1.7 µm when coatings cover 1.4-1.85 µm | partly | Coating development is ordinary engineering that time allows, and one tunable device already exists. Some loss of efficiency when tunable is real and should be kept in the claim (about 2 times, not 3-4 times). |
| No lifetime, tolerance or enclosure data (longest run 24 h) | yes | Pure maturity gap. Full credit. |
| First-run timeline (product 2028-2030) | yes | A first product in 2031-2034 fits the horizon with room for slips. |
| Idler is discarded; nil gain in total usable light against the best current product | no | Built into the method. It limits the claim to signal-only lines. The idler-amplifying variant was proposed, not shown (proposal). |
| No gain measured against any product; the only same-conditions baseline (2-3 times) is against same-lab single-pass stages at 145 fs | partly | The measurement can be made in time, but it is not a calendar problem and it remains unmade. Product figures are guaranteed minima across a tuning range; paper figures are best values at one wavelength. |
| Against the Alpha HP post-amplifier: about equal signal efficiency at 350 fs and 1.5 ps; safe output only "several hundred milliwatts"; no unmet need for 0.5-1.5 W under 150 fs at 1.4-1.85 µm | no | Not time-related. The round-2 withdrawal of the 76 MHz PPLN claim stands and is not reopened here. |
| One vendor (Stuttgart Instruments, listed at 1-10 employees) | partly | That objection belonged to the narrowed claim. Under the wider horizon the Amplitude and DESY / Class 5 variants are back in scope, each with a company co-author and, for Amplitude, a filed patent. None has a stated product plan. |
| Light Conversion has held idler elimination since 2019 (patent, inventor on staff), now owns Class 5, and still specifies >9 % | no | Unexplained in both rounds, and more years of silence would count against the candidate. One candidate reason was offered in reply 1: its products sell signal and idler together. |
| Unseeded background with a cheap diode seed (110 mW with seed blocked, upper bound about 12 %) | no | The cheap-seed benefit stays withdrawn for noise-sensitive uses. |
| Size of the prize: no price for a pump power class or an amplifier module | no | Still no evidence. |
| Freedom to operate under EP3798723 (to 2040) | n/a | Closed by the critic in round 2 as an ordinary risk on a lay reading; the patent runs past the horizon, so time does not help further. |

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| Multipass idler-rejecting stage at 10 W pump or more in KTA or LBO, with efficiency, beam quality and run time | about 2029 | Institut d'Optique / Amplitude; DESY / Class 5 (now Light Conversion) | Not shown. Both groups have working cells at 0.17 W and about 1 W (<https://arxiv.org/html/2603.11880v1>, <https://arxiv.org/html/2607.03092v1>); the Institut d'Optique paper asserts, untested, that repetition rate can rise beyond 1 MHz. |
| Efficiency across a product-like tuning range, against a signal-only product specification at the same wavelengths | about 2030 | Any of the three groups | Two published points only (about 29 % at 1401 nm, about 25 % at 1622 nm). The literature is moving: five papers in about a year, and a later abstract reporting 55.7 % at 1490 nm (<https://pubmed.ncbi.nlm.nih.gov/42821912/>, search extract only, not opened by anyone). |
| Sealed engineering unit with a run of 500 h or more and a tolerance analysis | about 2031 | An OPA maker | None. Grants are named (ZIM, "KMU MIRSWEEP") without scope. |
| A named signal-only product line that takes it, with the pump saving priced | about 2031 | OPA maker | None. The proposal's example (60 W pump for >4 W at 1300 nm, about 7 %) rests on a search extract and is a harder sub-50 fs case. |
| First product from one vendor; second vendor | 2032-2034; later | Amplitude, Light Conversion / Class 5, Stuttgart Instruments | Staff of all three are on the papers; two patent applications filed. No announcement. |

## What the longer horizon makes worse
- **Conventional OPAs keep improving.** The incumbent range was already wider than first claimed: up to 13 % signal plus 12 % idler (Class 5 ARGO 2000, launched January 2026) and >25 % combined at 800 nm pump (TOPAS-PRIME). Further gains of this kind narrow a 2 times signal-only advantage, and they keep the idler.
- **Other routes to the same end.** The Vilnius polarisation-based idler elimination reached 40 % with standard BBO crystals in 2023 and belongs to the market leader's own people (<https://doi.org/10.1117/12.2675000>). If idler elimination is ever worth shipping, the incumbent can do it without a multipass cell.
- **Direct sources in the microscopy bands.** Light Conversion already sells >2.5 W at 900 nm and >1.2 W at 1300 nm at 80 MHz (<https://lightcon.com/products/microscopy-sources/>); the signal-only segment where the method fits is also where buyers are already served.
- **Ownership.** Since May 2026 the market leader owns one of the three developers. It can adopt the method or shelve it; the folder cannot say which.
- **Where time does not help the incumbent:** pump-to-signal conversion in a conventional stage is limited by back-conversion and walk-off (proposal), which is the physical reason the multipass scheme exists. That is the basis for keeping the candidate alive at all.

## Market rule
Unchanged, and passed. No vendor lists a multipass idler-rejecting amplifier. The Alpha HP module predates the work (flyer dated January 2023) and delivers a usable idler, so it is not this device; no company statement was obtained and an unlisted custom unit cannot be excluded. Disclosure stands: the developers are companies that sell OPAs, so a product could be announced at any time, after which the candidate would fail this rule.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1 Improvement / usefulness | 2-3x over same-lab single-pass at 145 fs; about 2x signal-only and nil in total light against products; idler lost | Unchanged in size. Applies to signal-only lines; still unmeasured against a product. |
| 2 Replacement difficulty | Same pumps, catalogue crystals, static cell; module it would replace is sold in idler or long-pulse configurations | Unchanged for the HP module. For microjoule OPAs it is an internal stage swap by the maker; no evidence either way on effort. |
| 3 Time to industry | TRL 4; no packaged unit; nothing above 5.1 W; no product plan | Better: early-to-mid 2030s is believable if a 10 W-class result appears by about 2029. |
| 4 Development cost | No figure; no new material or fab | Unchanged. |
| 5 Unit price at volume | No evidence | Unchanged. |
| 6 Manufacturability | Cell losses 10-30 %; coating compromises when tunable; translation stage per pass (DESY); PPLN damage | Somewhat better: time for coatings and packaging. PPLN limit unchanged. |
| 7 Evidence quality | Three sites, three crystals, five papers; longest run 24 h; two preprints | Unchanged today; strong on physics, absent on power and lifetime. |
| 8 Incumbent's own roadmap | Light Conversion holds the patent, the inventor and Class 5, still >9 %; microscopy sources at >2.5 W | Slightly worse: more years for conventional designs and for the incumbent's own idler-elimination route. |
| 9 Market size and pull | Instrument market, unsized; no named unmet need | Unchanged. Not a time issue. |
| 10 Open space | No product listed (no demand shown either); three company-linked groups | Unchanged. |
| 11 Supply chain and regulation | EP3798723 to 2040, EP and LT only | Unchanged. |

**Status:** STANDS-NARROWED (a signal-only power stage in bulk-crystal femtosecond OPAs at about twice today's signal efficiency by the early-to-mid 2030s; the power, tuning and packaging gaps were gaps of time, but it stands only if scaling beyond about 5 W pump is demonstrated, and the missing product comparison, lost idler and unsized demand are not answered by the horizon)
