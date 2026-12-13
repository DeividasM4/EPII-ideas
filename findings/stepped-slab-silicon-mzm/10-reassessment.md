# Reassessment under the 2030s horizon: Stepped-slab all-silicon Mach-Zehnder modulator (~100 GHz)

- **Slug:** `stepped-slab-silicon-mzm` | **First-run outcome:** WITHDRAWN by the scout in reply 1. Reasons given: the advantage did not survive (hard rule 5) and compliance with the market rule could not be established (hard rule 1). The 2030 date was not among the reasons.

Written from the files in this folder only (`00-proposal.md`, `01-critique.md`, `01-reply.md`, `final.md`). No new sources were opened.

## Claim under the wider horizon
The only claim that could be put forward is the original one with a later date: a carrier-depletion silicon MZM cell with a 70 / 150 / 220 nm stepped slab, offered in foundry design kits for 400 Gb/s-per-lane (or later) transmitters at some point in the 2030s. The folder does not support it, because what failed in the debate was the size and need of the improvement and its novelty, none of which depends on the date.

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| Stepped slab is patented prior art (Ciena [US 10,983,369](https://patents.google.com/patent/US10983369), priority 2018; Marvell [US 11,428,963](https://patents.google.com/patent/US11428963), priority 2020) | no | Novelty does not improve with time. The patents are listed active to about 2039 and 2040 (`01-reply.md`, answer 1), which is the end of the new horizon, so they do not expire early enough to free "any foundry" within it. Claims were read by neither side. |
| Geometry may already be inside shipping Ciena or Marvell modulators | no | A market-rule question, unchanged by the horizon. It could be neither shown nor excluded (`01-reply.md`, answer 1a). More years make silent adoption by the patent holders more likely, not less. |
| No measured uniform-slab control; step's share is +11 to +13 GHz in the authors' simulation, about 2 GHz in Ciena's | partly | Time allows a with/without measurement to be made and published, but the folder gives no sign anyone is doing it, and the result could come out at the low figure. An evidence gap that time can close, not one it closes in the candidate's favour. |
| ~100 GHz modulator bandwidth is not shown to be needed: 400G/lane demonstrated with >67 GHz silicon MZMs at lower loss ([Tower/Coherent](https://towersemi.com/2026/03/23/03232026/); imec/Ghent as listed in the [preprint](https://arxiv.org/abs/2611.35453) Table 1) | no | This is "no demonstrated advantage over the incumbent". The folder contains no source stating a modulator bandwidth requirement for 400G/lane, and none at all about a later generation. Arguing that a post-400G generation in the 2030s will need it would be a new, unsourced claim. |
| 4.5 dB on-chip loss against 1.5-2.5 dB for competing silicon devices | no | A device property. The only way down that the folder mentions is a 1 mm device, which doubles Vπ to about 15 V (`01-critique.md`, Q4). |
| Headline pairs 104 GHz (-5 V) with Vπ 7.5 V (-3 V); TDECQ from averaged eyes; 400 Gb/s PAM4 not shown | partly | Reporting and test gaps that further work could fix. The honest single point remains 94 GHz and 7.5 V at -3 V. |
| One wafer, die count unstated, unnamed fab, design sits at the 500 nm distance below which loss rises markedly | partly | Multi-lot statistics and an overlay sensitivity study are the kind of thing extra years provide, if someone runs them. |
| No adopter, no foundry roadmap, platform belongs to a Chinese state laboratory with no industrial partner | partly | The scout's schedule (2028 cell, 2029-2030 qualification) no longer has to be met, and one or two mask iterations fit easily in thirteen years. But the missing item was an owner and a reason to adopt, not time. |
| Better challengers in the preprint's own Table 1 (0.5 mm slow-light MZM: 94.7 GHz, 2.4 dB, 405 Gb/s; imec 1 mm device: 1.5 dB loss) | no | They exist now and also get the extra years. |

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| Measured stepped-slab versus uniform-slab pair on one mask set | ~2028 | The Fudan / Zhangjiang authors, or any foundry with two partial-etch depths | None. No control device in paper or supplement (`01-critique.md`, Q2). |
| Transmitter-level benefit of the extra bandwidth, in dB of TDECQ or mW, net of 2-3 dB more loss | ~2029 | A transceiver house or the authors with a real driver | None. An LPO modelling study was found but not opened or verified (<https://arxiv.org/pdf/2606.23390>). |
| 400 Gb/s PAM4, unamplified and unaveraged, with a differential driver | ~2029 | Authors | None; the authors state their setup did not permit it. |
| Reading of the Ciena and Marvell claims; licence or design-around | before any PDK release | Any adopting foundry | None; claims not read by either side. |
| Second-foundry reproduction with lot-to-lot and overlay data | early 2030s | A commercial foundry | None. UMC/SILITH and Tower/Coherent all-silicon 400G efforts say nothing about slab geometry (`01-reply.md`, answer 7). |
| PDK cell and module qualification | mid-2030s | Foundry plus module maker | None. |

Every row is achievable within the horizon in terms of calendar time. None has a named owner or any evidence of activity in the folder.

## What the longer horizon makes worse
- **Conventional silicon MZMs.** They already carry 400G/lane at >67 GHz with a commercial SiGe driver, and the reported bottleneck is the driver, bond wires and receiver rather than the modulator (`01-critique.md`, Q3, secondary source). UMC's platform for pure-silicon 400G/lane opens for customer development in 2027 (<https://semiconductor-today.com/news_items/2026/jul/silith-umc-220726.shtml>). These lines get thirteen years of their own cell optimisation.
- **Other materials.** TFLN and III-V-on-silicon 400G modulators are already offered ([HyperLight](https://www.businesswire.com/news/home/20260317190165/en); [OpenLight/Tower](https://www.nasdaq.com/press-release/openlight-and-tower-semiconductor-demonstrate-400g-lane-modulators-built-silicon-0)), with far lower Vπ (HyperLight quotes 1.4 V at >110 GHz, per the proposal). Silicon's argument against them was cost and supply chain; a longer horizon gives them time to mature exactly there.
- **Silent absorption.** The critic's assessment was that foundries would absorb a slab tweak silently or ignore it. If it is absorbed, it stops being an identifiable innovation and may already breach rule 1; if ignored, there is nothing to assess. Extra years widen both branches.
- **Patents.** Expiry around 2039-2040 arrives too late to help within the horizon.

## Market rule
Unchanged, and unresolved. No PDK cell, MPW option or product demonstrably using a stepped slab at ~100 GHz was found by scout or critic, and the critic did not reject on rule 1. But the scout conceded that compliance cannot be established: the two patent holders are volume modulator suppliers who do not publish their cross-sections. As the folder stands the candidate is not shown to fail rule 1 and not shown to pass it.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1 Improvement / usefulness | 94 GHz vs 50-60 GHz foundry cells; step's share unmeasured (2 to 13 GHz); benefit at transmitter level unquantified; 2-3 dB more loss | No change. Not a timing issue. |
| 2 Replacement difficulty | Layout and doping change in an existing 300 mm flow; needs two partial-etch depths; licence unresolved | No change; patents run to the end of the horizon. |
| 3 Time to industry | Scout's 2028 / 2029-2030 estimate, no owner | Better on the calendar alone: a layout-level change could be qualified well before 2039 if wanted. Still no owner. |
| 4 Development cost | One or two mask iterations, no new tool; no cost figure | No change. |
| 5 Unit price at volume | No added step; more laser power per lane from higher loss | No change. |
| 6 Manufacturability | 300 mm "commercial standard" platform, unnamed; design on the loss cliff at 500 nm | No change in evidence; time would allow the overlay study that is missing. |
| 7 Evidence quality | Single-group preprint, early draft, one wafer, no control | No change today. Could improve, but nothing in the folder says it will. |
| 8 Incumbent's own roadmap | >67 GHz silicon MZMs already at 400G; UMC/SILITH platform; TFLN and III-V on sale | Worse. Incumbent and rivals have thirteen years, and no source ties a later generation to a silicon MZM bandwidth need. |
| 9 Market size and pull | IEEE P802.3dv and 3.2 Tb/s modules exist; no stated ~100 GHz requirement | No change. |
| 10 Open space | Idea patented by Ciena and Marvell; nobody found industrialising this device | No change. |
| 11 Supply chain and regulation | All-silicon; patents to ~2039-2040; Chinese state lab platform | No change. |

**Status:** STILL-FAILS (the failure was never about time: the stepped slab is 2018-2020 patented prior art, its contribution to bandwidth is unmeasured and may be about 2 GHz, 400G/lane already runs on >67 GHz silicon modulators at 2-3 dB lower loss, and rule 1 compliance cannot be established; the wider horizon only relaxes a schedule that had no owner)
