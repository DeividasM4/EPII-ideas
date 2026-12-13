# Reassessment under the 2030s horizon: All-silica nanostructured (glancing-angle-deposited) coatings for high-power UV laser optics

- **Slug:** `all-silica-glad-coatings` | **First-run outcome:** WITHDRAWN by the scout after round 1 (critic's verdict UNSATISFIED). Reason: no multi-shot, lifetime, stability or system-level advantage for an industrial laser; the realistic users are facility lasers. Hard rule 1 was not triggered.

Worked only from the files in this folder. No new sources or searches. Dates in the milestone table are my back-calculation from a 2039 deadline, not sourced forecasts.

## Claim under the wider horizon
The strongest claim the folder can carry is: by the mid-2030s a coating house offers sealed all-silica GLAD mirrors or waveplate coatings for 355 nm nanosecond optics, used where single-shot fluence margin matters. The folder does not show an industrial optic for which that margin is the limiting factor, so the claim has no named use outside facility (fusion-class) lasers, which the scout conceded are outside the project goal.

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| No multi-shot or lifetime advantage; the only same-bench multi-shot result favours the incumbent (1000-on-1: 4.6 vs 6.0 J/cm², <https://doi.org/10.1038/s41598-017-11275-0>) | Partly | Time allows the missing S-on-1 work to be done, and the cause named in the 2017 paper (nodular defects, 55 vs 15 per mm²) is a process problem rather than a physical limit. But the folder holds no defect-density improvement since 2017, so nine years have already passed without the result. More years make the test possible; they do not make its outcome favourable. |
| 200 J/cm² after conditioning is abstract-only; an unverified highlight says it is ramp-rate dependent and temporary (<https://doi.org/10.1016/j.rio.2024.100616>) | No | A verification gap, not a time gap. If the highlight is accurate the gain does not persist, which no horizon fixes. |
| Humidity drift: retardance +17% at one month, +24% at five months, not stabilised (<https://www.osti.gov/pages/servlets/purl/1607350>); no sealed part with about 1% stability or LIDT after sealing | Partly | This is the objection most open to time: HMDS passivation (<https://doi.org/10.1364/AO.573934>) and ALD sealing (<https://doi.org/10.1364/assl.2025.jtu2a.15>, <https://doi.org/10.1117/12.3048050>) are active, though no stability number was seen. Against it: the groups that would do the work have switched material, FTMC to LaF3 and CEA/INSP to alumina (<https://www.lts-ftmc.lt/en/optical-coatings-laboratory/publications/>, <https://doi.org/10.1016/j.apsusc.2025.163957>). The extra years are being spent on the rivals, not on silica. |
| Optical quality: R 98.6% vs >99.8% catalogue IBS, 28 nm bandwidth, 10x scatter | Partly | Process maturity could narrow this, but the folder has no trend data, and porosity is the source of both the index contrast and the scatter. |
| The UV mirror is not the lifetime-limiting optic in industrial 355 nm lasers; the harmonic crystal, its AR coating and contamination are (<https://www.techbriefs.com/component/content/article/33283-custom-optomechanics-in-industrial-uv-lasers>, <https://rp-photonics.com/frequency_tripling.html>, excerpts) | No | Nothing to do with time. A higher mirror threshold has no buyer if the mirror is not what fails. The scout conceded it could name no industrial optic the mirror would beneficially replace; I do not reverse that. |
| Waveplate novelty overstated; deposited inorganic waveplates are a product class (Dexerials, visible band, <https://www.dexerials.jp/en/products/inorganic-optical-components/wave.html>) | No | Not time-related. Firms that already own oblique-deposition tooling can add a UV version whenever a stable material exists, and more years make that more likely. |
| Single hero sample; no uniformity or run-to-run data; largest part 100 mm | Yes | Pure maturity. ELIAS is specified for GLAD on optics up to 500 mm (<https://www.eli-beams.eu/news-and-events/media-news-and-events/elias-a-unique-laboratory-for-large-coating-begins-operation-at-eli-beamlines/>). A decade is ample for statistics, if someone does the work. |
| No ps/fs, high-repetition-rate data; no industrial partner, licence or service terms | Partly | The data could be taken within the horizon. The absence of any industrial co-author is a demand signal as much as a maturity one. |
| Pore-free silica routes (laser-written, <https://www.osti.gov/biblio/3001401>; etched, <https://hal.archives-ouvertes.fr/hal-03410617>) come from the same facility labs | No | These gain the same years and do not have the humidity problem. |

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| Sealed or passivated all-silica part holding about 1% retardance or centre wavelength for six months or more, with LIDT measured after sealing | about 2029 | LLE, FTMC | HMDS abstract (no stability-versus-time number) and ALD conference abstracts (no numbers). Under way in name only; FTMC's 2026 waveplate papers are on LaF3. |
| S-on-1 advantage over IBS hafnia/silica at 10^4 pulses and beyond, on a same-bench comparison | about 2030 | FTMC, ELI Beamlines | None. The only verified comparison is unfavourable. |
| Nodular defect density reduced towards IBS levels; run-to-run and cross-aperture statistics | about 2031 | ELIAS, any e-beam coating house | None since 2017. |
| A named industrial optic where mirror or waveplate fluence is the limiter | about 2031 | A UV laser maker | None. Sources in the folder point to the crystal and its AR coating instead. |
| A coating house or laser maker as partner; pilot runs; trial in a harmonic module | about 2033 | Any e-beam coater (the 2017 work used a commercial Sidrabe coater) | FTMC seeks partners (<https://ftmc.lt/true-zero-order-waveplates-based-on-all-silica-thin-films/>); none named. |
| ps/fs and high-average-power UV data | about 2033 | Same | None with numbers. |

Only the third milestone is a matter of time alone. The first has activity without results, and the second and fourth have nothing in the folder behind them.

## What the longer horizon makes worse
- **Rival GLAD materials.** LaF3 (reported 0.8% drift vs 5% for SiO2 in dry conditions, unverified excerpt of <https://pubs.rsc.org/en/Content/ArticleLanding/2026/NR/D5NR04985G>) and alumina are where the originating groups now publish. If a deposited UV waveplate reaches industry in the 2030s, the folder suggests it will not be silica.
- **Pore-free silica waveplates.** Laser-written and etched routes mature in the same labs, with ns LIDT near the bare substrate for the laser-written one.
- **Incumbent IBS.** No roadmap evidence in the folder; the 2017 reference at 16.7 J/cm² was already above catalogue ratings (7.5-10 J/cm² at 10-20 ns), so the incumbent is not under pressure on this metric.
- **Existing oblique-deposition producers** (Dexerials) can enter the UV once a stable material exists.

## Market rule
Unchanged. As the folder stands the candidate **passes** hard rule 1: neither scout nor critic found all-silica GLAD mirrors or UV waveplate coatings on sale (Chinese coverage thin; no datasheet proving that no shipped inorganic waveplate is specified at 355 nm with a damage rating).

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1 Improvement / usefulness | ~4x 1-on-1 LIDT; 1000-on-1 worse; no industrial optic it would beneficially replace | Unchanged. The missing advantage is not a timing matter. |
| 2 Replacement difficulty | Coating on a standard substrate; lower R, 10x scatter | Unchanged. |
| 3 Time to industry | TRL 4, no industrialiser | Improves on the calendar alone: 13 years is enough for a TRL 4 coating if the stability and multi-shot results arrive. Conditional on results that are not under way. |
| 4 Development cost | E-beam evaporator plus tilt stage | Unchanged. |
| 5 Unit price at volume | No evidence; low throughput inferred | Unchanged. |
| 6 Manufacturability | No uniformity data, 55 nodules/mm², 100 mm max | Slightly better: time for statistics and the 500 mm ELIAS chamber. No data yet. |
| 7 Evidence quality | One mirror vs one mirror (2017); 2024 paper abstract only | Unchanged; no new sources allowed. |
| 8 Incumbent's own roadmap | No IBS roadmap evidence; pore-free silica competitors | Worse: LaF3, alumina and pore-free silica get the same years and have the active groups. |
| 9 Market size and pull | Fusion-facility motivation; mirror not the limiter | Unchanged. |
| 10 Open space | No vendor; absence read as unsolved drift and no demand | Unchanged. |
| 11 Supply chain and regulation | Silica only | Unchanged. |

**Status:** STILL-FAILS (the decisive objections are not about time: no shown advantage under multi-shot industrial conditions and no industrial optic for which the mirror or waveplate fluence is the limiter; the one time-bound obstacle, humidity drift, is being solved by the originating groups in other materials, so the extra years favour the rivals)
