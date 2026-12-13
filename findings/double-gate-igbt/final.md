# Double-gate silicon IGBTs with a separately timed control gate - final summary

- **Slug:** `double-gate-igbt` | **Lane:** Power electronics | **Debate rounds:** 2 | **Critic's last verdict:** REJECT | **Outcome: REJECTED** on hard rule 2 (no believable path to industrial use by ~2030). Hard rule 1 was passed: nothing is on the market.

## Claim after debate
As revised by the scout in round 1 and then rejected: in a full-size 4.5 kV press-pack prototype (2800 V, 2100 A) a second, early-switched gate cut turn-off loss by 30% and total switching loss by 16% against the maker's single-gate device ([PCIM 2024 abstract](https://www.tib.eu/en/search/id/vde:566262067)). The claim was limited to modular multilevel converters for HVDC and STATCOM, with samples and converter trials, not fielded equipment, as the realistic 2030 outcome.

## Replaces / complements
Single-gate silicon IGBT / IEGT chips in high-voltage press-packs and modules. Drives and traction were removed from the claim in round 1.

## Advantage that survived scrutiny
- The press-pack figures (turn-off -30%, reverse recovery -18%, total -16%) and the chip-level figures in the [Toshiba 2022 release](https://toshiba.semicon-storage.com/eu/company/news/2022/06/igbt-iegt-20220615-1.html) were confirmed, abstract and release only; temperature, on-state voltage, device count and dV/dt are unknown.
- An independent group measured up to 48% lower turn-off loss with a double gate on 1.2 kV experimental chips ([PCIM 2025 abstract](https://www.tib.eu/en/search/id/vde:566541106)).
- Research is alive: a Toshiba ISPSD 2026 paper on short-circuit protection in double-gate IGBTs and a University of Rostock 6.5 kV double-gate driver poster (titles only: [ISPSD 2026 contents](https://www.proceedings.com/content/085/085857webtoc.pdf), [PCIM 2026 contents](https://www.proceedings.com/content/086/086051webtoc.pdf)).
- No double-gate device or matching driver is for sale or sampling.

## Advantage that did not survive
- **Turn-off saving at equal dV/dt.** Toshiba's own 1200 V paper says the saving comes with higher dV/dt, vanishes at high gate resistance and becomes a penalty below the single-gate ceiling ([JJAP 2021](https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v3/master/en/company/technical-review/pdf/JJAP_SBBD02_en.pdf)). No equal-dV/dt comparison was produced; the Mitsubishi 26% "at fixed dV/dt" figure stayed unverified after two rounds.
- **"No increase in conduction loss" and "one extra gate pad".** The JJAP paper reports a conduction-loss increase during the control-gate lead time. The base reverse-conducting chip is not a product and had a short-circuit weakness needing a new backside structure ([ISPSD 2024](https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v3/master/en/company/technical-review/pdf/ISPSD2024_Gejosan.pdf)).
- **Turn-on gain.** Probably absent in the press-pack; the 50% turn-on figure needed a third gate.
- **System-level value.** Unquantified; from switching loss alone a low single-digit share of HVDC valve loss.
- **Advantage over the single-gate desaturation pulse** (31% against 48% on the same chips, no new chip or housing): conceded as the likelier first adoption.
- **Breadth of replication.** Hitachi's 6.5 kV concept uses two chips, a different architecture; the Infineon 2025 paper concerns hybrid Si/SiC switches; one of the two Toshiba 2026 papers is probably the excluded back-gate variant (critic's inference).

## Path to industry and timeline
No device maker, driver maker or converter maker has committed to a product. Toshiba's 2022 aim of commercialisation "in and beyond 2025" has not visibly been met; its 2026 launches are single-gate. The scout conceded that the 2027-2029 date was a guess, that samples by 2030 need a commitment by about 2028, and that fielded HVDC use by 2030 is not believable.

## Remaining risks (ranked)
As listed by the critic: saving at equal dV/dt; short-circuit behaviour with the control gate off; fail-safe driver behaviour; net valve-loss saving; absence of any industrial owner. Also: whether higher dV/dt is usable in a submodule (unsourced either way) and the Rohm / Toshiba / Mitsubishi integration talks.

## Market status
Nothing orderable or sampling was found by scout or critic. Nearest products are single-gate reverse-conducting IGBTs (Hitachi Energy BIGT, Infineon RCDC) and single-channel drivers, including one launched on 10 December 2026 for 4.5 / 6.5 kV modules ([EE Journal](https://www.eejournal.com/industry_news/power-integrations-launches-first-compact-plug-and-play-gate-driver-for-high-voltage-railway-applications/)). Gap: neither side saw Toshiba's complete parametric list.

**Nearest surviving narrower claim:** none passed. The narrowed claim above (HVDC / STATCOM submodules, samples and trials by 2030) is what was rejected. The debate identified the single-gate desaturation pulse as the likelier first step, with the double gate "at best the second step" for new chip generations; that is a different technique and was not proposed as a candidate.

## Inputs for the evaluation matrix
| Criterion | Scout's evidence (not a score) |
|---|---|
| 1. Improvement / usefulness | Turn-off -30%, total switching loss -16% in one press-pack prototype; saving tied to higher dV/dt; net HVDC valve saving unquantified, conceded as low single digits from switching loss |
| 2. Replacement difficulty | Needs a new chip, a second gate contact in the housing, a two-output driver and new protection logic; scout: "system change, not a drop-in" |
| 3. Time to industry | No company commitment; best case samples and trials by 2030; fielded HVDC use by 2030 conceded as not believable |
| 4. Development cost | Same silicon wafer process in kind, but a new reverse-conducting chip, housing and driver must be qualified; no cost figure in folder |
| 5. Unit price at volume | no evidence in folder |
| 6. Manufacturability | Standard trench IGBT steps plus a second gate pad and runner; base RC chip needed a backside redesign for short-circuit capability |
| 7. Evidence quality | One kiloampere prototype from one company, abstract only; 1.2 kV chips elsewhere; no reliability, qualification or converter-level data |
| 8. Incumbent's own roadmap | Single-gate desaturation pulse gives 31% on existing chips; 3.3 kV SiC in production and a 6.5 kV SiC die sampling (55 A, no module); no SiC press-pack at kiloampere ratings found |
| 9. Market size and pull | HVDC and STATCOM valve makers named as buyers; no customer statement or market figure found |
| 10. Open space | Nobody is industrialising it; demonstrated since 2017 (Hitachi) without a product, which the critic reads as lack of an owner, not opportunity |
| 11. Supply chain and regulation | Silicon, existing lines; long design-in for equipment with decades of service life; concept widely patented, basic patent expired |

## Sources
- Primary: https://www.vde-verlag.de/proceedings-en/566262067.html ; https://www.tib.eu/en/search/id/vde:566262067 (abstract only)
- Toshiba: https://toshiba.semicon-storage.com/eu/company/news/2022/06/igbt-iegt-20220615-1.html ; https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v3/master/en/company/technical-review/pdf/JJAP_SBBD02_en.pdf ; https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v3/master/en/company/technical-review/pdf/ISPSD2024_Gejosan.pdf ; https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v3/apc/ja/company/technical-review/pdf/technical-review-2023_01_a04_jp.pdf ; https://toshiba.semicon-storage.com/eu/company/news/2026/02/igbt-iegt-20260217-1.html ; https://toshiba.semicon-storage.com/eu/company/news/2026/06/igbt-iegt-20260615-1.html ; https://toshiba.semicon-storage.com/ap-en/semiconductor/product/igbts-iegts/iegt-ppi.html
- Rostock: https://www.tib.eu/en/search/id/vde:566541106 ; https://www.tib.eu/en/search/id/vde:566541125 ; https://www.ief.uni-rostock.de/storages/uni-rostock/Alle_IEF/IEF/News/2026/Abstract_Vishwas_Acharya_Nayampalli.pdf
- Proceedings contents: https://www.proceedings.com/content/075/075185webtoc.pdf (ISPSD 2024) ; https://www.proceedings.com/content/082/082083webtoc.pdf (ISPSD 2025) ; https://www.proceedings.com/content/085/085857webtoc.pdf (ISPSD 2026) ; https://www.proceedings.com/content/086/086051webtoc.pdf (PCIM 2026)
- Hitachi: https://www.jstage.jst.go.jp/article/ieejeiss/144/3/144_221/_article/-char/en ; https://www.vde-verlag.de/proceedings-en/564424042.html (not verified at source)
- Mitsubishi (not verified at source): https://www.researchgate.net/publication/382135689_12_kV-Class_Double_Gate_CSTBT_with_Carrier_Profile_Control_for_Total_Switching_Loss_Reduction_of_Turn-Off_and_Tum-On
- Single-gate alternatives and drivers: https://eepower.com/technical-articles/control-method-for-a-reverse-conducting-igbt/ ; https://eepower.com/new-industry-products/igbt-and-diode-on-single-chip-deliver-enhanced-reliability/ ; https://www.eejournal.com/industry_news/power-integrations-launches-first-compact-plug-and-play-gate-driver-for-high-voltage-railway-applications/
- SiC: https://www.powersystemsdesign.com/articles/nomis-power-demonstrates-6-5-kv-sic-mosfet-advancing-a-high-voltage-roadmap-to-10-kv-and-20-kv-sic-igbts/97/23851
- Patents: https://patents.google.com/patent/US12362746B2/en ; https://patents.google.com/patent/US5714774A/en ; https://patents.google.com/patent/US11282937B2/en
- Corporate: https://eetimes.itmedia.co.jp/ee/articles/2603/27/news118.html ; https://www.nippon.com/en/news/yjj2026032700853
