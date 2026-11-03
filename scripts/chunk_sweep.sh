#!/bin/bash
# chunk_sweep.sh — unattended driver for a CHUNKED default-mode sweep.
#
# One array task = pairs_per_task consecutive (realization, init_state) pairs run
# serially (see run_single_job.py --chunk-size). This script submits the array,
# waits for it to drain, checks on disk which chunks are actually finished, and
# resubmits only the incomplete chunk indices until the sweep is clean.
#
# Why the runner needs a sweeper at all: a chunk that would overrun its walltime
# stops early on purpose (the deadline guard) and exits 0. SLURM requeues neither
# a clean exit nor a TIMEOUT, so the leftover pairs only get done because this
# loop resubmits their chunk. Reruns are cheap: run_single_job.py skips any pair
# whose h5 already exists, and an interrupted pair resumes from its .ckpt dir.
#
# Why a filesystem check instead of sacct: the generated jobfile ends with an
# `echo`, so a container that dies mid-run still reports COMPLETED (CLAUDE.md).
#
# Usage:
#   bash scripts/chunk_sweep.sh sim_configs/chunk_cpu_L17_150r_500i_W10.yaml
#   bash scripts/chunk_sweep.sh <config> --dry-run     # report state, submit nothing
#   MAX_ROUNDS=8 bash scripts/chunk_sweep.sh <config>
#
set -uo pipefail

CFG=${1:?usage: chunk_sweep.sh <config.yaml> [--dry-run]}
DRY_RUN=0
[ "${2:-}" = "--dry-run" ] && DRY_RUN=1

# Default to the checkout this script lives in, so the CPU (MBC_dynamite) and
# GPU (MBC_dynamite_gpu) clones each drive their own sweeps.
ROOT=${ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}
cd "$ROOT" || exit 1

MAX_ROUNDS=${MAX_ROUNDS:-5}   # rerun rounds before halting with a report
POLL=${POLL:-300}             # seconds between squeue polls
RESUBMIT_MARGIN=${RESUBMIT_MARGIN:-120}  # controller minutes left before handoff

log() { printf '[%s] %s\n' "$(date '+%F %T')" "$*" >&2; }

# getcfg <key> — scrape a scalar out of the yaml. Same grep/sed approach as
# scripts/reset_average.sbatch: no yaml parser is available outside the container,
# and running python on a login node is restricted to submit_jobs.py.
getcfg() {
    grep -E "^[[:space:]]*$1:" "$CFG" | head -1 |
        sed -E "s/^[[:space:]]*$1:[[:space:]]*//; s/[[:space:]]*#.*$//; s/^\"//; s/\"$//"
}

JOB_NAME=$(getcfg job_name)
NSEED=$(getcfg n_realizations)
NINIT=$(getcfg n_init_states)
SEED0=$(getcfg point_seed)
ISEED0=$(getcfg init_state_seed)
CHUNK=${CHUNK_SIZE:-$(getcfg pairs_per_task)}
MAXARRAY=$(getcfg max_array_size)
MAXARRAY=${MAXARRAY:-10000}
SAVE_STATES=$(getcfg save_final_state)
IS_EPS=$(getcfg reset_sampling_epsilon)   # non-empty => IS-aware: sidecars required

: "${JOB_NAME:?job_name missing from $CFG}"
: "${CHUNK:?sampling.pairs_per_task missing from $CFG (or set CHUNK_SIZE)}"

RES="results/${JOB_NAME}"
FS="final_state/${JOB_NAME}"
NPAIRS=$((NSEED * NINIT))
NCHUNKS=$(((NPAIRS + CHUNK - 1) / CHUNK))
JF="jobs/jobfile_${JOB_NAME}.sh"

log "config      $CFG"
log "job         $JOB_NAME"
log "pairs       $NPAIRS ($NSEED realizations x $NINIT init states)"
log "chunks      $NCHUNKS of $CHUNK pairs"
log "save states ${SAVE_STATES:-false}"

# ---------------------------------------------------------------- completion

# pair_done <realization_seed> <init_state_seed>
# Done iff the result h5 exists, no mid-evolve checkpoint dir is left behind,
# and (when save_final_state) the state .vec was written — plus the weight
# sidecar when the config is IS-aware (reset_sampling_epsilon present), since
# a chained IS cycle refuses to start without it.
pair_done() {
    local rs=$1 is=$2
    [ -f "${RES}/r${rs}_i${is}.h5" ] || return 1
    [ -d "${RES}/r${rs}_i${is}.ckpt" ] && return 1
    if [ "${SAVE_STATES}" = "true" ]; then
        [ -f "${FS}/r${rs}_i${is}.psi.vec" ] || return 1
        if [ -n "$IS_EPS" ]; then
            [ -f "${FS}/r${rs}_i${is}.psi.weight.json" ] || return 1
        fi
    fi
    return 0
}

# missing_chunks -> comma-separated chunk indices with at least one unfinished pair
missing_chunks() {
    local idx lo hi p rs is miss=()
    for ((idx = 0; idx < NCHUNKS; idx++)); do
        lo=$((idx * CHUNK))
        hi=$((lo + CHUNK))
        [ "$hi" -gt "$NPAIRS" ] && hi=$NPAIRS
        for ((p = lo; p < hi; p++)); do
            # Same row-major decomposition as job_index_to_seeds()
            rs=$((SEED0 + p / NINIT))
            is=$((ISEED0 + p % NINIT))
            if ! pair_done "$rs" "$is"; then
                miss+=("$idx")
                break
            fi
        done
    done
    # :- guard: expanding an empty array trips `set -u` on bash 3.2 (macOS)
    local IFS=,
    echo "${miss[*]:-}"
}

count_csv() { [ -z "$1" ] && echo 0 || tr ',' ' ' <<<"$1" | wc -w; }

# ---------------------------------------------------------------- submission

# submit <array-spec-or-empty> -> echoes new job id(s), space separated
submit() {
    local array=${1:-} jid jids="" lo hi

    # Regenerates the jobfile only; the sanctioned login-node python per CLAUDE.md.
    python submit_jobs.py "$CFG" --chunk-size "$CHUNK" --dry-run >/dev/null || return 1

    if [ -n "$array" ]; then
        if [ "$DRY_RUN" = 1 ]; then
            log "DRY RUN: would sbatch --array=$array $JF"
            echo ""
            return 0
        fi
        echo "$(sbatch --parsable --array="$array" "$JF")"
        return 0
    fi

    # Full sweep: split into MAXARRAY-sized index ranges, since a single array
    # cannot exceed SLURM's MaxArraySize.
    lo=0
    while [ "$lo" -lt "$NCHUNKS" ]; do
        hi=$((lo + MAXARRAY))
        [ "$hi" -gt "$NCHUNKS" ] && hi=$NCHUNKS
        if [ "$DRY_RUN" = 1 ]; then
            log "DRY RUN: would sbatch --array=${lo}-$((hi - 1)) $JF"
        else
            jid=$(sbatch --parsable --array="${lo}-$((hi - 1))" "$JF")
            jids="$jids $jid"
        fi
        lo=$hi
    done
    echo "${jids# }"
}

# wait_drain <jobids...> — block until none of the arrays have queued tasks.
# The -u filter guards against SLURM jobid reuse: a purged array's id can be
# reassigned to another user's job (seen 2026-08-21, job 40914692), and without
# the filter this loop waits on the foreign job indefinitely.
wait_drain() {
    local jids="$*"
    [ -z "${jids// /}" ] && return 0
    while squeue -j "${jids// /,}" -u "$USER" -h -o %i 2>/dev/null | grep -q .; do
        sleep "$POLL"
        check_walltime
    done
}

# Hand off to a fresh controller near walltime; all state is re-derived from disk.
check_walltime() {
    [ -z "${SLURM_JOB_ID:-}" ] && return 0
    local left mins h m
    left=$(squeue -h -j "$SLURM_JOB_ID" -o %L 2>/dev/null)
    [ -z "$left" ] && return 0
    case "$left" in
        *-*) mins=$(( ${left%%-*} * 1440 )); left=${left#*-} ;;
        *)   mins=0 ;;
    esac
    IFS=: read -r h m _ <<<"$left"
    mins=$((mins + 10#${h:-0} * 60 + 10#${m:-0}))
    if [ "$mins" -lt "$RESUBMIT_MARGIN" ]; then
        # HANDOFF_CMD lets a wrapping chain driver (scripts/cycle_chain.sh)
        # resubmit ITS controller instead; exit 75 (EX_TEMPFAIL) tells the
        # wrapper "handed off, do not advance". Standalone behaviour unchanged
        # apart from the exit code, which nothing consumed before.
        log "walltime low (${mins}m left) — resubmitting controller"
        if [ -n "${HANDOFF_CMD:-}" ]; then
            eval "$HANDOFF_CMD"
        else
            # -D overrides the controller's hard-coded #SBATCH -D (GPU clone).
            CFG="$CFG" sbatch -D "$ROOT" --export=ALL,CFG="$CFG" scripts/chunk_sweep_controller.sbatch
        fi
        exit 75
    fi
}

report_halt() {
    local miss=$1 f="chunk_sweep_report_${JOB_NAME}.txt" idx out e
    {
        echo "Sweep $JOB_NAME stuck after $MAX_ROUNDS rerun rounds."
        echo "Still-incomplete chunks ($(count_csv "$miss")): $miss"
        echo
        for idx in ${miss//,/ }; do
            out=$(ls -t log/"${JOB_NAME}"/*_"${idx}".out 2>/dev/null | head -1)
            printf '  chunk %-6s node %-16s %s\n' "$idx" \
                "$(grep -m1 '^Node:' "$out" 2>/dev/null | awk '{print $2}')" \
                "$(basename "${out:-none}")"
            grep -hE 'PAIR FAILED|DEADLINE' "$out" 2>/dev/null | sed 's/^/      /'
        done
        echo
        for idx in ${miss//,/ }; do
            e=$(ls -t log/"${JOB_NAME}"/*_"${idx}".err 2>/dev/null | head -1)
            [ -n "$e" ] && { echo "--- $(basename "$e") ---"; tail -20 "$e"; echo; }
        done
    } >"$f"
    log "HALT: sweep stuck; report at $f"
}

# --------------------------------------------------------------------- sweep

main() {
    mkdir -p log/chain "log/${JOB_NAME}"

    local miss jids round
    miss=$(missing_chunks)
    if [ -z "$miss" ]; then
        log "sweep already complete ($NCHUNKS/$NCHUNKS chunks) — nothing to do"
        return 0
    fi
    log "incomplete chunks before submit: $(count_csv "$miss")/$NCHUNKS"

    # First round submits the full array; the runner skips finished pairs, which
    # is cheaper than passing a 10k-element index list to sbatch.
    if ! jids=$(submit ""); then
        log "ERROR: submit_jobs.py failed to regenerate $JF — aborting"
        return 1
    fi
    log "submitted: ${jids:-dry-run}"
    [ "$DRY_RUN" = 1 ] && { log "dry run: state reported, nothing submitted"; return 0; }
    wait_drain "$jids"

    round=0
    while :; do
        miss=$(missing_chunks)
        [ -z "$miss" ] && break
        round=$((round + 1))
        if [ "$round" -gt "$MAX_ROUNDS" ]; then
            report_halt "$miss"
            return 1
        fi
        log "round $round: rerunning $(count_csv "$miss") chunk(s)"
        if ! jids=$(submit "$miss"); then
            log "ERROR: submit failed on round $round — aborting"
            return 1
        fi
        log "submitted: ${jids:-none}"
        wait_drain "$jids"
    done

    log "sweep complete: $NCHUNKS/$NCHUNKS chunks, $NPAIRS pairs, $round rerun round(s)"
    return 0
}

main
