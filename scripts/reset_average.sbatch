#!/bin/bash
# Per-Hamiltonian-seed Born-weighted reset average (reset_average_test.py) as a SLURM
# array job: one array task = one realization seed. Averaging across seeds is left to
# post-processing (download the r{seed}.h5 files, average locally).
#
# Submit from the project root (so $(pwd) is the repo). This job checkpoints per init state
# (r{seed}.ckpt.h5), so it runs on the preemptible gpu_requeue partition: --requeue re-runs
# the same array task id -> same seed -> resumes from the checkpoint (or skips if r{seed}.h5
# already exists). Override the partition at submit for a non-preemptible run, e.g.
# `sbatch --partition=gpu_h200 ...`. Seed set + GPU image are read from the config at runtime.
#
#   mkdir -p log/reset_avg
#   sbatch --array=0-$((N_REALIZATIONS-1)) \
#     --export=ALL,CONFIG=sim_configs/<cfg>.yaml,STATE_DIR=final_state/<job_name>,OUT_DIR=results/<out> \
#     [--export=...,TOTAL_TIME=200.0,DT=2.0,NV_STATE=-X,CKPT_EVERY=5,EXTRA=--pairwise] \
#     scripts/reset_average.sbatch
#
# Required env: CONFIG, STATE_DIR, OUT_DIR.
# Optional env: TOTAL_TIME, DT (default: config simulation block), NV_STATE (default -X),
#               CKPT_EVERY (default: config simulation.checkpoint_every_init_states or 5),
#               EXTRA (extra flags passed through, e.g. --pairwise).
#
#SBATCH --job-name=reset_avg
#SBATCH --partition=gpu_requeue
#SBATCH --account=yao_lab
#SBATCH --gres=gpu:1
#SBATCH --constraint="a100|h100|h200|v100"
#SBATCH --exclude=holygpu7c0530,holygpu7c0522,holygpu8a19102,holygpu7c0709,holygpu8a31105
#SBATCH --requeue
#SBATCH --time=02:00:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=4000
#SBATCH --output=log/reset_avg/%x_%A_%a.out
#SBATCH --error=log/reset_avg/%x_%A_%a.err

set -euo pipefail

: "${CONFIG:?set CONFIG=sim_configs/<cfg>.yaml}"
: "${STATE_DIR:?set STATE_DIR=dir holding r{seed}_i{seed}.psi.{vec,metadata} pairs}"
: "${OUT_DIR:?set OUT_DIR=output dir for r{seed}.h5}"

PROJECT="$(pwd)"

# Pull a scalar value for a yaml key (first match): strip key/colon, quotes, trailing comment.
# Trailing `|| true`: a missing key (grep exits 1) or a SIGPIPE from `head` closing the pipe
# must NOT abort the job under `set -euo pipefail` -- it returns empty and the caller's
# ${VAR:-default} fallback handles it.
getcfg() {
  grep -E "^[[:space:]]*$1:" "$CONFIG" | head -1 \
    | sed -E "s/^[^:]*:[[:space:]]*//; s/[\"']//g; s/[[:space:]]*(#.*)?$//" || true
}

POINT_SEED=$(getcfg point_seed)
CUDA_SIF=$(getcfg cuda_sif)
USE_SHELL=$(getcfg use_shell)
TOTAL_TIME="${TOTAL_TIME:-$(getcfg total_time)}"
DT="${DT:-$(getcfg dt)}"
NV_STATE="${NV_STATE:--X}"
CKPT_EVERY="${CKPT_EVERY:-$(getcfg checkpoint_every_init_states)}"
CKPT_EVERY="${CKPT_EVERY:-5}"   # fall back to 5 if the key is absent from the config

SEED=$((POINT_SEED + SLURM_ARRAY_TASK_ID))
mkdir -p "$OUT_DIR"
OUT="$OUT_DIR/r${SEED}.h5"

SHELL_FLAG=""
[ "$USE_SHELL" = "true" ] && SHELL_FLAG="--use-shell"

echo "=========================================="
echo "reset_average  seed=$SEED  (point_seed=$POINT_SEED + task=$SLURM_ARRAY_TASK_ID)"
echo "config=$CONFIG  state_dir=$STATE_DIR  out=$OUT"
echo "total_time=$TOTAL_TIME  dt=$DT  NV_state=$NV_STATE  use_shell=$USE_SHELL  ckpt_every=$CKPT_EVERY"
echo "sif=$CUDA_SIF  node=$SLURM_NODELIST  start=$(date)"
echo "=========================================="

# dynamite deps (h5py/pyyaml/tqdm) live in the project-local python_libs_cuda/.
export SINGULARITYENV_PYTHONPATH="$PROJECT/python_libs_cuda"

singularity exec --nv "$CUDA_SIF" python "$PROJECT/reset_average_test.py" \
  "$CONFIG" "$STATE_DIR" "$OUT" \
  --realization-seed "$SEED" --total-time "$TOTAL_TIME" --dt "$DT" \
  --NV-state="$NV_STATE" --checkpoint-every-init-states="$CKPT_EVERY" \
  $SHELL_FLAG ${EXTRA:-}

echo "==== done seed=$SEED  end=$(date) ===="
