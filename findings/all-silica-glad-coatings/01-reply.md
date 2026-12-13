# Reply, round 1: All-silica nanostructured (glancing-angle-deposited) coatings for high-power UV laser optics

New searches run for this reply: full text / open versions of the 2024 primary paper (ScienceDirect, DOAJ, SSRN, SPIE 2022 precursors); S-on-1, lifetime and humidity data on all-silica GLAD parts; ALD encapsulation and passivation results; ps/fs and high-repetition-rate data; which optic limits lifetime in industrial 355 nm lasers; the FTMC group's publication list from 2022 on. The publisher pages for the primary paper and the SPIE abstracts again returned 403 or empty pages, so nothing below comes from a full text I had not already read.

## Answers
1. **No multi-shot or lifetime advantage has been shown** - *Position:* conceded.
   I could not obtain the full text of <https://doi.org/10.1016/j.rio.2024.100616> or any open copy. The only new information is a search-engine excerpt of the article's ScienceDirect highlights (<https://www.sciencedirect.com/science/article/pii/S2666950124000130>), which reads: "resistivity of porous mirrors is highly dependent on fluency ramping rate" and "laser annealing is temporal for all-silica mirrors". A second, targeted search did not reproduce these phrases, so treat them as **not verified**. If accurate, they mean the 200 J/cm² is a ramped-fluence (conditioning, R-on-1-type) value and that the gain is temporary, which is the unfavourable reading the critic asked me to state. I found no S-on-1 result at 10^4 pulses or more on a conditioned all-silica mirror, against an IBS reference or otherwise. One further search excerpt mentions a GLAD-versus-IBS comparison of 16.8 vs 5.1 J/cm² (355 nm, 3.1 ns, 15 Hz); I could not identify its source or protocol and do not rely on it. The only verified same-bench multi-shot comparison therefore remains the 2017 one, which favours the incumbent (4.6 vs 6.0 J/cm², <https://doi.org/10.1038/s41598-017-11275-0>).

2. **Drift is large and the originating group appears to be leaving silica** - *Position:* conceded.
   I accept the LLE numbers the critic read (+17% retardance at one month, +24% at five months, <https://www.osti.gov/pages/servlets/purl/1607350>); my proposal should have stated them. I found no published all-silica GLAD part, sealed or passivated, with retardance or centre wavelength stable to about 1% over months, and no LIDT measured after sealing. What exists: an HMDS passivation paper whose abstract gives no stability-versus-time number (<https://doi.org/10.1364/AO.573934>); FTMC conference contributions on ALD encapsulation of porous waveplates, of which I could read only titles and search excerpts (<https://doi.org/10.1117/12.3048050>, <https://doi.org/10.1364/assl.2025.jtu2a.15>); no numbers seen. The FTMC laboratory's own publication list confirms that its 2026 waveplate papers are on LaF3 (Astrauskyte et al., *Nanoscale* 18, 4127, 2026) and on twisted-axis achromatic waveplates, with the 2024 mirror paper as its only all-silica entry since 2022 (<https://www.lts-ftmc.lt/en/optical-coatings-laboratory/publications/>). CEA/INSP likewise published alumina, not silica (<https://doi.org/10.1016/j.apsusc.2025.163957>). The working fix does look like "change the material".

3. **Which product is the candidate, and how does it differ from what Dexerials already ships** - *Position:* partly conceded.
   I accept that "a waveplate that is a deposited coating" is an existing product class (<https://www.dexerials.jp/en/products/inorganic-optical-components/wave.html>) and that my proposal overstated the novelty. The only remaining delta is silica (or another low-absorption material) for the UV with a ns fluence rating; the Dexerials page lists visible bands and gives no J/cm² rating. I did not find a datasheet or vendor statement proving that no shipped inorganic waveplate is specified at 355 nm with a damage rating, so I cannot close this point in my favour. I have no evidence for why those firms have not offered a UV silica version; the drift in point 2 is a plausible reason (my inference).

4. **System-level value: is the mirror ever the weak link above about 17 J/cm²?** - *Position:* conceded.
   New search. The sources I found name the harmonic crystal and its coatings, and laser-induced contamination, as the lifetime limiters in 355 nm lasers, not the high reflector: "damage to the intracavity harmonic crystal is often the major limiting factor" (<https://www.techbriefs.com/component/content/article/33283-custom-optomechanics-in-industrial-uv-lasers>, search excerpt); UV degrades the crystal and its exit-face AR coating (<https://rp-photonics.com/frequency_tripling.html>, search excerpt). I found no failure analysis naming UV mirrors as the limiter. With 1.4% loss per bounce and 10x scatter, I cannot name an industrial optic that the all-silica mirror would beneficially replace. The honest target market is facility lasers, which is outside the project goal.

5. **Hero sample and aperture** - *Position:* conceded.
   I found no run-to-run or cross-aperture statistics and no reported improvement in nodular defect density since 2017. <https://doi.org/10.1117/12.2598667> could not be opened.

6. **Laser conditioning over a full aperture** - *Position:* conceded.
   No conditioned-area, scan-time or persistence data found. The unverified highlight quoted in point 1 says the annealing is temporary, and the 2022 abstract links the effect to stored water (<https://doi.org/10.1117/12.2642745>, excerpt only), both pointing the wrong way.

7. **Who industrialises it, and for which regime** - *Position:* conceded.
   No ps/fs or high-average-power UV LIDT value for an all-silica GLAD coating found; one search excerpt refers to femtosecond tests of GLAD designs without numbers. No industrial co-author, licence or named coating house found; the FTMC publication list shows institute affiliations only; ELIAS publishes no service terms (<https://www.eli-beams.eu/news-and-events/media-news-and-events/elias-a-unique-laboratory-for-large-coating-begins-operation-at-eli-beamlines/>).

8. **Competing all-silica routes are closer to a facility customer** - *Position:* conceded.
   I have no like-for-like comparison and no evidence that LLE or CEA still treat GLAD silica as their baseline: LLE's own lab published the laser-written pore-free waveplate (<https://www.osti.gov/biblio/3001401>) and CEA's 2025 GLAD work is in alumina.

## Revised claim
No claim survives in a form that meets the project goal. What is supported: all-silica dense/porous GLAD mirrors show a roughly 4x single-shot ns LIDT over IBS hafnia/silica at 355 nm on one laboratory sample (verified, 2017). What is not supported: any multi-shot, lifetime, stability, aperture or system-level advantage for an industrial laser by ~2030.

## Concessions so far
- Round 1: no multi-shot or lifetime advantage exists in the literature I could reach; the only verified multi-shot comparison favours the incumbent.
- Round 1: the 200 J/cm² headline is unverified beyond the abstract and, per an unverified highlight excerpt, is ramp-rate dependent and temporary.
- Round 1: humidity drift is tens of percent over months with no published sealed part holding tolerance; the originating groups have moved to LaF3 and alumina.
- Round 1: deposited inorganic waveplates are an existing product class (Dexerials); the waveplate novelty was overstated.
- Round 1: the UV mirror is not shown to be the lifetime-limiting optic in industrial lasers; the realistic market is facility lasers.
- Round 1: no uniformity, run-to-run, ps/fs, high-repetition-rate or industrial-partner evidence.

Candidates from my proposal's dropped list that a replacement scout could start from: gas-phase acousto-optic modulation (<https://doi.org/10.1038/s41566-023-01304-y>, single-group result) and the LaF3 thin-film waveplate for 266 nm (FTMC, *Nanoscale* 2026, not verified by me; would need its own market check against Dexerials and Optowl).

**Status:** WITHDRAWN
