# Reassessment critique: quasi-two-level edge splitting

Worked from the folder only; no searches.

## Check of the reassessment against the folder
- **No time credit taken that was not earned.** The withdrawal was for lack of advantage over products on sale, not for rule 2. The table marks eight of ten objections "no" and the other two "partly", which matches [final.md](final.md).
- **No concession reversed.** Worst-case peak about 1.37 pu against 1.5 pu for a three-level drive on sale ([Yaskawa G7 sheet](https://www.mroelectric.com/static/app/product/pdfs/yaskawa-g7.pdf)), unchanged edge steepness, "no output filter" withdrawn for SiC drives, no unmet need below 500 V: all kept. The possible per-edge dwell correction is named and expressly not credited, which is correct.
- **Incumbents accounted for.** Three-level drives, built-in sine filters, stock dv/dt filters and enhanced-insulation motors get the same years. Agreed; the three-level drive uses the same T-type stage without cable tuning, so wider SiC adoption helps the rival at least as much.
- **Is it too harsh?** No. The one time-dependent point, the spread of SiC low-voltage drives, is given "partly" and a possible gain on criterion 9. That is the most the folder allows: the market source expects IGBTs to dominate "in the foreseeable future" ([Interact Analysis](https://interact-analysis.prezly.com/how-are-silicon-carbide-devices-redefining-efficiency-limits-in-low-voltage-drives.json)), and the hybrid IGBT version has no published number.
- **One small generosity.** "Technically feasible well inside the 2030s" on criterion 3 is true of building it, but industrial use needs a reason, and the milestone table shows every row "None".

## Strongest remaining reason it is not in industrial use by 2039
It does not do what the filter does. Each half-step keeps the full dv/dt, so winding turn stress, bearing current and EMC are untouched and the filter cannot be shown to go; where the filter stays, the mid-point branch is added cost. The measured margin over a product on sale probably sits inside the same IEC 60034-18-41 stress band. The idea has gone unadopted since 2002, and [US 11,114,972](https://patents.google.com/patent/US11114972B2/en) is listed active to 2040.

**Verdict:** NOT-PLAUSIBLE
Rule 1: passes
