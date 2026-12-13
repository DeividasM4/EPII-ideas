# Stepped-slab all-silicon Mach-Zehnder modulator (~100 GHz) - final summary

- **Slug:** `stepped-slab-silicon-mzm` | **Lane:** Integrated photonics | **Debate rounds:** 1 | **Critic's last verdict:** UNSATISFIED | **Outcome: WITHDRAWN** by the scout in reply 1 (hard rule 5: the advantage did not survive; hard rule 1 compliance could not be established)

## Claim after debate
No claim stands as an innovation. What remains as fact: a 2 mm all-silicon carrier-depletion MZM on a 300 mm line was measured at 94 GHz EO bandwidth at -3 V with Vπ 7.5 V and 4.5 dB on-chip loss, in a single-group preprint that is not peer reviewed ([primary](https://arxiv.org/abs/2611.35453)). The contribution of the stepped (70/150/220 nm) slab to that bandwidth is unmeasured.

## Replaces / complements
Proposed as a replacement for the uniform-slab silicon MZM cell in foundry PDKs (50-60 GHz published cells) and as an all-silicon alternative to TFLN and III-V-on-silicon modulators for 400 Gb/s per lane.

## Advantage that survived scrutiny
- The measurements themselves were confirmed by the critic: 94 GHz (-3 V) and 104 GHz (-5 V); one-wafer statistics (mean 92.8 GHz, σ 2.4 GHz at -3 V); 360 Gb/s PAM4 below the soft-decision FEC threshold.
- The authors' statement that no mask or process module was added (existing 70 nm and 150 nm etches) was confirmed as an author statement.

## Advantage that did not survive
- **Novelty.** The stepped slab is patented prior art: Ciena US 10,983,369 (priority 2018) and Marvell US 11,428,963 (priority 2020). The proposal missed both. Patent claims were not read by either side.
- **Size of the effect.** No measured uniform-slab control exists. The authors' simulation gives +11 to +13 GHz; Ciena's simulation of the same idea gave about 2 GHz.
- **Headline pairing.** "104 GHz at Vπ 7.5 V" mixes two bias points; Vπ at -5 V is not reported; data were taken at -2.5 V.
- **Need.** 400 Gb/s per lane was already demonstrated with >67 GHz silicon MZMs at lower loss (Tower/Coherent; imec/Ghent as listed in the preprint's Table 1). No source gives the benefit of the extra bandwidth in dB or mW.
- **Loss.** 4.5 dB against 1.5-2.5 dB for competing silicon devices. "2 dB from the step, according to the authors" was a misattribution (authors' simulation: about 0.4-0.5 dB). The 0.85 dB TDECQ came from averaged eyes with a PDFA.
- **"Any foundry can adopt it"** was withdrawn pending the unread patent claims.

## Path to industry and timeline
None established. The fab is unnamed, no industrial adopter or foundry roadmap was found, and the scout's 2027-2030 timeline has no owner. 400 Gb/s PAM4 has not been shown with this device.

## Remaining risks (ranked)
1. The geometry may already be inside shipping Ciena or Marvell modulators; this could be neither shown nor excluded.
2. The step's real contribution may be about 2 GHz.
3. Patents in force to about 2039-2040; licence position unknown.
4. Loss sensitivity to the 500 nm step-to-rib distance; one wafer, die count not stated.
5. Better challengers in the preprint's own Table 1 (0.5 mm slow-light MZM: 94.7 GHz, 2.4 dB, 405 Gb/s; imec 1 mm device: 1.5 dB).

## Market status
No PDK cell, MPW option or product demonstrably using a stepped slab at ~100 GHz was found by scout or critic. Nearest items: 50-60 GHz silicon MZM cells (GlobalFoundries, ST); TFLN (HyperLight) and III-V-on-silicon (OpenLight/Tower) 400G modulators, which are purchasable but use different materials; Tower/Coherent all-silicon 400G demonstration, availability not stated; UMC/SILITH platform open for customer development in 2027. The critic did not reject on rule 1, but the scout conceded that compliance cannot be established because the patent holders do not publish their cross-sections.

**Nearest surviving narrower claim:** none identified in the debate. The reply names reserve candidates for the lane (undercut-heater trimming, phase-change phase shifters), not a narrower version of this one.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1 Improvement / usefulness | 94 GHz vs 50-60 GHz foundry cells, but step's share unmeasured (+11-13 GHz simulated by authors, ~2 GHz in Ciena patent); benefit at transmitter level not quantified; 400G already shown with >67 GHz MZMs |
| 2 Replacement difficulty | Layout and doping change inside an existing 300 mm flow per authors; needs two partial-etch depths, which not all foundries offer; patent licence unresolved |
| 3 Time to industry | Scout's estimate 2028 PDK cell, 2029-2030 qualification; no adopter, fab unnamed; 400 Gb/s PAM4 not demonstrated |
| 4 Development cost | Scout: one or two mask iterations, no new tool or material; no cost figure in folder |
| 5 Unit price at volume | No added process step claimed; 2-3 dB more optical loss implies more laser power per lane; no price data in folder |
| 6 Manufacturability | Made on a 300 mm "commercial standard" platform (unnamed); design sits at the 500 nm distance below which loss rises markedly; overlay tolerance unknown |
| 7 Evidence quality | Single-group preprint, early draft with template residue, one wafer, die count unstated, no measured control |
| 8 Incumbent's own roadmap | Tower/Coherent 420 Gb/s PAM4 and imec/Ghent 212.5 GBaud with >67 GHz silicon MZMs; UMC/SILITH 400G pure-silicon platform; bottleneck reported as driver, bond wires, receiver |
| 9 Market size and pull | IEEE P802.3dv task force and 3.2 Tb/s modules exist; no source states a ~100 GHz modulator bandwidth requirement |
| 10 Open space | Idea patented by Ciena (2018) and Marvell (2020); TFLN and III-V 400G modulators already offered; no one found industrialising this specific device |
| 11 Supply chain and regulation | All-silicon, no new material; patents active to ~2039-2040; platform belongs to a Chinese state laboratory, no industrial partner declared |

## Sources
- Primary preprint (Fudan / Zhangjiang): <https://arxiv.org/abs/2611.35453>
- GlobalFoundries 60 GHz MZM, OFC 2026 W1A.2: <https://opg.optica.org/abstract.cfm?URI=OFC-2026-W1A.2>
- ST PIC100 (not opened by scout or critic): <https://blog.st.com/pic100>
- Ciena US 10,983,369: <https://patents.google.com/patent/US10983369>
- Marvell US 11,428,963: <https://patents.google.com/patent/US11428963>
- Dual-slab-layer modulator patent (search result only): <https://patents.google.com/patent/US10852570>
- Tower / Coherent 400 Gb/s/lane release: <https://towersemi.com/2026/03/23/03232026/>
- Coherent demo, trade press (search excerpt): <https://www.fibre-systems.com/article/coherent-demonstrates-industry-first-400glane-si-photonics-cpo-platform-diversity-multi>
- Tower/Coherent limitation, secondary source (search excerpt): <https://cloud.tencent.com/developer/article/2650013>
- UMC / SILITH: <https://semiconductor-today.com/news_items/2026/jul/silith-umc-220726.shtml>
- OpenLight / Tower 400G modulator: <https://www.nasdaq.com/press-release/openlight-and-tower-semiconductor-demonstrate-400g-lane-modulators-built-silicon-0>
- HyperLight TFLN: <https://www.businesswire.com/news/home/20260317190165/en>, <https://businesswire.com/news/home/20250325461709/en/HyperLight-Launches-110GHz-Intensity-Modulator-with-Record-low-V-Leveraging-Its-TFLN-Chiplet-Platform>
- Han et al. 2023, slow-light MZM: <https://doi.org/10.1126/sciadv.adi5339>
- Yue et al. 2025, equalised MZM: <https://arxiv.org/abs/2410.09816>
- Hu et al., 400 Gb/s microring: <https://arxiv.org/abs/2509.01555>
- LPO modelling study (not opened, not verified): <https://arxiv.org/pdf/2606.23390>
- IEEE P802.3dv: <https://www.ieee802.org/3/dv/index.html>
