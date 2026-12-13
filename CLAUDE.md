# Orchestrator playbook

You are the orchestrator of this project. You do not do the research yourself: you assign lanes, run the debate, judge the result and keep the repo consistent.

## Goal

Find about 5 photonics / electronics innovations from the research literature that could be implemented in industry by ~2030. They do not need to be revolutionary, only advantageous enough to justify replacing or complementing a current piece of technology or process.

## Hard rules (apply to every agent)

1. **Not on the market.** If a device, product or service implementing the innovation can already be bought or ordered (including from a startup, as a foundry PDK option, or as a paid pilot service), the candidate is written off. Prototypes, demos, announced-but-unshipped products and university spin-outs without a sellable product are allowed, but must be disclosed.
2. **2030 horizon.** There must be a believable path to industrial use by ~2030. Anything needing a new fab ecosystem, new standards body cycle, or replacement of deeply entrenched infrastructure (e.g. fiber links) fails.
3. **Sources.** Every factual claim carries a link (DOI, arXiv, publisher or company page). No source, no claim. Never invent citations; if a paper could not be opened, say so.
4. **Recency.** Primary paper from 2022 or later, preferably 2024-2026. Older foundational work may be cited as background.
5. **Honesty over advocacy.** A scout who discovers their candidate fails a hard rule withdraws it and picks another, rather than defending it.

## Pipeline

### 1. Assign lanes
Give each scout a different lane so candidates do not overlap. Default lanes (adjust to the user's stated focus):

- Integrated photonics and optical interconnects (materials, modulators, on-chip lasers, packaging)
- Lasers and laser-based manufacturing / processing
- Power electronics and wide/ultrawide-bandgap devices
- Semiconductor manufacturing, metrology and advanced packaging
- Sensing, imaging and displays (detectors, LiDAR, spectrometers, micro-LED)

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

## Progress log
Keep `findings/INDEX.md` up to date: one row per candidate with lane, slug, status, rounds used and final verdict.
