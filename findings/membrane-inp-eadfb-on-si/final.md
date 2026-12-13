# Membrane InP EA-DFB lasers on silicon photonics, 0.5 V drive - final summary

- **Slug:** `membrane-inp-eadfb-on-si` | **Lane:** Integrated photonics | **Debate rounds:** 1 | **Critic's last verdict:** UNSATISFIED | **Outcome: WITHDRAWN** by the scout in reply 1 (hard rule 5: no measured advantage over the purchasable incumbent survived; hard rule 2: the 2030 path does not cover the claimed 400G use)

## Claim after debate
No claim stands as an innovation. What remains as fact: NTT reported, in an abstract only, a four-channel membrane InGaAlAs EA-DFB array on silicon at 400 and 448 Gb/s PAM4 per channel with 100 µm modulators and a 0.5 V swing ([OFC Th4A.1](https://opg.optica.org/abstract.cfm?uri=OFC-2026-Th4A.1)), and a 26 fF, 150 µm membrane modulator driven by a CMOS inverter stage at 64 Gb/s (VLSI 2026, read via a [third-party summary](https://www.simpletechtrend.com/en/post/ntt-membrane-iii-v-eam-silicon-photonics-vlsi2026-en)).

## Replaces / complements
Proposed as a replacement for vertical-junction heterogeneous InP EAM-plus-laser on silicon (OpenLight / Tower PH18DA), silicon microring modulators with external lasers, and discrete InP EMLs in co-packaged and 400G-per-lane transmitters.

## Advantage that survived scrutiny
- Junction capacitance: 26 fF (150 µm membrane EAM) against 67 fF for the OpenLight device. The scout conceded this is not by itself something a buyer pays for.
- The abstract's figures (line rate, 0.5 V, 3.2 Tb/s per mm) were confirmed against the abstract page; neither side could open the full paper.

## Advantage that did not survive
- **4.5-fold lower swing and the 1 : 50 energy inference: withdrawn.** The proposal used 2.25 Vpp at 1.8 dB extinction from a panel report; OpenLight/Tower's own March 2025 release states 0.6 Vpp with >3.5 dB extinction at 400G per lane. The three incumbent figures (0.6 V, 2.0 V differential, 2.25 V) could not be reconciled. The membrane device's extinction ratio, TDECQ, equalisation, temperature and output power at 0.5 V are unknown.
- **"No external laser".** The packaged chiplet is described as fed by a 13 dBm CW laser through a 1×4 splitter, with an EAM bias of about 1 V on a separate rail; the proposal omitted both. The incumbent already integrates DFB lasers with 448G EAMs.
- **Energy.** NTT's estimated 0.75 pJ/bit at 64 Gb/s is not below the incumbent's quoted about 0.63 pJ/bit at 400G per lane (definitions differ).
- **Output power.** Documented membrane lasers give about 2 mW (25 °C) and 1 mW (80 °C) in fibre; the incumbent shows 3 dBm modulation amplitude. Link closure at 400G not shown.
- **400G product path.** NTT's PEC-3 is a 64 Gb/s chip-to-chip chiplet; no statement ties a 400G membrane EA-DFB to a product.

## Path to industry and timeline
NTT Innovative Devices only: PEC-3 commercial samples Q4 2028 (64 Gb/s class), production scale-up around 2031, meaningful output by 2033 per trade press. NEDO manufacturing programme selected October 2026; it does not name the membrane structure. No customer, wafer size or yield disclosed.

## Remaining risks (ranked)
1. No reliability data for regrown lateral-junction membrane lasers or EAMs on silicon.
2. Full primary paper unread by both sides.
3. Single originator; publications since about 2013 without a product.
4. Wafer diameter, yield and regrowth site unknown.
5. Whether NTT's PEC-2 engine (samples 2026) contains a membrane modulator is not settled (market rule).

## Market status
No membrane lateral-junction EA-DFB on silicon is offered for sale; the critic did not reject on rule 1. Nearest product: OpenLight / Tower vertical-junction EAM with integrated DFB lasers ("ready for customer prototyping" 2025; 3.2T DR8 alpha samples available), a different structure. Evidence points to an external laser and silicon modulators in PEC-2, but no source positively names its modulator type.

**Nearest surviving narrower claim:** the critic suggested restating it as 64 Gb/s-class optical I/O against rings, VCSELs and copper; the scout has no measured comparison for that market and did not adopt it. The reply notes there is no ready substitute in the dropped-candidates table.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1 Improvement / usefulness | 0.5 V swing (extinction unknown) vs incumbent's 0.6 Vpp at >3.5 dB; 26 fF vs 67 fF capacitance is the one measured difference left |
| 2 Replacement difficulty | Added on top of standard silicon photonics wafers; needs direct bonding plus MOCVD regrowth on the bonded film, a non-standard step; customers so far prefer external, replaceable lasers |
| 3 Time to industry | NTT: samples Q4 2028 for a 64 Gb/s product, scale-up about 2031, output by 2033; no 400G product date |
| 4 Development cost | NEDO programme with five companies, targeting tenfold productivity; no cost figure in folder |
| 5 Unit price at volume | Thin membrane uses less InP per lane than a discrete EML; no price or yield data in folder |
| 6 Manufacturability | Regrowth described as wafer-scale and stepper-aligned; wafer diameter, yield and which fab runs regrowth not stated |
| 7 Evidence quality | Single laboratory; primary source is an abstract; supporting paper read through a third-party summary; two IEEE pages unverified; no reliability or yield statistics |
| 8 Incumbent's own roadmap | OpenLight/Tower: 448G EAMs with integrated DFB lasers, alpha samples available, beta Q4 2026, under 2 W at 80 °C for 3.2T; Intel reports 45,000 h life on bonded lasers (search excerpt) |
| 9 Market size and pull | CPO engines and 3.2T modules; OFC 2026 panel names driver power and ring thermal control as problems; InP supply constrained; no named customer for the membrane device |
| 10 Open space | NTT is the only party pursuing it; no third-party patents found in one web search; adjacent heterogeneous InP on silicon is a marketed, fast-moving product line |
| 11 Supply chain and regulation | InP is supply-constrained; single-source originator; freedom to operate for others unexamined |

## Sources
- Primary, OFC 2026 Th4A.1 (abstract only): <https://opg.optica.org/abstract.cfm?uri=OFC-2026-Th4A.1>; earlier presentation: <https://opg.optica.org/abstract.cfm?uri=JSAPO-2025-8p_N203_5>
- VLSI 2026 paper, third-party summary: <https://www.simpletechtrend.com/en/post/ntt-membrane-iii-v-eam-silicon-photonics-vlsi2026-en>
- Hiraki et al., JLT 2023 (unverified): <https://ieeexplore.ieee.org/document/9947212/>
- Uncooled membrane EAM, 2023 (unverified): <https://ieeexplore.ieee.org/document/10141948>
- NTT process and status: <https://www.rd.ntt/e/research/JN202206_18502.html>, <https://www.rd.ntt/e/research/JN202405_26186.html>, <https://www.rd.ntt/research/JN202602_38182.html>
- OFC 2026 400G modulator panel report: <https://www.simpletechtrend.com/en/post/ofc2026-400g-lane-optical-modulators-siph-inp-panel-en>
- OpenLight / Tower: <https://www.eenewseurope.com/en/openlight-tower-show-400g-photonic-chip/>, <https://convergedigest.com/?p=100948>, <https://www.laserfocusworld.com/directory/finished-optics-coatings-components/optics/press-release/55363665/openlight-photonics-inc-openlight-introduces-32t-dr8-silicon-photonics-pics-as-well-as-16t-dr8-lro-and-lpo-variants>, <https://compoundsemiconductor.net/article/123810/OpenLight_shows_III-V_integrated_Si_photonics_at_OFC_2026>, <https://www.semiconductor-today.com/news_items/2026/mar/openlight-tfc-230326.shtml>, <https://convergedigest.com/openlight-heterogeneous-silicon-photonics-volume-production-ai/>, <https://openlightphotonics.com/newsroom/openlight-to-showcase-breakthrough-iii-v-heterogenous-integrated-silicon-photonics-innovations-and-production-capabilities-for-ai-cloud-and-high-speed-networking-at-ofc-2026>
- NTT roadmap and products: <https://group.ntt/en/ir/library/presentation/2025/pdf/251006_2.pdf>, <https://xenospectrum.com/en/ntt-pec-staged-roadmap/>, <https://eetimes.itmedia.co.jp/ee/articles/2511/25/news080_3.html>, <https://eetimes.itmedia.co.jp/ee/articles/2611/18/news059.html>, <https://xtech.nikkei.com/atcl/nxt/column/18/03120/032600007/>, <https://monoist.itmedia.co.jp/mn/spv/2309/07/news068_2.html>, <https://internet.watch.impress.co.jp/docs/column/nettech/2055057.html>
- NEDO programme: <https://group.ntt/en/newsrelease/2026/10/20/261020a.html>, <https://ai.watch.impress.co.jp/docs/news/2149645.html>
- Intel bonded-laser reliability (search excerpt): <https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2026-09/spie-pw-2025-hybrid-laser-rel-published-1-.pdf>
- InP shortage: <https://xenospectrum.com/en/lumentum-inp-ai-optics-shortage/>
- OFC 2026 paper digest (Sumitomo, Coherent): <https://photoncap.net/p/i-read-24-papers-the-press-releases>
- Other: <https://arxiv.org/abs/2602.08284>, <https://newelectronics.co.uk/content/news/collaborative-platform-demonstrates-inp-on-silicon-design-flow-for-optical-transceivers>
