---
tags: ["evaluation"]
aliases: ["Matrix 2030s", "2030s re-evaluation"]
---
# Evaluation Matrix 2030s

This rescoring follows the user's decision on 13 December 2026 to widen the horizon from about 2030 to "within the 2030s" and to re-evaluate the existing 16 findings without fetching new papers. Each candidate got an author-side reassessment (`10-reassessment.md`) and a critic's check (`11-reassessment-critique.md`), both from the files already in its folder. The first-run matrix is kept in `matrix.md`.

What changed in the scoring: criterion 3 (time to industry) now runs from 1 = after 2040 to 5 = pilot production by 2030, and criterion 8 asks where the incumbent will be by the late 2030s. Scores are the orchestrator's, taken from the reassessment and the critic's check; where the two disagreed the critic's reading was used. The market rule (hard rule 1) was not changed.

> [!note] Superseded for one candidate
> The addendum at the end of this note supersedes the [[SiC]] row: after a full debate under the relaxed rule 1 the critic was satisfied on a narrowed claim and the score is 3.34, not 3.71.

The first-run matrix is the note [[Evaluation Matrix]]. See also [[Home]], [[Most Interesting Findings]] and [[Lessons]].

## Result

- **The wider horizon was not the main constraint.** It lifts criterion 3 for twelve candidates, but only two of the sixteen (the double-gate [[IGBT]] and the multi-kV [[GaN]] transistor) had failed on time alone, and for both the critic still found no owner and no shown advantage.
- **One candidate is now plausible and not on the market: the [[Membrane device|membrane]] [[InP]] [[EA-DFB|laser-modulator]]**, narrowed to NTT's 64 Gb/s [[Optical IO chiplet|optical I/O chiplet]]. It has a named owner and a dated roadmap, but its advantage over rival link technologies is unmeasured, so it scores low (gating score 2 on improvement).
- **Three are plausible on merit but already purchasable:** the SiC [[Ion implantation|implant]] (still the only one above 3.5), the [[Perovskite|perovskite]] X-ray panel and [[Hollow-core fibre|hollow-core]] kilowatt delivery. These are the most interesting findings if "on the market" is read less strictly.
- **Eight are doubtful and four not plausible**, for reasons that have nothing to do with the date: no measured advantage over a product already on sale, or no buyer.
- **No candidate meets the full standard** (3.5 or more, no gating score of 2 or lower, passes rule 1, critic finds it plausible).

## Ranking

Ordered by the critic's verdict first, then by weighted score.

| Rank | Candidate | Lane | Critic, 2030s | Market rule | Score 2030s | Score first run | Lowest gating | Deciding reason |
|---|---|---|---|---|---|---|---|---|
| 1 | [[Membrane InP laser-modulator on silicon at 0.5 V]] | Integrated photonics | Plausible (64 Gb/s optical I/O chiplet only) | Passes | **2.45** | 2.16 | 2 | Named owner with a dated roadmap; advantage over rings, [[VCSEL\|VCSELs]] and copper still unmeasured |
| 2 | [[Proton-helium implant of SiC wafers against bipolar degradation]] | Power electronics | Plausible on merit | Fails | **3.71** | 3.71 | 4 | Timing was never the obstacle; margin over a modern [[Recombination-enhancing buffer layer\|buffer layer]] still unshown and no customer named |
| 3 | [[Perovskite direct-conversion X-ray flat panels]] | Sensing | Plausible on merit (static, non-medical, small panels) | Fails | **3.08** | 2.97 | 3 | Time was the main obstacle on merit; against [[CsI scintillator\|CsI]] the only measured gain is resolution; lead exemption unproven |
| 4 | [[All-fibre hollow-core delivery for single-mode kW lasers]] | Optics and beam shaping | Plausible on merit (product class, links well over 100 m) | Fails | **3.00** | 2.58 | 2 | Qualification time was the obstacle; the spliced [[Fibre termination\|termination]] still has no measured advantage and civilian demand is undocumented |
| 5 | [[Roll-to-roll laser structuring of battery electrodes]] | Lasers and processing | Doubtful (unsold deep-channel variant) | Fails | **3.00** | 2.89 | 3 | No measured advantage over grooving already sold or over fast-charge chemistry |
| 6 | [[Permanent phase trimming by over-driving suspended heaters]] | Integrated photonics | Doubtful | Passes | **3.00** | 2.79 | 1 | Timing answered; still saves 0.2-2.3 mW per element with [[Phase trimming\|laser trimming]] already on sale |
| 7 | [[Individually gated multi-beam matrix for ultrashort-pulse machining]] | Optics and beam shaping | Doubtful | Fails | **2.84** | 2.74 | 2 | Time was never the obstacle; developer moved to [[Polygon scanner\|polygon]] scanning and [[SLM]] stamping |
| 8 | [[Multipass parametric amplifier with idler rejection]] | Lasers and processing | Doubtful | Passes | **2.82** | 2.71 | 2 | Unpriced saving, lost [[Signal and idler\|idler]] and a patent to 2040 are not time problems |
| 9 | [[Ge-on-Si single-photon arrays on a 300 mm image-sensor line]] | Sensing | Doubtful | Passes | **2.82** | 2.71 | 2 | No application where it beats 940 nm silicon or [[InGaAs]], which gain the same years |
| 10 | [[Lead-free InAs quantum-dot SWIR image sensor]] | Sensing | Doubtful | Passes | **2.58** | 2.47 | 1 | Efficiency gap at 1.4 um reopened; a lead-free Ge/CMOS sensor already ships |
| 11 | [[Double-gate silicon IGBT]] | Power electronics | Doubtful | Passes | **2.55** | 2.45 | 2 | Rejected on time alone, but the gain over single-gate drive is small and nobody owns it after nine years |
| 12 | [[Charge-balanced lateral GaN for 3.3-10 kV]] | Power electronics | Doubtful | Passes | **2.24** | 2.13 | 1 | No die-level advantage over 10 kV SiC, which is ten years ahead |
| 13 | [[Stepped-slab all-silicon modulator]] | Integrated photonics | Not plausible | Passes (unverifiable) | **2.74** | 2.74 | 2 | Never a timing failure: patented prior art with an unmeasured contribution |
| 14 | [[Edge splitting against motor-cable overvoltage]] | Power electronics | Not plausible | Passes | **2.66** | 2.55 | 2 | Filter cannot be removed; negligible margin over [[T-type inverter\|three-level]] drives on sale |
| 15 | [[All-silica nanostructured UV laser coatings]] | Optics and beam shaping | Not plausible | Passes | **2.39** | 2.39 | 2 | No industrial buyer for the one verified advantage; originators left [[Fused silica\|silica]] |
| 16 | [[Etch-free single-shot through-glass drilling]] | Lasers and processing | Not plausible | Passes | **2.03** | 2.03 | 1 | Incumbent sells the same via range; no work since June 2025 |

## Scores by criterion

Weights: Improvement 5, Replacement difficulty 5, Time to industry 4, Development cost 3, Unit price 3, Manufacturability 4, Evidence quality 4, Incumbent's roadmap 3, Market pull 3, Open space 2, Supply chain / regulation 2.

| Candidate | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | Weighted |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [[Membrane InP laser-modulator on silicon at 0.5 V]] | 2 | 2 | **4** | **3** | 3 | 2 | 2 | **2** | **3** | 2 | 2 | 2.45 |
| [[Proton-helium implant of SiC wafers against bipolar degradation]] | 4 | 5 | 5 | 4 | 3 | 4 | 4 | 2 | 3 | 1 | 3 | 3.71 |
| [[Perovskite direct-conversion X-ray flat panels]] | 3 | 3 | **4** | 4 | 3 | 3 | 4 | 2 | 4 | 1 | 1 | 3.08 |
| [[All-fibre hollow-core delivery for single-mode kW lasers]] | 2 | **4** | **4** | 4 | **3** | 4 | 4 | 2 | 1 | 1 | 2 | 3.00 |
| [[Roll-to-roll laser structuring of battery electrodes]] | 3 | 3 | **5** | 3 | 3 | 2 | 3 | 2 | 4 | 1 | 3 | 3.00 |
| [[Permanent phase trimming by over-driving suspended heaters]] | 1 | 4 | **4** | 5 | 4 | 3 | 3 | 2 | 2 | 2 | 3 | 3.00 |
| [[Individually gated multi-beam matrix for ultrashort-pulse machining]] | 2 | 4 | **4** | 4 | 2 | 4 | 2 | 2 | 2 | 1 | 3 | 2.84 |
| [[Multipass parametric amplifier with idler rejection]] | 2 | 3 | **3** | 4 | 3 | 3 | 4 | 2 | 1 | 3 | 3 | 2.82 |
| [[Ge-on-Si single-photon arrays on a 300 mm image-sensor line]] | 2 | 3 | **3** | 3 | 3 | 4 | 3 | 2 | 2 | 3 | 3 | 2.82 |
| [[Lead-free InAs quantum-dot SWIR image sensor]] | 1 | 4 | **3** | 4 | 3 | 2 | 2 | 2 | 2 | 3 | 3 | 2.58 |
| [[Double-gate silicon IGBT]] | 2 | 2 | **2** | 3 | 3 | 4 | 2 | 2 | 3 | 2 | 4 | 2.55 |
| [[Charge-balanced lateral GaN for 3.3-10 kV]] | 3 | 1 | **2** | 2 | 3 | 2 | 1 | 2 | 4 | 3 | 3 | 2.24 |
| [[Stepped-slab all-silicon modulator]] | 2 | 4 | 3 | 5 | 3 | 4 | 1 | 1 | 3 | 1 | 2 | 2.74 |
| [[Edge splitting against motor-cable overvoltage]] | 2 | 3 | **3** | 4 | 3 | 4 | 2 | 1 | 2 | 2 | 3 | 2.66 |
| [[All-silica nanostructured UV laser coatings]] | 2 | 2 | 2 | 4 | 3 | 2 | 2 | 3 | 1 | 2 | 5 | 2.39 |
| [[Etch-free single-shot through-glass drilling]] | 1 | 2 | 2 | 3 | 3 | 2 | 1 | 1 | 3 | 3 | 3 | 2.03 |

Bold marks a score that changed from the first run. Columns: 1 Improvement; 2 Replacement difficulty; 3 Time to industry; 4 Development cost; 5 Unit price; 6 Manufacturability; 7 Evidence quality; 8 Incumbent's roadmap; 9 Market pull; 10 Open space; 11 Supply chain / regulation.

## Most interesting findings, and what to watch

| Finding | Why it is interesting | What would settle it |
|---|---|---|
| [[Proton-helium implant of SiC wafers against bipolar degradation\|SiC proton/helium implant]] | One added implant on standard wafers suppresses [[Bipolar degradation\|bipolar degradation]]; 4,000-chip industrial trial; no device redesign | A like-for-like comparison against a modern buffer layer, and a named device maker using it in volume |
| [[Perovskite direct-conversion X-ray flat panels\|Perovskite X-ray flat panels]] | [[Direct conversion]] at radiography energies on unmodified display [[TFT backplane\|backplanes]]; 100+ detectors with up to 420 days of data | Panels larger than 10 x 10 cm without defects, [[Lag and ghosting\|lag]] and stress data, and the outcome of the lead exemption |
| [[All-fibre hollow-core delivery for single-mode kW lasers\|Hollow-core kW delivery]] | 2 kW [[Single-mode\|single-mode]] over 2.45 km, replicated by four groups, on fibre already made in volume | Lifetime and flexing data on a jacketed cable, and one civilian buyer who needs more than 100 m |
| [[Membrane InP laser-modulator on silicon at 0.5 V\|Membrane InP laser-modulator]] | 0.5 V drive could remove the driver chip; the only candidate with an owner and a dated roadmap | [[Extinction ratio]], output power and reliability at 0.5 V, and a comparison with ring and VCSEL links |
| [[Double-gate silicon IGBT\|Double-gate IGBT]] | 16% lower [[Switching loss\|switching loss]] shown at 2100 A on standard silicon steps | The saving at equal [[Voltage slew rate\|dV/dt]], and any maker committing to a chip and driver |
| [[Multipass parametric amplifier with idler rejection\|Multipass parametric amplifier]] | Replicated at three sites with company co-authors | A result above 10 W of [[Pump laser\|pump]], and a comparison with the product module it would replace |

## Justification of each score

### Membrane InP laser-modulator on silicon at 0.5 V: 2.45

Application note: [[Membrane InP laser-modulator on silicon at 0.5 V]]

First-run outcome: Withdrawn (advantage). Critic under the 2030s horizon: Plausible (64 Gb/s optical I/O chiplet only). Market rule: Passes.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 2 | 0.5 V against 0.6 V for a purchasable device; lower capacitance is the one measured difference |
| 2 | Replacement difficulty | 2 | Needs bonding plus [[Regrowth\|regrowth]] on the bonded film |
| 3 | Time to industry | 4 | NTT's own dates (samples late 2028, scale-up about 2031, output about 2033) now sit inside the horizon *(changed)* |
| 4 | Development cost | 3 | A five-company national programme is carrying the cost *(changed)* |
| 5 | Unit price | 3 | Less InP per lane; no price data |
| 6 | Manufacturability | 2 | Regrowth step non-standard; yield unstated |
| 7 | Evidence quality | 2 | Single laboratory, abstract only |
| 8 | Incumbent's roadmap | 2 | Incumbent ahead at [[400G per lane\|400G]]; its path in chip-to-chip links is undocumented *(changed)* |
| 9 | Market pull | 3 | Narrowed to package-to-package optical I/O; still no named customer *(changed)* |
| 10 | Open space | 2 | Only NTT pursues it; adjacent products move fast |
| 11 | Supply chain / regulation | 2 | InP supply constrained; single source |

### Proton-helium implant of SiC wafers against bipolar degradation: 3.71

Application note: [[Proton-helium implant of SiC wafers against bipolar degradation]]

First-run outcome: Rejected, rule 1 (on the market). Critic under the 2030s horizon: Plausible on merit. Market rule: Fails.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 4 | [[Stacking fault\|Stacking-fault]] growth suppressed, up to -85% forward-voltage drift; a reliability gain, not an electrical headline |
| 2 | Replacement difficulty | 5 | Blanket maskless implant on the incoming wafer, no device redesign |
| 3 | Time to industry | 5 | Paid contract service launched 30 Nov 2026 |
| 4 | Development cost | 4 | Existing implant line handles 6/8/12-inch wafers |
| 5 | Unit price | 3 | Authors expect cost similar to an Al implant; not costed |
| 6 | Manufacturability | 4 | One implant plus the existing anneal |
| 7 | Evidence quality | 4 | About 4,000 MOSFET chips at Mitsubishi, reproduced by Nissin; mechanism unresolved |
| 8 | Incumbent's roadmap | 2 | Buffer layers, screening and [[SBD-embedded MOSFET\|SBD-embedded MOSFETs]] already in production |
| 9 | Market pull | 3 | SiC device makers; grows with voltage class; unsized |
| 10 | Open space | 1 | Originator holds the patent and already sells it |
| 11 | Supply chain / regulation | 3 | No evidence either way |

### Perovskite direct-conversion X-ray flat panels: 3.08

Application note: [[Perovskite direct-conversion X-ray flat panels]]

First-run outcome: Rejected, rule 1 (evaluation units offered). Critic under the 2030s horizon: Plausible on merit (static, non-medical, small panels). Market rule: Fails.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 3 | About 1000x [[Amorphous selenium\|selenium]]'s sensitivity, but only parity with CsI on [[DQE]]; gain is resolution |
| 2 | Replacement difficulty | 3 | Unmodified TFT backplanes; hospital use needs medical clearance |
| 3 | Time to industry | 4 | Non-medical products around 2031-2033, medical panels later in the decade, if area and panel-data milestones are met *(changed)* |
| 4 | Development cost | 4 | Display and PV coating equipment; projects of about EUR 6M |
| 5 | Unit price | 3 | No panel cost figure; inferred lower |
| 6 | Manufacturability | 3 | Largest panel about 10 x 10 cm with visible defects |
| 7 | Evidence quality | 4 | Several groups and companies; CapeSym has 100+ detectors and 240-420 days of data |
| 8 | Incumbent's roadmap | 2 | CsI panels are catalogue items; [[CdTe and CZT\|CdTe/CZT]] shipping |
| 9 | Market pull | 4 | Radiography, security, dental; USD 70-98M quoted |
| 10 | Open space | 1 | CapeSym offers evaluation units; five others have prototypes |
| 11 | Supply chain / regulation | 1 | Contains lead; [[RoHS]] exemption not recommended for renewal |

### All-fibre hollow-core delivery for single-mode kW lasers: 3.00

Application note: [[All-fibre hollow-core delivery for single-mode kW lasers]]

First-run outcome: Withdrawn (rule 1, demand). Critic under the 2030s horizon: Plausible on merit (product class, links well over 100 m). Market rule: Fails.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 2 | 2 kW over 2.45 km, but no civilian buyer needs more than about 20 m |
| 2 | Replacement difficulty | 4 | Cabling and connectors are engineering that fits the horizon; a grating per laser remains *(changed)* |
| 3 | Time to industry | 4 | Obstacles were maturity and qualification; fibre supply chain already in volume for telecom *(changed)* |
| 4 | Development cost | 4 | Existing draw towers and splicers |
| 5 | Unit price | 3 | Likely to fall as telecom volume grows; no figure *(changed)* |
| 6 | Manufacturability | 4 | Stack-and-draw fibre made in volume for telecom |
| 7 | Evidence quality | 4 | Kilowatt delivery replicated by four groups |
| 8 | Incumbent's roadmap | 2 | Tapered solid fibre already reaches 100 m at kW |
| 9 | Market pull | 1 | Documented pull is defence and oil-well tools |
| 10 | Open space | 1 | 1 um hollow-core fibre is a catalogue item |
| 11 | Supply chain / regulation | 2 | Defence-oriented funding; export control unexamined |

### Roll-to-roll laser structuring of battery electrodes: 3.00

Application note: [[Roll-to-roll laser structuring of battery electrodes]]

First-run outcome: Withdrawn, rule 1 (on the market). Critic under the 2030s horizon: Doubtful (unsold deep-channel variant). Market rule: Fails.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 3 | >30% capacity at [[C-rate\|6C]] and >40% life in large cells; no comparison with current fast-charge cells |
| 2 | Replacement difficulty | 3 | Add-on station, but any electrode change means requalifying the cell |
| 3 | Time to industry | 5 | Shallow grooving is already industrial *(changed)* |
| 4 | Development cost | 3 | Model says USD 5M; critic's laser count is far higher |
| 5 | Unit price | 3 | Modelled USD 1.3-2/kWh, conceded as too low |
| 6 | Manufacturability | 2 | Optics fouled after 80 m; debris and web-tear problems |
| 7 | Evidence quality | 3 | Two groups plus a Fraunhofer line; small cell counts |
| 8 | Incumbent's roadmap | 2 | CATL and BYD reach fast charging by materials and cell design |
| 9 | Market pull | 4 | Cell makers and machine builders |
| 10 | Open space | 1 | Tianhong and probably Yinghe sell grooving machines |
| 11 | Supply chain / regulation | 3 | Open patent question only |

### Permanent phase trimming by over-driving suspended heaters: 3.00

Application note: [[Permanent phase trimming by over-driving suspended heaters]]

First-run outcome: Withdrawn (advantage, rule 2). Critic under the 2030s horizon: Doubtful. Market rule: Passes.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 1 | Saves 0.2-2.3 mW per element and removes no hardware |
| 2 | Replacement difficulty | 4 | Additive, electrical probes only; works only inside [[Suspended heater\|suspended heaters]] |
| 3 | Time to industry | 4 | Retention tests and a foundry recipe fit easily in the horizon *(changed)* |
| 4 | Development cost | 5 | No new tool or process |
| 5 | Unit price | 4 | No added mask or material; test time is the cost |
| 6 | Manufacturability | 3 | Custom heater layout; 20-30% wafer-to-wafer variation |
| 7 | Evidence quality | 3 | Two papers from one group plus one preprint; no elevated-temperature retention |
| 8 | Incumbent's roadmap | 2 | Lower-power heaters spreading; Femtum laser trimming scaling |
| 9 | Market pull | 2 | No named buyer |
| 10 | Open space | 2 | Nobody pursuing it, read as no owner; function sold by Femtum |
| 11 | Supply chain / regulation | 3 | Adjacent patents unverified |

### Individually gated multi-beam matrix for ultrashort-pulse machining: 2.84

Application note: [[Individually gated multi-beam matrix for ultrashort-pulse machining]]

First-run outcome: Withdrawn (rule 1 unclear, advantage). Critic under the 2030s horizon: Doubtful. Market rule: Fails.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 2 | About 1.5x per watt; at equal power one fast beam removed more |
| 2 | Replacement difficulty | 4 | Module between laser and scanner from existing parts |
| 3 | Time to industry | 4 | A prototype existed in 2023; nothing prevents a product except the lack of advantage *(changed)* |
| 4 | Development cost | 4 | Existing component classes |
| 5 | Unit price | 2 | 64 RF drivers; over half the laser power may be dumped |
| 6 | Manufacturability | 4 | Every part is an existing product class |
| 7 | Evidence quality | 2 | 64-beam results only in project reports |
| 8 | Incumbent's roadmap | 2 | 1 kW polygon scanners and 1 kW SLMs exist |
| 9 | Market pull | 2 | Mould texturing and embossing named; no order |
| 10 | Open space | 1 | Schepers lists 8 gated beams as available |
| 11 | Supply chain / regulation | 3 | No evidence either way |

### Multipass parametric amplifier with idler rejection: 2.82

Application note: [[Multipass parametric amplifier with idler rejection]]

First-run outcome: Withdrawn (advantage). Critic under the 2030s horizon: Doubtful. Market rule: Passes.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 2 | About equal to the existing post-amplifier where it is specified; idler lost |
| 2 | Replacement difficulty | 3 | Same pumps and crystals, but the module it replaces is sold for uses that need the idler |
| 3 | Time to industry | 3 | Power, tuning and packaging gaps could close by the mid 2030s if scaling beyond 5 W pump is shown *(changed)* |
| 4 | Development cost | 4 | No new material or fab |
| 5 | Unit price | 3 | No price evidence |
| 6 | Manufacturability | 3 | 10-30% cell losses; crystal damage limit |
| 7 | Evidence quality | 4 | Replicated at three sites in three crystals |
| 8 | Incumbent's roadmap | 2 | Light Conversion holds the 2019 patent and ships conventional designs |
| 9 | Market pull | 1 | Instrument market, low-power segment unsized |
| 10 | Open space | 3 | No vendor lists one; three companies involved |
| 11 | Supply chain / regulation | 3 | Granted European patent to 2040 |

### Ge-on-Si single-photon arrays on a 300 mm image-sensor line: 2.82

Application note: [[Ge-on-Si single-photon arrays on a 300 mm image-sensor line]]

First-run outcome: Withdrawn (rule 2). Critic under the 2030s horizon: Doubtful. Market rule: Passes.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 2 | Higher efficiency and finer pitch than InGaAs, but [[DCR\|dark counts]] 70-260x worse |
| 2 | Replacement difficulty | 3 | Same stacked architecture as silicon depth sensors; needs a 1300-1550 nm emitter and maybe a cooler |
| 3 | Time to industry | 3 | On the trend shown, 85 C operation lands about 2038-2039 *(changed)* |
| 4 | Development cost | 3 | Existing production steps, but on a 300 mm line |
| 5 | Unit price | 3 | Projected 10x cheaper than InGaAs; unmeasured |
| 6 | Manufacturability | 4 | 20,000-pixel arrays on Sony and TSMC processes |
| 7 | Evidence quality | 3 | Three industrial groups; primary paper unread; nothing above 40 C |
| 8 | Incumbent's roadmap | 2 | Room-temperature InGaAs array at 87 kcps; silicon at 940 nm ranges to 300 m |
| 9 | Market pull | 2 | No demand statement; a 1550 nm [[LiDAR]] maker went bankrupt |
| 10 | Open space | 3 | No product; six organisations active |
| 11 | Supply chain / regulation | 3 | No evidence either way |

### Lead-free InAs quantum-dot SWIR image sensor: 2.58

Application note: [[Lead-free InAs quantum-dot SWIR image sensor]]

First-run outcome: Withdrawn (rule 2). Critic under the 2030s horizon: Doubtful. Market rule: Passes.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 1 | Worse than [[PbS]] on efficiency and [[Dark current\|dark current]]; only advantage is being lead-free |
| 2 | Replacement difficulty | 4 | Same spin-coat-on-CMOS flow as PbS |
| 3 | Time to industry | 3 | Qualification now fits, if efficiency and stress data appear *(changed)* |
| 4 | Development cost | 4 | No new fab type |
| 5 | Unit price | 3 | Inferred equal to PbS |
| 6 | Manufacturability | 2 | One chip; dot batches of 110-210 mg |
| 7 | Evidence quality | 2 | One imager characterised; under 30 h of operating data |
| 8 | Incumbent's roadmap | 2 | PbS exemption still valid; TriEye in production |
| 9 | Market pull | 2 | No named buyer; no customer refusing PbS |
| 10 | Open space | 3 | No product; prototypes at imec and Sony |
| 11 | Supply chain / regulation | 3 | Arsenic precursors; dot supply unproven |

### Double-gate silicon IGBT: 2.55

Application note: [[Double-gate silicon IGBT]]

First-run outcome: Rejected, rule 2 (no 2030 path). Critic under the 2030s horizon: Doubtful. Market rule: Passes.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 2 | -16% switching loss in one prototype, tied to higher dV/dt; low single digits at system level |
| 2 | Replacement difficulty | 2 | New chip, housing contact, two-output driver and protection logic |
| 3 | Time to industry | 2 | First [[HVDC]] valves about 2037-2039, with no slack *(changed)* |
| 4 | Development cost | 3 | Same wafer process, but chip, housing and driver need qualifying |
| 5 | Unit price | 3 | No evidence |
| 6 | Manufacturability | 4 | Standard trench steps plus a second gate pad |
| 7 | Evidence quality | 2 | One kiloampere prototype, abstract only |
| 8 | Incumbent's roadmap | 2 | A single-gate timing method gives 31% on existing chips; SiC advancing |
| 9 | Market pull | 3 | HVDC and [[STATCOM]] makers; no customer statement |
| 10 | Open space | 2 | Shown since 2017 with no product, read as no owner |
| 11 | Supply chain / regulation | 4 | Silicon on existing lines; long design-in |

### Charge-balanced lateral GaN for 3.3-10 kV: 2.24

Application note: [[Charge-balanced lateral GaN for 3.3-10 kV]]

First-run outcome: Withdrawn, rule 2 (too early). Critic under the 2030s horizon: Doubtful. Market rule: Passes.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 3 | 69 mOhm cm2 at 10 kV on cell area; die-level advantage over SiC unshown |
| 2 | Replacement difficulty | 1 | Medium-voltage customers need years of surge and cosmic-ray qualification |
| 3 | Time to industry | 2 | Thirteen years answers the maturity objection in principle; no maker has started *(changed)* |
| 4 | Development cost | 2 | No evidence; a new device class |
| 5 | Unit price | 3 | Inferred cheaper from thin [[Epitaxy\|epitaxy]] on sapphire |
| 6 | Manufacturability | 2 | 2-inch wafer, timed etch with a +/-4 nm window |
| 7 | Evidence quality | 1 | Seven devices from one wafer, up to 200 mA |
| 8 | Incumbent's roadmap | 2 | 3.3 kV SiC from five suppliers; 10 kV SiC die sampling |
| 9 | Market pull | 4 | [[Solid-state transformer\|Solid-state transformers]], rail, grid |
| 10 | Open space | 3 | No programme targets it, read as weak demand |
| 11 | Supply chain / regulation | 3 | No evidence either way |

### Stepped-slab all-silicon modulator: 2.74

Application note: [[Stepped-slab all-silicon modulator]]

First-run outcome: Withdrawn (prior art, advantage). Critic under the 2030s horizon: Not plausible. Market rule: Passes (unverifiable).

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 2 | 94 GHz measured, but the step's own share is 2-13 GHz in simulation and unmeasured |
| 2 | Replacement difficulty | 4 | Layout and doping change in an existing 300 mm flow |
| 3 | Time to industry | 3 | Scout's 2028-2030 estimate; no adopter |
| 4 | Development cost | 5 | One or two mask iterations |
| 5 | Unit price | 3 | 2-3 dB more loss means more laser power |
| 6 | Manufacturability | 4 | 300 mm commercial platform |
| 7 | Evidence quality | 1 | Single-group preprint, one wafer, no control device |
| 8 | Incumbent's roadmap | 1 | 400 Gb/s already shown with ordinary silicon modulators |
| 9 | Market pull | 3 | Standards work exists; nobody asks for 100 GHz |
| 10 | Open space | 1 | Patented by Ciena (2018) and Marvell (2020) |
| 11 | Supply chain / regulation | 2 | Patents to about 2040; Chinese state lab platform |

### Edge splitting against motor-cable overvoltage: 2.66

Application note: [[Edge splitting against motor-cable overvoltage]]

First-run outcome: Withdrawn (advantage). Critic under the 2030s horizon: Not plausible. Market rule: Passes.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 2 | Worst-case peak 1.37 [[Per unit\|pu]] against 1.5 pu for a three-level drive on sale |
| 2 | Replacement difficulty | 3 | Built into the drive from qualified parts; cannot be shown to remove the filter |
| 3 | Time to industry | 3 | Could be built any time; nobody has a reason to *(changed)* |
| 4 | Development cost | 4 | Qualified switches, standard drivers, firmware |
| 5 | Unit price | 3 | T-branch cost unquantified; filter often not fitted anyway |
| 6 | Manufacturability | 4 | T-type stages made in volume; needs sub-10 ns timing |
| 7 | Evidence quality | 2 | University set-ups at 1-5 A; recent papers unread |
| 8 | Incumbent's roadmap | 1 | Filters, better-insulated motors and three-level drives cover the need |
| 9 | Market pull | 2 | Depends on SiC low-voltage drives large makers do not sell |
| 10 | Open space | 2 | Unadopted since 2002, read as no need |
| 11 | Supply chain / regulation | 3 | US patent is a [[Freedom to operate\|freedom-to-operate]] risk |

### All-silica nanostructured UV laser coatings: 2.39

Application note: [[All-silica nanostructured UV laser coatings]]

First-run outcome: Withdrawn (advantage). Critic under the 2030s horizon: Not plausible. Market rule: Passes.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 2 | 4x [[LIDT\|single-shot]] damage threshold but worse multi-shot (4.6 vs 6.0 J/cm2) |
| 2 | Replacement difficulty | 2 | Lower reflectivity and 10x scatter; not usable intracavity |
| 3 | Time to industry | 2 | No lifetime data in a working laser; no industrialiser |
| 4 | Development cost | 4 | [[Electron-beam evaporation\|E-beam evaporator]] plus a tilt stage |
| 5 | Unit price | 3 | Low throughput inferred |
| 6 | Manufacturability | 2 | No uniformity data; nodules; largest part 100 mm |
| 7 | Evidence quality | 2 | One mirror against one mirror; 2024 paper unread |
| 8 | Incumbent's roadmap | 3 | No evidence on the incumbent's roadmap |
| 9 | Market pull | 1 | Motivation is fusion facilities |
| 10 | Open space | 2 | No vendor, read as unsolved humidity drift |
| 11 | Supply chain / regulation | 5 | Silica only |

### Etch-free single-shot through-glass drilling: 2.03

Application note: [[Etch-free single-shot through-glass drilling]]

First-run outcome: Withdrawn (advantage, rule 2). Critic under the 2030s horizon: Not plausible. Market rule: Passes.

| # | Criterion | Score | Basis |
|---|---|---|---|
| 1 | Improvement | 1 | Removes the etch step, value unquantified; holes too narrow to [[Via metallisation\|metal-fill]] |
| 2 | Replacement difficulty | 2 | Existing laser types, but plating for such holes is undeveloped |
| 3 | Time to industry | 2 | No machine prototype; no work since June 2025 |
| 4 | Development cost | 3 | Catalogue lasers; no figure |
| 5 | Unit price | 3 | No evidence |
| 6 | Manufacturability | 2 | Fused silica only for headline results |
| 7 | Evidence quality | 1 | One group, one paper, three holes per condition |
| 8 | Incumbent's roadmap | 1 | LPKF already at 5 um vias on full panels |
| 9 | Market pull | 3 | [[Glass-core substrate\|Glass-core]] production planned for 2027-28; nobody asks for this geometry |
| 10 | Open space | 3 | Nobody sells or develops it; other etch-free routes active |
| 11 | Supply chain / regulation | 3 | CNRS patent to about 2035 |

## Addendum: SiC implant after a full debate (relaxed rule 1)

Application note: [[Proton-helium implant of SiC wafers against bipolar degradation]]

After the reassessment the user relaxed hard rule 1 (a candidate is written off only if sold for production use) and asked for the SiC implant to be debated in full, with no new candidates. The debate ran three rounds and ended with the critic **SATISFIED** on a narrowed claim: production use of a proton-implanted [[Carrier-recombination layer|carrier-recombination layer]] by at least one maker (Mitsubishi Electric) in 750/1200 V automotive [[Trench MOSFET|trench MOSFETs]] during the 2030s. Files: `findings/sic-defect-pinning-implant/01-reply.md` to `03-critique.md` and `final.md`.

It is the only one of the 16 candidates to finish a debate with a satisfied critic. The debate also lowered its score, from 3.71 to **3.34**, just under the 3.5 threshold, with no gating score of 2 or lower. The rows above are unchanged; this addendum supersedes the SiC row.

| # | Criterion | Before debate | After debate | Basis |
|---|---|---|---|---|
| 1 | Improvement | 4 | 3 | About fourfold fewer degraded chips, but against an unspecified control; no comparison with a heavier buffer layer. Softer [[Reverse recovery\|reverse recovery]] (58% lower recovery charge) is the one documented extra *(lowered)* |
| 2 | Replacement difficulty | 5 | 4 | Blanket implant with no device redesign, but every other maker would need a licence from a single patent holder *(lowered)* |
| 3 | Time to industry | 5 | 5 | Mitsubishi lists the layer as a feature of automotive trench chips now sampling |
| 4 | Development cost | 4 | 4 | Existing implant line handles 6/8/12-inch wafers |
| 5 | Unit price | 3 | 3 | No public cost per wafer or throughput |
| 6 | Manufacturability | 4 | 4 | One implant plus the existing anneal |
| 7 | Evidence quality | 4 | 3 | Largest study used a 2-minute stress test with an unspecified control; the papers themselves could not be opened; no field-life or side-effect data *(lowered)* |
| 8 | Incumbent's roadmap | 2 | 2 | Buffer layers, screening and Schottky-embedded MOSFETs are in production; it is not shown that Mitsubishi's next generation keeps the step |
| 9 | Market pull | 3 | 3 | 750/1200 V automotive MOSFETs at one maker; no second adopter found |
| 10 | Open space | 1 | 2 | Not sold for production use; a verification service and sample shipments exist; one sponsor *(raised under the relaxed rule)* |
| 11 | Supply chain / regulation | 3 | 2 | SHI-ATEX is sole patent owner, expiry about 2042 *(lowered)* |
| | **Weighted** | 3.71 | **3.34** | Lowest gating score 3 |

What the critic still lists as unresolved: the advantage over the incumbent buffer process is not demonstrated; the claim rests on a single sponsor; and the window is narrow, because once Mitsubishi's chips ship in volume the technique is on the market.
