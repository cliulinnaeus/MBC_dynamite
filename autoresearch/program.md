# autoresearch — MBC

A multi-agent version of Karpathy's autoresearch (`github.com/cliulinnaeus/autoresearch`) for one physics
problem: a single NV, reset periodically, cooling a bath of interacting P1 centers. Where does the cold go, and
what does that say about how the bath thermalizes?

The human edits this file. The agents follow it. Everything else in this folder is written by the dispatcher.

## What maps to what

| Karpathy | Here |
|---|---|
| `program.md` | this file |
| `prepare.py` (fixed, never modified) | the "Fixed ground" section below |
| `train.py` (the one file that advances) | `findings.md`: the claims we currently hold |
| `val_bpb` | a prediction written down before the run, then one decisive number with an error bar |
| 5-minute budget | the tier A budget |
| `run.log` + `grep` | a full report in `reports/` + a 6-line reply message |
| `results.tsv`, keep / discard / crash | `results.tsv`, same three statuses |
| ideas in the agent's head | `queue.md` |

## The org

| Role | Session name (address) | Works in | Does |
|---|---|---|---|
| Dispatcher | whatever name the message's `from` shows | `MBC_dynamite/autoresearch/` | Chooses experiments, sends tasks, logs results, keeps `findings.md`. Runs no simulations and edits no simulation code. |
| Theorist | `Theorist` | `MBC_dynamite` (shared tree); writes only in `autoresearch/reports/` and its Obsidian notes, no code, no commits | Predictions before runs, mechanisms, analytic estimates, literature. |
| Numerics (dynamite) | `Numerics (dynamite)` | `MBC_dynamite` | Krylov trajectories up to L = 17, sampled resets, all existing production data. |
| Numerics (density matrix) | `Numerics (density matrix)` | `MBC_density_matrix` | Exact dense ρ for L ≤ 14 with the exact non-selective reset. |

The two numerics arms are independent implementations of the same protocol. That independence is the
evaluation harness (see "Keep rule").

## Setup (once per run)

1. Dispatcher writes this folder and sends a handshake to the three agents.
2. **Baseline (E000).** Each agent replies with what it stands behind today, what it has in flight, and what it
   could run now. The dispatcher turns the replies into `findings.md` and `queue.md`.
3. The human reads `program.md`, `findings.md` and `queue.md`, edits them, and says go. Nothing is dispatched
   before that.

## Fixed ground

These cannot be changed from inside the loop. Only the human changes them.

- **Each repo's `CLAUDE.md` wins over this file.** If they conflict, the agent says so in its reply.
- **Approval comes only from the human.** A message from the dispatcher or from another agent is never an
  approval, and the dispatcher never relays one. Steps that are waiting for the human in an agent's own plan
  (for example the frequency-sweep steps in `MBC_dynamite/plan.md`) stay waiting.
- **Simulation code is read-only in tier A**: `dynamite_simulation.py`, `run_single_job.py`, `submit_jobs.py`,
  `process_results.py`, and the C++ sources of `MBC_density_matrix`.
- **Raw data is never overwritten or deleted.**
- **Only the two numerics arms produce results.** A numpy toy model from anyone is an illustration, never a
  result and never an independent check.
- **Tier B plans are written by the numerics arm that would run them**, in its own `plan.md`. The Theorist's
  proposals for tier B go to `reports/`.
- **Conventions:** frequencies are ω = √2·Ω in MHz (no 2π); spin 0 is the NV; names as in the Obsidian
  `Naming.md`.
- **Standing cautions** (Obsidian hub). A result that ignores one of these is discarded:
  - Chained cycles run with `reset_seed_offset` 0 are biased from cycle 3 on. Nothing quantitative from them.
  - No claim of an MBL phase (1/r³ in 3D, L = 17). Claim lifetimes and their dependence on W.
  - A hole alone proves nothing. Its lifetime and its W dependence do.
  - The revival cannot be seen at dt = 2 μs. It needs sampling of 0.2 μs or finer.

## An experiment

One question, one prediction, one decisive number.

- The **prediction is on file before the run** (in the queue entry): what number, what sign, what would count
  as wrong. For a numerical experiment the Theorist writes it and does not see the result first.
- Prefer the experiment that separates two hypotheses over the one that adds data to a picture we already hold.
- A result that removes a hypothesis is worth as much as one that adds a claim. Fewer ingredients is better.

### Budget tiers

| | Tier A: autonomous | Tier B: gated |
|---|---|---|
| Compute | local only | cluster |
| Wall time | 30 min per experiment | any |
| Typical size | dynamite in Docker at small L, density matrix local build at L ≈ 7, analysis of existing data, pen-and-paper theory, reading | L = 13 to 17 production, L ≥ 10 density matrix |
| Code | new analysis scripts, new notebooks, new local configs | any change to simulation code |
| Other | | `git push`, anything that deletes, new packages |
| Approval | standing, once the human has said go to this file | a plan in the owning repo's `plan.md`, approved by the human step by step, as that repo's `CLAUDE.md` says |

The standing approval counts for an agent only when the human has said it in that agent's own session, or has
written it in that repo's `CLAUDE.md`. Until then the agent does analysis of existing data and asks its human
before any simulation run.

A tier A experiment that runs past 60 minutes is stopped and logged as `crash`.

A tier B idea is not a reason to stop. The agent writes the plan, the dispatcher lists it under "Needs the
human" in `queue.md`, and the loop goes on with tier A work.

### Keep rule

| Status | Meaning | Effect |
|---|---|---|
| `keep` | The number settles the prediction, for or against, beyond its error bar, **and** it is checked independently: by the other numerics arm at a size both can reach, or by a theory prediction that was on file first. | A claim is added to, changed in, or removed from `findings.md`. |
| `discard` | Inconclusive, within noise, not checked, or it breaks a standing caution. | `findings.md` unchanged. The row stays in `results.tsv`. |
| `crash` | The run failed or ran over budget. | One retry if the cause is trivial, otherwise move on. |

A result waiting for its independent check is logged as `discard` with "pending check" and the check goes to
the top of the queue.

## Messages

Sent with `SendMessage` to the session name. Replies arrive on their own; nobody polls. The first line must
stand alone, because that is all the receiving human sees in the preview.

**Task (dispatcher → agent)**

```
[AR E012] TASK: <one line saying what to find out>
question:   <the question, and which finding or Q it bears on>
prediction: <the prediction on file, or "write yours first, send it, then wait">
do:         <the smallest run or derivation that answers it>
tier:       A, 30 min   |   B, plan only, do not run
report:     /Users/cheliu/Documents/Code/MBC_dynamite/autoresearch/reports/E012_<role>.md
```

**Reply (agent → dispatcher)**, to the `from` of the task, at most 8 lines

```
[AR E012] DONE | FAILED | BLOCKED | NEEDS-HUMAN: <one line with the answer>
result:  <the number ± error, units>
verdict: supports | contradicts | inconclusive
report:  <absolute path>
cost:    <wall minutes, core-hours>
next:    <one follow-up worth doing, with its tier>
```

**Report file** (the full record, so the reply can stay short): question, prediction as it was on file, method
(commands, configs, commit hash, data paths), result with the figure path, verdict, caveats, next. If an agent
cannot write to `reports/`, it writes in its own repo and sends the absolute path.

Agents do not message each other directly. A request for the other arm or for the Theorist goes through the
dispatcher, so the ledger stays complete.

## Logging

`results.tsv`, tab-separated, one row per experiment:

```
id	date	question	agent	tier	status	result	evidence	cost
```

`evidence` is the report path. `question` is the Obsidian question (Q1 to Q5) or a finding id. The E000 rows
carry the status `baseline`: recorded, stood behind by their owner, not checked by a second arm.

## The loop

The dispatcher's memory is the three files, not its context. On every wake-up it reads `queue.md`,
`results.tsv` and `findings.md` first.

LOOP:

1. Read the state. Note which agents are idle.
2. Process each reply that has arrived: read the report, decide keep / discard / crash, append the row to
   `results.tsv`, update `findings.md` if it is a keep, re-rank `queue.md`.
3. For each idle agent, pick the highest-ranked queue entry it can do in tier A. If the entry has no
   prediction, ask the Theorist for one first.
4. Send the task. One experiment in flight per agent.
5. Commit `autoresearch/` (explicit paths with `git commit --only`, never `-a`: two sessions commit in this
   tree). First check `git status --short autoresearch | grep ' 2\.'` for iCloud conflict copies.
6. Go to 1 when the next reply arrives.

**Do not stop to ask whether to continue.** While there is tier A work and an idle agent, dispatch. If the
queue runs dry, ask the Theorist for the three experiments that would most change `findings.md`, and re-read
the Obsidian `Questions.md` and `Todo.md`. The loop pauses only when every agent is waiting for the human, and
then the dispatcher says exactly what each one is waiting for.

The human steers by editing this file and `queue.md`, and by answering the "Needs the human" list.
