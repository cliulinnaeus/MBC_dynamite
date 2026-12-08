#!/bin/bash
# multi_chunk_sweep.sh — run scripts/chunk_sweep.sh over many configs, at most K at once.
#
# For sweeps made of many small configs that differ only in a parameter SLURM cannot vary inside one
# array (e.g. the 52 probe-scan configs: W x Omega_d x NV reset sign). One controller instead of one
# per config; K bounds how many arrays are in flight, i.e. how hard our own tasks pack the nodes
# (packing slows each pair 2-3x, BENCHMARKS 2026-12-07).
#
# Each config is driven by the unchanged chunk_sweep.sh (submit, drain, re-check on disk, rerun the
# incomplete chunks), with its log in log/chain/multisweep_<job_name>.log. A sweep that nears this
# controller's walltime hands its config off to a single-config chunk_sweep_controller (chunk_sweep.sh
# default, exit 75); configs not yet started are then left for a rerun of this script, which skips
# every config whose results are already complete.
#
# Usage:
#   bash scripts/multi_chunk_sweep.sh <list.txt> [--dry-run]      # list: one config path per line
#   K=13 bash scripts/multi_chunk_sweep.sh sim_configs/probe_scan/probes.txt
#
set -uo pipefail

LIST=${1:?usage: multi_chunk_sweep.sh <config-list.txt> [--dry-run]}
DRY=${2:-}
K=${K:-13}
ROOT=${ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}
cd "$ROOT" || exit 1
export ROOT

log() { printf '[%s] %s\n' "$(date '+%F %T')" "$*" >&2; }

mapfile -t CFGS < <(grep -vE '^[[:space:]]*(#|$)' "$LIST")
log "multi-sweep: ${#CFGS[@]} configs from $LIST, at most K=$K at once${DRY:+ (dry run)}"
mkdir -p log/chain

declare -A PID2CFG=()
n_ok=0; n_fail=0; n_handoff=0

reap() {   # wait for one sweep to finish and record its exit code (bash 4.4: no `wait -n -p`)
    local pid rc cfg
    while :; do
        for pid in "${!PID2CFG[@]}"; do
            kill -0 "$pid" 2>/dev/null && continue
            wait "$pid"; rc=$?
            break 2
        done
        sleep "${REAP_POLL:-30}"
    done
    cfg=${PID2CFG[$pid]}; unset "PID2CFG[$pid]"
    case $rc in
        0)  n_ok=$((n_ok + 1));  log "done      $cfg" ;;
        75) n_handoff=$((n_handoff + 1)); log "handed off $cfg (single-config controller continues it)" ;;
        *)  n_fail=$((n_fail + 1)); log "FAILED rc=$rc $cfg (see log/chain/multisweep_$(basename "$cfg" .yaml).log)" ;;
    esac
}

for cfg in "${CFGS[@]}"; do
    [ -f "$cfg" ] || { log "missing config $cfg"; n_fail=$((n_fail + 1)); continue; }
    while [ "${#PID2CFG[@]}" -ge "$K" ]; do reap; done
    name=$(basename "$cfg" .yaml)
    bash scripts/chunk_sweep.sh "$cfg" $DRY >>"log/chain/multisweep_${name}.log" 2>&1 &
    PID2CFG[$!]=$cfg
    log "started   $cfg (pid $!)"
    [ -z "$DRY" ] && sleep 20      # stagger submit_jobs.py + sbatch bursts
done
while [ "${#PID2CFG[@]}" -gt 0 ]; do reap; done

log "multi-sweep finished: $n_ok complete, $n_handoff handed off, $n_fail failed (of ${#CFGS[@]})"
[ "$n_fail" -eq 0 ]
