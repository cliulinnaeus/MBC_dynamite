#!/bin/bash
# cool_chain.sh — unattended driver for the W=10 cooling-cycle chain.
#
# Runs cooling cycles back to back. Cycle k loads cycle k-1's saved final
# states, so the cycles are strictly serial. After each cycle drains, every
# realization is checked on disk; incomplete ones are resubmitted until the
# cycle is clean, then the next cycle starts.
#
# Why a filesystem check instead of sacct: the generated jobfile ends with an
# `echo`, so a CUDA abort inside the container still exits 0. All 150 cycle-5
# tasks reported COMPLETED while two had died on cudaErrorIllegalAddress.
#
# Reruns are safe: run_single_job.py early-exits when the output h5 exists, and
# BatchSimulation checkpoints every N init states, so a rerun resumes rather
# than restarting.
#
# Usage:
#   bash scripts/cool_chain.sh                 # run the chain
#   bash scripts/cool_chain.sh --dry-run       # report state, submit nothing
#   CYCLES="2 3 4 5" bash scripts/cool_chain.sh --dry-run    # self-test
#
set -uo pipefail

ROOT=/n/netscratch/yao_lab/Lab/cheliu/MBC_dynamite_gpu
cd "$ROOT" || exit 1

CYCLES=${CYCLES:-"11 12 13 14 15"}
SEED0=309           # sampling.point_seed
NSEED=150           # sampling.n_realizations
NINIT=50            # sampling.n_init_states
MAX_ROUNDS=5        # rerun rounds per cycle before halting the chain
POLL=300            # seconds between squeue polls
RESUBMIT_MARGIN=120 # minutes of controller walltime left before self-resubmit
MAILTO=cheliu@g.harvard.edu   # informational; see notify() for why mail is not sent here
CFG_DIR=sim_configs/prod_disorder_sweep
STATE=chain_state.txt

DRY_RUN=0
[ "${1:-}" = "--dry-run" ] && DRY_RUN=1

# Logs go to stderr so they can never contaminate a $(...) capture such as
# jid=$(submit ...). SLURM merges both streams into the controller .out file.
log() { printf '[%s] %s\n' "$(date '+%F %T')" "$*" >&2; }

# notify <subject> <body>
#
# Email is NOT sent from here. The cluster's MTA is an unconfigured
# esmtp-wrapper and no SMTP relay is reachable from login or compute nodes
# (localhost / smtp.fas / mailhub.rc / smtp.rc all refuse :25), so `mail`
# discards the message and prints an esmtprc warning. Only slurmctld can
# deliver mail, so notifications ride on SLURM --mail-type instead:
#   - per-cycle array BEGIN/END/FAIL  <- hpc.email in each cool_cycle*.yaml
#   - chain finished / chain halted   <- --mail-type=END,FAIL on the controller
# This function keeps the detailed narrative on disk for follow-up.
notify() {
    local line
    line="[$(date '+%F %T')] $1"
    log "NOTE: $1"
    [ "$DRY_RUN" = 1 ] && return
    { echo "$line"; printf '%s\n\n' "$2" | sed 's/^/    /'; } >>log/chain/notifications.txt
}

job_name() { echo "cool_cycle${1}_W10_Omega2.828"; }
cfg_path() { echo "${CFG_DIR}/cool_cycle${1}_W10_Omega2.828.yaml"; }

# ---------------------------------------------------------------- completion

# missing_tasks <cycle> -> comma-separated array task indices that are not done.
# A seed is done iff  r{s}.h5 exists, r{s}.ckpt.h5 absent, and exactly NINIT
# final-state .vec files were written.
missing_tasks() {
    local k=$1 job res fs s idx miss=()
    job=$(job_name "$k")
    res="results/${job}"
    fs="final_state/${job}"
    for ((idx = 0; idx < NSEED; idx++)); do
        s=$((SEED0 + idx))
        if [ ! -f "${res}/r${s}.h5" ] \
            || [ -f "${res}/r${s}.ckpt.h5" ] \
            || [ "$(ls "${fs}"/r"${s}"_i*.psi.vec 2>/dev/null | wc -l)" -ne "$NINIT" ]; then
            miss+=("$idx")
        fi
    done
    local IFS=,
    echo "${miss[*]}"
}

# failure_detail <cycle> <task-idx-csv> -> which node each failed task last ran on
failure_detail() {
    local k=$1 job out node idx
    job=$(job_name "$k")
    for idx in ${2//,/ }; do
        out=$(ls -t log/"${job}"/*_"${idx}".out 2>/dev/null | head -1)
        node=$(grep -m1 '^Node:' "$out" 2>/dev/null | awk '{print $2}')
        printf '  task %-4s seed %-5s node %-16s %s\n' \
            "$idx" "$((SEED0 + idx))" "${node:-?}" "$(basename "${out:-none}")"
    done
}

# ---------------------------------------------------------------- submission

# submit <cycle> [array-spec] -> echoes the new job id
submit() {
    local k=$1 array=${2:-} job jf jid
    job=$(job_name "$k")
    jf="jobs/jobfile_${job}.sh"

    # --dry-run regenerates the jobfile without submitting; this is the only
    # python invoked on a login node, and it is the sanctioned path per CLAUDE.md.
    python submit_jobs.py "$(cfg_path "$k")" --batch-init-states --dry-run >/dev/null || return 1

    if [ "$DRY_RUN" = 1 ]; then
        log "DRY RUN: would sbatch ${array:+--array=$array }$jf"
        echo ""
        return 0
    fi

    if [ -n "$array" ]; then
        jid=$(sbatch --parsable --array="$array" "$jf")
    else
        jid=$(sbatch --parsable "$jf")
    fi
    echo "$jid"
}

# wait_drain <jobid> — block until the array has no tasks left in the queue,
# self-resubmitting the controller if it is about to hit its walltime.
wait_drain() {
    local jid=$1
    [ -z "$jid" ] && return 0
    while squeue -j "$jid" -h -o %i 2>/dev/null | grep -q .; do
        sleep "$POLL"
        check_walltime
    done
}

# If the controller is close to its own walltime, hand off to a fresh one. Safe
# because every loop re-derives its state from the filesystem.
check_walltime() {
    [ -z "${SLURM_JOB_ID:-}" ] && return 0
    local left mins
    left=$(squeue -h -j "$SLURM_JOB_ID" -o %L 2>/dev/null)
    [ -z "$left" ] && return 0
    # %L is [DD-]HH:MM:SS
    case "$left" in
        *-*) mins=$(( ${left%%-*} * 1440 )); left=${left#*-} ;;
        *)   mins=0 ;;
    esac
    IFS=: read -r h m _ <<<"$left"
    mins=$((mins + 10#${h:-0} * 60 + 10#${m:-0}))
    if [ "$mins" -lt "$RESUBMIT_MARGIN" ]; then
        log "walltime low (${mins}m left) — resubmitting controller"
        notify "controller handing off" "Controller $SLURM_JOB_ID has ${mins}m left; a fresh controller has been submitted. The chain resumes from disk state."
        sbatch scripts/chain_controller.sbatch
        exit 0
    fi
}

# Wait for any cooling array already in flight, so a restarted controller does
# not double-submit alongside a live one.
wait_existing() {
    local n
    while :; do
        n=$(squeue -u "$USER" -h -n "$(for k in $CYCLES; do job_name "$k"; done | paste -sd,)" -o %i | wc -l)
        [ "$n" -eq 0 ] && break
        log "waiting on $n task(s) from a previously-submitted cooling array"
        sleep "$POLL"
    done
}

report_halt() {
    local k=$1 miss=$2 f="chain_report_cycle${k}.txt"
    {
        echo "Cycle $k stuck after $MAX_ROUNDS rerun rounds."
        echo "Still-incomplete tasks: $miss"
        echo
        failure_detail "$k" "$miss"
        echo
        for idx in ${miss//,/ }; do
            local e
            e=$(ls -t log/"$(job_name "$k")"/*_"${idx}".err 2>/dev/null | head -1)
            [ -n "$e" ] && { echo "--- $(basename "$e") ---"; tail -20 "$e"; echo; }
        done
    } >"$f"
    log "HALT: cycle $k stuck; report at $f"
    notify "cycle $k STUCK - chain halted" "$(cat "$f")"
}

# --------------------------------------------------------------------- chain

main() {
    mkdir -p log/chain
    log "chain driver starting (cycles: $CYCLES, dry_run=$DRY_RUN)"

    local pending="" k
    for k in $CYCLES; do
        [ -n "$(missing_tasks "$k")" ] && pending="$pending $k"
    done
    notify "chain started (cycles $CYCLES)" \
        "Controller job: ${SLURM_JOB_ID:-none}
Cycles requested: $CYCLES
Cycles still needing work:${pending:- none}
Excluded nodes come from hpc.exclude in each yaml."

    [ "$DRY_RUN" = 0 ] && wait_existing

    local summary="" t0 elapsed round miss jid
    for k in $CYCLES; do
        echo "$k" >"$STATE"
        t0=$SECONDS

        miss=$(missing_tasks "$k")
        if [ -z "$miss" ]; then
            log "cycle $k already complete — skipping"
            summary="$summary
  cycle $k: already complete"
            continue
        fi

        log "cycle $k: submitting full array ($NSEED tasks)"
        jid=$(submit "$k" "")
        notify "cycle $k submitted (jobid ${jid:-dry-run})" \
            "Config: $(cfg_path "$k")
Tasks: $NSEED
Incomplete before submit: $(echo "$miss" | tr ',' ' ' | wc -w)"
        wait_drain "$jid"

        round=0
        while :; do
            miss=$(missing_tasks "$k")
            [ -z "$miss" ] && break
            round=$((round + 1))
            if [ "$round" -gt "$MAX_ROUNDS" ]; then
                report_halt "$k" "$miss"
                exit 1
            fi
            log "cycle $k round $round: rerunning tasks $miss"
            notify "cycle $k round $round: $(echo "$miss" | tr ',' ' ' | wc -w) tasks rerunning" \
                "Tasks: $miss

$(failure_detail "$k" "$miss")"
            jid=$(submit "$k" "$miss")
            wait_drain "$jid"
            [ "$DRY_RUN" = 1 ] && break
        done

        elapsed=$(((SECONDS - t0) / 60))
        log "cycle $k COMPLETE in ${elapsed}m after $round rerun round(s)"
        summary="$summary
  cycle $k: ${elapsed}m, $round rerun round(s)"
        notify "cycle $k COMPLETE" \
            "Wall time: ${elapsed} min
Rerun rounds: $round
h5 files: $(ls "results/$(job_name "$k")"/r*.h5 2>/dev/null | grep -cv ckpt)/$NSEED
final states: $(ls "final_state/$(job_name "$k")"/*.vec 2>/dev/null | wc -l)/$((NSEED * NINIT))"
    done

    log "chain complete"
    notify "chain COMPLETE ($CYCLES)" "All requested cycles are done.
$summary"
}

main
