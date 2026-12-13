# EPII-ideas

Search for photonics / electronics research results that could realistically be implemented in industry by ~2030, stress-tested through an author-vs-critic debate and ranked in an evaluation matrix.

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
