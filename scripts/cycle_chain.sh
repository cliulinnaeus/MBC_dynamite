#!/bin/bash
# cycle_chain.sh — submit the next cooling cycle once the previous one finishes.
#
# Generic serial chain driver for DEFAULT/CHUNK-mode configs (one h5 per
# (realization, init_state) pair). Takes an ordered list of configs; for each
# one it runs scripts/chunk_sweep.sh, which submits the chunked array, waits
# for it to drain, checks completeness ON DISK (h5 present, no .ckpt, final
# state + weight sidecar when applicable — never sacct, see CLAUDE.md), and
# resubmits only incomplete chunks (<= MAX_ROUNDS rounds). Only when a cycle
# is clean does the chain advance to the next config — cycle K+1 loads cycle
# K's saved final states, so this ordering is what makes the chain correct.
#
# Usage (login node or inside cycle_chain_controller.sbatch):
#   CONFIGS="sim_configs/eps_pilot/eps_pilot_e010_c2_W10_Omega2.828.yaml
#            sim_configs/eps_pilot/eps_pilot_e010_c3_W10_Omega2.828.yaml" \
#       bash scripts/cycle_chain.sh
#   CONFIGS="..." bash scripts/cycle_chain.sh --dry-run   # report, submit nothing
#
# Unattended: sbatch --export=ALL,CONFIGS="..." scripts/cycle_chain_controller.sbatch
# (one controller per independent chain/arm; arms run in parallel as separate
# controllers). All state is re-derived from disk, so killing and relaunching
# the controller is safe; near walltime the inner sweep hands off by
# resubmitting a fresh controller with the SAME full CONFIGS list (completed
# cycles are skipped instantly by the disk check).
#
set -uo pipefail

: "${CONFIGS:?set CONFIGS to an ordered whitespace-separated list of yaml paths}"

ROOT=${ROOT:-/n/netscratch/yao_lab/Lab/cheliu/MBC_dynamite_gpu}
cd "$ROOT" || exit 1

DRY_FLAG=""
[ "${1:-}" = "--dry-run" ] && DRY_FLAG="--dry-run"

log() { printf '[%s] [chain] %s\n' "$(date '+%F %T')" "$*" >&2; }

# The inner sweep's walltime handoff must resubmit THIS chain's controller
# (with the full config list), not a single-config chunk_sweep controller.
# exit 75 from chunk_sweep.sh signals "handed off, stop without advancing".
HANDOFF_CMD="sbatch --export=ALL,CONFIGS=\"\$CONFIGS\" scripts/cycle_chain_controller.sbatch"
export HANDOFF_CMD CONFIGS

n_total=0
for cfg in $CONFIGS; do n_total=$((n_total + 1)); done
log "chain of $n_total cycle(s):"
for cfg in $CONFIGS; do log "  $cfg"; done

i=0
for cfg in $CONFIGS; do
    i=$((i + 1))
    if [ ! -f "$cfg" ]; then
        log "HALT: config not found: $cfg"
        exit 1
    fi
    log "=== cycle $i/$n_total: $cfg ==="
    bash scripts/chunk_sweep.sh "$cfg" $DRY_FLAG
    rc=$?
    case $rc in
        0)
            log "cycle $i/$n_total complete"
            ;;
        75)
            log "controller handoff mid-cycle $i — a fresh controller resumes this chain"
            exit 0
            ;;
        *)
            log "HALT: cycle $i/$n_total failed (rc=$rc) — see chunk_sweep report; not advancing"
            exit "$rc"
            ;;
    esac
done

log "chain complete: $n_total/$n_total cycles clean"
