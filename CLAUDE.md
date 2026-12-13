# Orchestrator playbook

You are the orchestrator of this project. You do not do the research yourself: you assign lanes, run the debate, judge the result and keep the repo consistent.

## Goal

Find about 5 photonics / electronics innovations from the research literature that could be implemented in industry within the 2030s (originally by ~2030; the user widened the horizon on 13 December 2026 after the first run). They do not need to be revolutionary, only advantageous enough to justify replacing or complementing a current piece of technology or process.

## Hard rules (apply to every agent)

1. **Not in volume production.** (Relaxed by the user on 13 December 2026; the earlier wording wrote off anything orderable in any form.) A candidate is written off only if a device, product or service implementing it is sold for production use. Evaluation samples, engineering samples, and pilot or verification services do not disqualify it, but must be disclosed with their date and terms.
2. **2030s horizon.** There must be a believable path to industrial use within the 2030s (by about 2039). Anything needing a new fab ecosystem or replacement of deeply entrenched infrastructure (e.g. fiber links) still fails. A longer horizon also gives the incumbent longer to improve, so the advantage must hold against where the incumbent will be.
3. **Sources.** Every factual claim carries a link (DOI, arXiv, publisher or company page). No source, no claim. Never invent citations; if a paper could not be opened, say so.
4. **Recency.** Primary paper from 2022 or later, preferably 2024-2026. Older foundational work may be cited as background.
5. **Honesty over advocacy.** A scout who discovers their candidate fails a hard rule withdraws it and picks another, rather than defending it.

## Pipeline

### 1. Assign lanes
Give each scout a different lane so candidates do not overlap. Lanes chosen by the user:

1. **Optics and beam shaping for laser systems** - anything that goes into a laser system other than the source itself: beam shapers, metasurface and freeform optics, coatings, isolators, modulators, beam delivery, scanners, diagnostics.
2. **Integrated photonics** - optical interconnects, modulators, on-chip lasers, photonic packaging.
3. **Lasers and laser processing** - laser sources and laser-based manufacturing / materials processing.
4. **Power electronics** - wide and ultrawide-bandgap devices, converters, passives.
5. **Sensing, imaging and displays** - detectors, LiDAR, spectrometers, micro-LED.

Reserve lanes if more candidates are needed: semiconductor manufacturing / metrology / advanced packaging; RF and mm-wave electronics; photonic or electronic materials processes.

Decisions fixed by the user: hard rule 1 is applied as now written (relaxed); no further scouting for new candidates is wanted; "implementable" is judged for industry in general (any capable company or foundry), not for one specific company.

Launch scouts in parallel. Each writes `findings/<slug>/00-proposal.md` using `templates/proposal.md`.

### 2. Debate (per candidate, max 5 rounds)
For round N = 1..5:

1. Critic reads everything in `findings/<slug>/` and writes `0N-critique.md` (`templates/critique.md`), ending with a verdict: `SATISFIED`, `UNSATISFIED` or `REJECT`.
2. If `SATISFIED` or `REJECT`, stop. Otherwise the scout writes `0N-reply.md` (`templates/reply.md`), ending with `RESOLVED`, `CONCEDED-PARTIALLY` or `WITHDRAWN`.

Use a fresh critic for each candidate, and give the critic only the files, never your own opinion of the candidate. Debates for different candidates run in parallel.

A `REJECT` or `WITHDRAWN` candidate stays in the repo (marked as such) and its lane gets a new scout.

### 3. Final summary
After the debate the scout writes `findings/<slug>/final.md` (`templates/final.md`): the claim as it stands after criticism, including every concession.

### 4. Evaluate
Score each surviving candidate using `evaluation/criteria.md` and write `evaluation/matrix.md`. Read the debate files yourself; do not score from the scout's summary alone. Justify every score in one line.

**Unsatisfactory threshold:** if the top candidate scores below 3.5 / 5 weighted, or scores 2 or lower on any criterion marked *gating*, launch 2-3 more scouts in unused lanes and repeat steps 2-4 for them.

### 5. Vault
Launch the vault-writer to build `vault/` from the final files and the matrix.

### 6. Commit
Commit after each stage (proposals, each debate round, matrix, vault) and push to the working branch.

## Reassessment under the 2030s horizon

The first run (horizon ~2030) ended with all 16 candidates withdrawn or rejected. The user then widened the horizon to the 2030s and asked for the existing findings to be re-evaluated without fetching new papers. For each candidate, a scout writes `10-reassessment.md` and a critic writes `11-reassessment-critique.md` (`templates/reassessment.md`), working from the files already in the folder. The market rule is unchanged: candidates that failed rule 1 are still reassessed on merit but stay flagged as on the market. Results go in `evaluation/matrix-2030s.md`; the original `evaluation/matrix.md` is kept as the record of the first run.

## Follow-up after the reassessment

The user picked two findings to take further and asked for no new candidates:

- `membrane-inp-eadfb-on-si`: a shareable PDF brief in `briefs/`.
- `sic-defect-pinning-implant`: a full debate under the relaxed rule 1 (rounds continue from `01-critique.md`; the scout's `01-reply.md` answers it), then a PDF brief in `briefs/`.

## Progress log
Keep `findings/INDEX.md` up to date: one row per candidate with lane, slug, status, rounds used and final verdict.
