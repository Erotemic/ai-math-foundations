# Adding something

Found a useful script in the middle of a repo? Please link directly to it. A tiny example of where it breaks would be great too :)

## Resources

Open the relevant folder from the [index](README.md), click the pencil on its README and propose a change. Copy a row and keep the six columns. For a new resource use this format, replacing the example URL.

```md
| [Name](https://example.org/) | Group | What worked | What to check | — | Untracked |
```

To track a GitHub project, replace the dash with a linked ISO date pointing to its full 40-character commit SHA and set the activity relative to the table date. Recent means 0–90 days inclusive, Quiet means older. Archived takes priority. Use the upstream owner’s archive flag. If you haven't checked, leave the row Untracked. For Hugging Face models and datasets, link the update date to the card URL plus /commits/main and use Hub. For a new topic, copy the table and activity note and add a link to the root table.

## Results

[Edit the leaderboard](leaderboard/README.md). Benchmarks sit under a group heading (`## Competition math`, `## Verified code`, ...) and each setting has its own `### Benchmark · split` section with one table:

```md
| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Goedel-Prover-V3 | Open | 98.96 | 665/672 | 4 | 2M | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
```

- **Weights** is `Open`, `Closed` or `—`.
- **Solved** is `solved/total` as the source prints it, or `—`. The build checks it against the score.
- **pass@k** is the number of independent attempts, or `—` for a search or agent run without a fixed k. Say what the run was in **Method** (`Whole proof`, `Whole proof + self-correction`, `Tree search`, `Agent`, `Informal + formal`).
- **Max tokens per attempt** (`50k`, `2M`, `32768`) only when the source states it. The token axis of the charts uses k times this number.
- **Source** links the exact table or post.

A different statement version, split or tool access gets its own section. If two sources disagree, keep both rows and mention it in the PR.

## Libraries

Libraries go under a `## Group · Domain` heading in [libraries/README.md](libraries/README.md), e.g. `## Science · Physics`. Reuse an existing heading if one fits.

## Reviewing a PR

- Check the team credit and follow the source. A GitHub owner may be hosting a mirror.
- Check the denominator, units and scoring rule. A score from a release post is a reported result. Please say if you reproduced it.
- Run `python3 build.py` with Python 3.11+ from the repo root and open `dist/index.html` in a browser (no server needed; the pages use no JavaScript). The site reads these tables at build time and has no separate database.
- The activity refresh uses `GITHUB_TOKEN` with public repository read access and `python3 refresh.py`, then `python3 build.py`. It checks tracked GitHub repositories only. Hub dates are reviewed manually. It never updates benchmark scores or dates of human review. If a lookup fails, check for a renamed repository before retrying.
- Keep private messages, invite links, unreleased results and held-out problems out of submissions.

The GitHub workflow builds a downloadable site for each PR and main push. Its Monday job refreshes the activity columns on main and builds a fresh artifact. The Pages job deploys the generated HTML on main and after a successful scheduled refresh. PR jobs have read-only access and never deploy.
