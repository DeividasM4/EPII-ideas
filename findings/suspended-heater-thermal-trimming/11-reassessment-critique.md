# Reassessment critique: Permanent phase trimming by over-driving suspended heaters

Checked `10-reassessment.md` against `00-proposal.md`, `01-critique.md`, `01-reply.md` and `final.md`. No new sources opened.

## Check of the objections table
- **Timing is credited where it was the objection, and only there.** Rule 2 was a stated withdrawal reason, and the "yes" on that row is fair: no new tool, material, fab or standard is needed, and the missing retention test takes months. The value, speed, differential-ageing and Femtum rows are rightly "no".
- **No concession is reversed.** The narrowing to silicon-nitride arms, the retained heater / driver / monitor loop, the custom (not catalogue) heater and the missed Femtum product all stand.
- **Slightly too harsh on retention.** The authors' model gives -0.19 rad over 5 years at 100 °C (`final.md`). With the control loop kept anyway, that residual costs a small fraction of P_π (1.7 mW). Retention at ordinary module temperatures is therefore probably not what kills the method; calling the expected test outcome "unfavourable" overstates it below about 100 °C.
- **But that correction cuts the other way on value.** If the loop stays and drift is tolerable, what is left is still 0.2-2.3 mW per element with no hardware removed. That objection is independent of the date, and the reassessment says so.
- **Rivals in the late 2030s** are covered: laser trimming on sale now, implant trimming on standard tools, and undercut heaters spreading, which enlarges the addressable set while shrinking the saving per element. This last point is the important one and is stated correctly.
- **Criterion 3 "better"** is justified; criteria 1 and 8 are unchanged or worse, as recorded.

## Strongest remaining reason it is not in industrial use by 2039
No one has a reason to qualify it. The saving is a milliwatt-scale setpoint power on the very platforms where holding power is already small; the same function is sold by a vendor who takes responsibility and needs no undercut or pads; and the one differentiator (trimming diced or packaged parts at zero capital cost) has no named use case and no demonstration on a packaged part. A fabless user could apply it unaided tomorrow, and in 18 months the folder records nobody doing so. Technically possible, commercially unowned.

**Verdict:** DOUBTFUL
Rule 1: passes
