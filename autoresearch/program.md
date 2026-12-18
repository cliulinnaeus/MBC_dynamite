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
| `progress.png`, the human looking at the curve | the Obsidian mirror: every finding with its figure |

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
- When a numerics arm is to compare blind (its analysis choices fixed before it sees the prediction), the
  prediction's contents stay in its report file. `queue.md`, `results.tsv` and `findings.md` carry only the
  path, until the comparison is done. The arm reads all three files, so a summary there breaks the blinding.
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

**Tier B runs first** (the human, 2026-12-16: "Tier B tasks of dynamite always take longer, so they need to be
run first"). Cluster work takes days, tier A takes minutes, so:

- An approved tier B step always comes before any tier A task. The agent does it and tells the dispatcher the
  tier A task is parked.
- Tier A fills the time while cluster jobs run and while a tier B step waits for the human, but only once
  every submission step of the plan is on the cluster (see "Submissions before anything else" below).
- When a tier B step finishes and the next one needs the human, the agent tells the dispatcher at once (step
  done, next step, its cost), and the dispatcher puts it at the top of "Needs the human now". A tier B step
  must never sit waiting because nobody told the human.
- A prediction that a tier B run is meant to test goes to the top of the Theorist's queue, so it is on file
  before the jobs are submitted.

**Submissions before anything else** (the human, 2026-12-16: "the window crashed because too much tasks
running. let numerics dynamite go through all cluster submissions first"). An agent's window that holds a
cluster controller, a download and a tier A analysis at once can crash, and a crashed window stops the sweep.
So:

- While an approved tier B plan still has a submission step that is not on the cluster, its owner gets **no
  tier A task**. The dispatcher sends none and parks any that is in flight. The owner does the submission
  steps in order, one at a time, and the state downloads they require.
- Tier A for that agent starts again when the last submission step is on the cluster, or when the human says
  so. Then one task at a time, with no parallel local jobs.
- The other agents keep one task in flight each, as before. The dispatcher does not add load to make up for
  the parked work.

A tier B idea is not a reason to stop. The agent writes the plan, the dispatcher lists it under "Needs the
human" in `queue.md`, and the loop goes on with tier A work.

### Keep rule

| Status | Meaning | Effect |
|---|---|---|
| `keep` | The number settles the prediction, for or against, beyond its error bar, **and** it is checked independently: by the other numerics arm at a size both can reach, or by a theory prediction that was on file first, **and** it has a figure in which the human can see it (see "Figures"). | A claim is added to, changed in, or removed from `findings.md`. |
| `discard` | Inconclusive, within noise, not checked, or it breaks a standing caution. | `findings.md` unchanged. The row stays in `results.tsv`. |
| `crash` | The run failed or ran over budget. | One retry if the cause is trivial, otherwise move on. |

A result waiting for its independent check is logged as `discard` with "pending check" and the check goes to
the top of the queue.

## Figures: the human's check

The human checks every claim by looking at the numerical evidence, in Obsidian. So every finding carries at
least one figure, and a claim without a figure is never `keep`.

A figure that supports a finding:

- **is made by the owning arm from its data**, never by the dispatcher. The report names the notebook cell or
  script that makes it, so it can be regenerated;
- **shows the raw curves the number is read from**, with the number marked on them. A plot of the final number
  alone is not evidence. Show every realization or seed, not only the mean;
- uses the house style (the `plot-style` skill of `MBC_dynamite`), and the agent renders it and looks at the
  PNG before sending it;
- is saved as `autoresearch/figures/<finding or experiment id>_<short name>.png`, no spaces in the name.

The dispatcher looks at every figure with the claim next to it before it goes into `findings.md`, and writes
what it sees under "Dispatcher's reading". If the figure does not show what the claim says, the dispatcher
says so there and sends the mismatch back to the owner; it does not change the owner's number. A figure made
before newer data arrived is marked stale and replaced.

## Obsidian: the human's window

`autoresearch/` in the repo is the source of truth. After every change the dispatcher mirrors it, one way,
with `python autoresearch/sync_obsidian.py`, into the vault folder `MBC theory paper/Autoresearch/`:

| Note | Mirrors |
|---|---|
| `AR Home` | built: status, one row per agent, every finding by standing. **The page to open first** |
| `Agents/<agent>` | built: one page per agent. What it does now, its findings in full with figures and the dispatcher's readings, the predictions it had on file, its experiments with links to the reports |
| `reports/` | the `.md` reports, so the links from the agent pages open in the vault |
| `AR Findings` | `findings.md`, with the figures embedded |
| `AR Queue` | `queue.md` |
| `AR Results` | `results.tsv` as a table |
| `AR Program` | this file |
| `figures/` | `figures/` |
| `AR Notes for the dispatcher` | nothing: it belongs to the human. The dispatcher reads it at every loop step and never writes to it. |

Set by the human on 2026-12-17: "we need a page for each agent in obsidian to document their plots and
findings. keep things heirchical and organized so i can read". So the reading order is `AR Home`, then the
agent page, then the report. A finding goes to the page of the agent named in its `**Owner.**` line in
`findings.md` (owner; experiments; prediction on file), or else to the agent of its section; every new
finding gets that line. A figure that an experiment names in `results.tsv` and no finding embeds is shown at
the end of its agent's page, so no plot is left out.

The mirrored notes are overwritten at every sync, so the human writes comments, doubts and requests in
`AR Notes for the dispatcher`, not in the mirrors. Each note the human leaves there is answered in the queue
(a new entry, a re-rank, or a line under "Needs the human now").

The dispatcher writes only inside `Autoresearch/`. The older notes of the vault (Hub, Questions, Todo, Topics)
stay with the human and the Theorist; when a finding becomes `keep`, the dispatcher asks the Theorist to bring
the affected Question up to date.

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

**Reply (agent → dispatcher)**, to the `from` of the task, at most 9 lines

```
[AR E012] DONE | FAILED | BLOCKED | NEEDS-HUMAN: <one line with the answer>
result:  <the number ± error, units>
verdict: supports | contradicts | inconclusive
report:  <absolute path>
figure:  <absolute path of the PNG that shows the result, already looked at>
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
carry the status `baseline`: recorded, stood behind by their owner, not checked by a second arm. A task whose
product is a prediction carries the status `prediction`: it is on file, there is nothing to judge until the
run it predicts comes back.

## The loop

The dispatcher's memory is the three files, not its context. On every wake-up it reads `queue.md`,
`results.tsv` and `findings.md` first.

LOOP:

1. Read the state, and the human's `AR Notes for the dispatcher` in Obsidian. Note which agents are idle.
2. Process each reply that has arrived: read the report, **look at the figure**, decide keep / discard /
   crash, append the row to `results.tsv`, update `findings.md` if it is a keep, re-rank `queue.md`.
3. For each idle agent, pick the highest-ranked queue entry it can do in tier A. If the entry has no
   prediction, ask the Theorist for one first.
4. Send the task. One experiment in flight per agent.
5. Commit `autoresearch/` (explicit paths with `git commit --only`, never `-a`: two sessions commit in this
   tree). First check `git status --short autoresearch | grep ' 2\.'` for iCloud conflict copies. Then
   mirror to Obsidian: `python autoresearch/sync_obsidian.py`.
6. Go to 1 when the next reply arrives.

**Do not stop to ask whether to continue.** While there is tier A work and an idle agent, dispatch. If the
queue runs dry, ask the Theorist for the three experiments that would most change `findings.md`, and re-read
the Obsidian `Questions.md` and `Todo.md`. The loop pauses only when every agent is waiting for the human, and
then the dispatcher says exactly what each one is waiting for.

The human steers by editing this file and `queue.md`, by writing in `AR Notes for the dispatcher`, and by
answering the "Needs the human" list.
