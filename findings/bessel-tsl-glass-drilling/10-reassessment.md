# Reassessment under the 2030s horizon: Etch-free, single-shot laser drilling of through-glass holes (Bessel TSL)

- **Slug:** `bessel-tsl-glass-drilling` | **First-run outcome:** WITHDRAWN in reply 1. Hard rule 1 passed. The scout conceded that the holes cannot be copper-filled with any demonstrated process, that the etch-based incumbent already sells the same diameter range on panels, that the value of removing the etch is unquantified, and that no development towards panels was found after June 2025.

Written from the files in this folder only. No new sources were opened and no new claims are made.

## Claim under the wider horizon
The most that can be put forward is: single-shot, etch-free drilling of roughly 10-15 µm vias in glass of about 0.5 mm, in pilot use at a glass or substrate maker in the first half of the 2030s, if copper fill at aspect ratios of 30-50 becomes routine and if avoiding the wet etch turns out to be worth money. Neither condition is supported by the folder.

## Objections from the first run
| Objection | Does a 2030s horizon answer it? (yes / partly / no) | Why |
|---|---|---|
| Holes cannot be metallised: best case in 1 mm glass is aspect ratio about 74; demonstrated fill stops near 10:1 to 12:1 (<https://patents.google.com/patent/US12200875>) | partly | Fill capability is a moving target and time helps here. A 50:1 panel fill tool was announced with orders opening December 2026 (<https://uanalyze.com.tw/articles/6365360963>), not yet demonstrated in a paper. If it works, the method's widest hole in 0.5 mm glass (15.5 µm, aspect ratio about 32) comes into range. But there are still no TSL hole metrics in 0.5 mm alkali-free glass, and none below 0.5 mm. |
| Geometry is not exclusive: LPKF offers 5 µm vias at up to 1:50 on 515 x 510 mm panels (<https://lide.lpkf.com/en/systems/system-overview>) | no | Nothing to do with time. The incumbent is already there and gets the same years. Better fill tools help it equally. |
| Value of removing the etch bath is unquantified; no buyer names the etch as a bottleneck | no | A demand question. The only source calling the etch a problem is AGC's own release (<https://www.agc.com/en/news/detail/1209204_2814.html>). More years do not create the evidence. |
| No quantitative results on alkali-free panel glass; headline data on fused silica, three holes per condition | yes | Pure maturity gap; a few years of work would settle it either way. Full credit, with the caveat that the result could be negative (thermal expansion several times that of silica, critic question 3). |
| Throughput capped by the 20-80 µs heater pulse (about 2 µm of travel per shot at 100 mm/s); 1000 holes/s against more than 5000 modifications/s for LIDE | partly | Beam tracking or stop-and-go is engineering that time allows, but none is published, and the cap comes from the method's own long pulse, which picosecond-exposure rivals do not have. |
| No statistics, placement accuracy or defect data | yes | Maturity gap. |
| No development since June 2025; the group's 2026 paper is a different two-pulse scheme; AGC says only "in the future" | no | This is absence of an actor, not shortage of time. A longer horizon makes a late start possible but does not supply anyone to make it. |
| Other etch-free routes nearer to hardware (Koukyo catalogue femtosecond machine: 5 µm exit hole in 1.2 mm soda-lime, <https://prtimes.jp/main/html/rd/p/000000278.000049537.html>; ISSP: aspect ratio about 20 in alkali-free glass, <https://monoist.itmedia.co.jp/mn/spv/2506/03/news022.html>) | no | They start ahead and also get the extra years. |
| Freedom to operate: CNRS patent US 10,131,017, claim 1 reads on the apparatus, estimated expiry October 2035 (<https://patents.google.com/patent/US10131017B2/en>) | yes | The wider horizon removes this one: from late 2035 the patent no longer blocks any builder. The AGC / University of Tokyo application (claims not found) remains. |
| First-run timeline (panel prototype 2028, pilot 2029-2030) not believable | yes | With a horizon of about 2039 the same steps can each slip by five years and still fit. Time was the whole of this objection. |

## What has to happen, and by when
| Milestone | Needed by | Who could do it | Evidence in folder that it is under way |
|---|---|---|---|
| Hole metrics, crack rate over thousands of holes and strength data in alkali-free glass at 0.5 mm | about 2029 | University of Tokyo, AGC | None since June 2025. |
| A copper-filled, thermally cycled via at the TSL geometry (10-15 µm, aspect ratio 30-50) | about 2030 | AGC or a substrate maker, with a plating-tool maker | Only the announced SCHMID 50:1 tool, which is not tied to this method. |
| A cost or yield figure showing the etch step is worth removing, or a buyer saying so | about 2030 | Glass or substrate maker | None; one search extract describes chemical etching as possibly advantageous for mass production (reply 1). |
| A scheme for several thousand holes per second despite the long heater pulse | about 2031 | Machine builder | None published. |
| Panel-size prototype machine | about 2032 | AGC with a drilling-machine builder (the proposal names Mitsubishi Electric and Via Mechanics as candidates, without evidence of involvement) | None. |
| Pilot use for fine-via interposers | 2034-2036 | Glass or substrate maker | None. |

## What the longer horizon makes worse
- **The etch-based incumbent.** LIDE-type machines are shipping on full panels from several vendors (LPKF, Philoptics, DR Laser, Han's Laser), glass-core production is planned for about 2027-2028, and by the early 2030s those lines will be installed and qualified. A challenger then has to displace a depreciated, qualified etch process, where in 2026 it would at least have competed for first-generation lines.
- **Rival etch-free routes.** Koukyo already sells the machine it used; excimer and CO2 direct drilling are on sale or near. If the etch does become a problem, these are placed to take the opening first, with single-laser systems that need no microsecond heater synchronised to a picosecond pulse.
- **Improved fill helps both sides.** A 50:1 fill tool makes the incumbent's 5 µm, 1:50 vias usable as much as it helps TSL holes, so it does not open a gap.
- **The physical idea is old.** The CNRS patent has produced no product since 2012 and the 2018 TSL version was judged by JST not to meet industry needs (proposal, weakness 4). More time has not helped it before.

## Market rule
Unchanged, and passed. No machine, service or panel using an ultrashort igniter plus a long heater pulse was found for sale by scout or critic, including in Korea and China. Disclosed nearest products: etch-based TGV machines, CO2 and excimer direct drilling, Koukyo's catalogue femtosecond machine.

## Changes to the matrix inputs
| Criterion | First-run evidence | Under the 2030s horizon |
|---|---|---|
| 1 Improvement / usefulness | Etch removed, value unquantified; geometry not exclusive; holes beyond demonstrated fill; slower than the LIDE laser step | Unchanged. Not a time issue. |
| 2 Replacement difficulty | Adds a synchronised fibre laser to known Bessel optics; removes a wet station; narrow-hole plating undeveloped | Slightly worse: by the 2030s the etch lines are installed and qualified. |
| 3 Time to industry | TRL 3-4; no prototype, no metallised via, no activity since June 2025 | Better on the calendar: a mid-2030s pilot fits if work restarts by about 2028. No sign that it will. |
| 4 Development cost | No figure; catalogue lasers | Unchanged. |
| 5 Unit price at volume | No evidence | Unchanged. |
| 6 Manufacturability | Silica only for headline data; panel glass at 0.3-0.5 mm without metrics; motion limit; no through-hole above 100 µs | Unchanged today; partly fixable with time. |
| 7 Evidence quality | One group, one paper, three holes per condition | Unchanged; fixable with time but nobody is seen doing it. |
| 8 Incumbent's own roadmap | LPKF 5 µm at 1:50 on panels; 6 µm at >15:1 at ECTC 2025; others shipping | Worse: more years, installed base. |
| 9 Market size and pull | Glass-core production planned 2027-2028; no roadmap asking for this geometry | Unchanged. |
| 10 Open space | Nobody developing it (also no demand signal); rival etch-free routes active | Unchanged. |
| 11 Supply chain and regulation | CNRS patent to about 2035; AGC co-owned application | Better: the CNRS patent expires inside the horizon. |

**Status:** STILL-FAILS (no shown advantage over the etch-based incumbent, which already sells 5 µm vias at 1:50 on panels; the one remaining benefit, removing the etch, has no value or buyer behind it and nobody is seen developing the method, none of which more years change)
