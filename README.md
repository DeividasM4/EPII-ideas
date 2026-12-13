# EPII-ideas

Search for photonics / electronics research results that could realistically be implemented in industry within the 2030s, stress-tested through an author-vs-critic debate and ranked in an evaluation matrix.

## How it works

1. **Scout** agents each take one technology lane, pick the single best candidate paper/innovation, and write a proposal: why it matters, what it replaces or complements.
2. A **Critic** agent reads the proposal, independently checks the claims, and asks how it could fail.
3. The scout replies. Critique/reply repeats up to **5 rounds** or until both sides are satisfied.
4. The **orchestrator** scores all surviving candidates in a weighted matrix. If the best one is unsatisfactory, more scouts are launched.
5. A **Vault writer** condenses everything into an Obsidian vault with a linked glossary.

## Layout

| Path | Contents |
|---|---|
| `CLAUDE.md` | Orchestrator playbook (rules, pipeline, stop conditions) |
| `.claude/agents/` | Agent definitions: `scout`, `critic`, `vault-writer` |
| `templates/` | File formats the agents must follow |
| `findings/<slug>/` | One folder per candidate: proposal, debate rounds, final summary |
| `evaluation/` | Scoring criteria and the final matrix |
| `vault/` | Compact Obsidian vault (open this folder as a vault) |

## Status (13 December 2026)

**First run (horizon about 2030):** 16 candidates were proposed and debated across five lanes. None passed: each was withdrawn by its scout or rejected by its critic. Record: `evaluation/matrix.md`.

**Re-evaluation (horizon widened to the 2030s, same findings, no new papers):** `evaluation/matrix-2030s.md`. One candidate is plausible and not on the market (membrane InP laser-modulator, narrowed, 2.45 / 5); three are plausible on merit but already purchasable (SiC proton/helium implant 3.71, perovskite X-ray panels 3.08, hollow-core kW delivery 3.00); eight are doubtful and four not plausible. No candidate meets the full standard.

`findings/INDEX.md` lists every candidate with both outcomes. Open `vault/` in Obsidian and start at `Home.md` for the compact version with a linked glossary.

**Follow-up (same day):** the market rule was relaxed (written off only if sold for production use) and the SiC implant was debated in full: the critic was satisfied after three rounds on a narrowed claim, score 3.34 / 5 (addendum in `evaluation/matrix-2030s.md`). Shareable PDF briefs for the two findings taken further are in `briefs/`: `membrane-inp-laser-modulator.pdf` and `sic-proton-implant.pdf` (HTML sources and render script in `briefs/src/`). No further scouting is planned.
