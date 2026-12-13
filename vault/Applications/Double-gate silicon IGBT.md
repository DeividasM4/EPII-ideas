---
tags: ["application"]
aliases: ["double-gate-igbt"]
lane: "Power electronics"
score: 2.45
verdict: "Rejected: no believable path to 2030 (hard rule 2)"
verdict_2030s: "Doubtful"
score_2030s: 2.55
market_rule: "Passes"
---
# Double-gate silicon IGBT

> [!failure] Did not pass the first-run debate (horizon about 2030)
> Rejected by the critic after two rounds on hard rule 2. Not a recommended innovation.

> [!summary] In one sentence
> In a full-size 4.5 kV [[Press-pack|press-pack]] prototype a second, early-switched gate cut [[Switching loss|turn-off loss]] by 30% and total switching loss by 16%; nothing is on the market, but the claim was rejected because no company is committed to building it and the gain is unproven at equal [[Voltage slew rate|dV/dt]].

**Replaces / complements:** Single-gate silicon [[IGBT]] / IEGT chips in high-voltage press-packs and modules, limited after round 1 to [[Modular multilevel converter|modular multilevel converters]] for [[HVDC]] and [[STATCOM]].

**Key number:** Turn-off loss -30%, [[Reverse recovery|reverse recovery]] -18%, total switching loss -16% in one 2800 V, 2100 A prototype (abstract only).

**Rank:** first run 12 of 16 failed candidates, weighted score 2.45 - see [[Evaluation Matrix]] and [[Lessons]]. Under the 2030s horizon: rank 11 of 16, score 2.55, critic "Doubtful", market rule "Passes" - see [[Evaluation Matrix 2030s]]

## How it works
An IGBT conducts with a dense plasma of electrons and holes stored in its drift layer. A dense plasma gives low conduction loss, but all of that charge has to be removed at every turn-off, which produces turn-off loss. In a conventional IGBT all trench gates are tied to one terminal. A double-gate IGBT wires a fraction of the trenches to a second terminal, the control gate. During conduction both gates are on; shortly before turn-off the control gate is switched off, the plasma thins out, and the main gate then has less charge to sweep out. Toshiba's version is also [[Reverse-conducting IGBT|reverse-conducting]] and housed in a press-pack ([Toshiba 2022 release](https://toshiba.semicon-storage.com/eu/company/news/2022/06/igbt-iegt-20220615-1.html)).

## What it promised and what survived
The promise was a chip that conducts like a slow IGBT and switches like a fast one. What survived:
- The press-pack figures and the chip-level figures in the Toshiba release were confirmed, from abstract and release only ([PCIM 2024 abstract](https://www.tib.eu/en/search/id/vde:566262067)).
- An independent group measured up to 48% lower turn-off loss on 1.2 kV experimental chips ([PCIM 2025 abstract](https://www.tib.eu/en/search/id/vde:566541106)).
- No double-gate device or matching driver is for sale or sampling.

## Why it failed
- **Saving at equal dV/dt.** Toshiba's own 1200 V paper says the saving comes with higher dV/dt and vanishes at high gate resistance ([JJAP 2021](https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v3/master/en/company/technical-review/pdf/JJAP_SBBD02_en.pdf)). No equal-dV/dt comparison was produced.
- **System-level value.** From switching loss alone, a low single-digit share of HVDC valve loss.
- **Single-gate alternative.** A [[Desaturation pulse|desaturation pulse]] gives 31% against 48% on the same chips with no new chip or housing; conceded as the likelier first adoption.
- **Not a drop-in.** It needs a new chip, a second gate contact in the housing, a two-output [[Gate driver|gate driver]] and new protection logic.
- **No owner.** Toshiba's 2026 launches are single-gate. Fielded HVDC use by 2030 was conceded as not believable.

## What would have to change to reopen it
The scout conceded that samples by 2030 need a company commitment by about 2028. The critic's remaining risks are the list of what would have to be shown: the saving at equal dV/dt, short-circuit behaviour with the control gate off, fail-safe driver behaviour, the net valve-loss saving, and an industrial owner. The debate saw the double gate as "at best the second step" for new chip generations, after the single-gate desaturation pulse.

## Under the 2030s horizon
The first-run rejection was on time alone, and on time the candidate now passes: commitment about 2031, samples 2032-2033, first HVDC valves 2037-2039, with no slack. What the horizon does not supply is a reason to take that route. The increment is the difference between 48% and 31% turn-off saving over a driver-only method, where switching loss is the minor term, and it needs a new chip, housing contact, driver and safety case. Nine years of demonstrations have produced no owner, and a valve maker choosing at that date will also weigh [[SiC]]. **Critic: doubtful.** Market rule: passes.

From `findings/double-gate-igbt/10-reassessment.md` and `11-reassessment-critique.md`; no new papers were read.

## Sources
- [Primary, PCIM 2024 (abstract only)](https://www.tib.eu/en/search/id/vde:566262067)
- [Toshiba 2022 release](https://toshiba.semicon-storage.com/eu/company/news/2022/06/igbt-iegt-20220615-1.html)
- [Toshiba, JJAP 2021](https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v3/master/en/company/technical-review/pdf/JJAP_SBBD02_en.pdf)
- [Toshiba, ISPSD 2024](https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v3/master/en/company/technical-review/pdf/ISPSD2024_Gejosan.pdf)
- [Rostock, PCIM 2025 (abstract)](https://www.tib.eu/en/search/id/vde:566541106)
- [ISPSD 2026 contents](https://www.proceedings.com/content/085/085857webtoc.pdf)
- [Single-gate control method](https://eepower.com/technical-articles/control-method-for-a-reverse-conducting-igbt/)
- [Gate driver launched 10 Dec 2026](https://www.eejournal.com/industry_news/power-integrations-launches-first-compact-plug-and-play-gate-driver-for-high-voltage-railway-applications/)

Full source list and debate: `findings/double-gate-igbt/final.md`
