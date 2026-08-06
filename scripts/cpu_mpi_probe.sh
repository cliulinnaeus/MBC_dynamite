#!/bin/bash
# Find why the CPU dynamite image dies at MPI_Init_thread when it runs run_single_job.py.
#
# bench_cpu_cycle1_W10 (jobs 37519264 and 37519692) lost all five tasks in ~16 s to:
#
#   OPAL ERROR: Unreachable in file ext3x_client.c at line 112
#   The application appears to have been direct launched using "srun", but OMPI was not built
#   with SLURM's PMI support and therefore cannot execute.
#   *** An error occurred in MPI_Init_thread
#
# Round 1 of this probe could NOT reproduce it: a bare `singularity exec dynamite.sif python -c
# "from dynamite import config; ..."` succeeded, both as a single job and as a concurrent 5-task
# array, on holy7c24601 and holy7c24602 — the same nodes that fail. So it is not the node, not the
# SLURM version, and not concurrency.
#
# What the real job does differently is run run_single_job.py, which imports yaml and then (via
# dynamite_simulation) h5py and numpy out of python_libs/ BEFORE dynamite. If that h5py were built
# against a parallel HDF5 / a different MPI than the container's, importing it first would
# initialise the wrong MPI stack. That is what section A and B test. Sections C-E then run the
# actual failing command under each candidate workaround.
#
# The real command cannot be allowed to run to completion (100 steps of L=17 is ~30 min), so it is
# wrapped in `timeout 90`. Exit 124 means it got past MPI init and started evolving — that counts
# as SUCCESS here. An OPAL/MPI error in the output is the failure being hunted.
#
# Submit with:
#   sbatch --partition=shared --account=yao_lab --time=20 --mem=2G -c 1 -D $PWD \
#          --output=log/chain/cpumpi_%j.out scripts/cpu_mpi_probe.sh

SIF="$PWD/dynamite.sif"
LIBS="$PWD/python_libs"
CFG="$PWD/sim_configs/bench_cpu_cycle1_W10.yaml"
RUNNER="$PWD/run_single_job.py"

echo "NODE=${SLURMD_NODENAME:-unknown}"
export SINGULARITYENV_PYTHONPATH="$LIBS"

echo "================ A. is python_libs' h5py MPI-enabled?"
singularity exec "$SIF" python -c "
import h5py, numpy, sys
print('h5py     ', h5py.__version__, h5py.__file__)
print('mpi build', h5py.get_config().mpi)
print('numpy    ', numpy.__version__, numpy.__file__)
print('hdf5     ', h5py.version.hdf5_version)
" 2>&1 | tail -8
echo "  -> exit ${PIPESTATUS[0]}"

echo "================ B. import order: yaml, h5py, numpy, THEN dynamite"
singularity exec "$SIF" python -c "
import yaml, h5py, numpy
from dynamite import config
config.L = 4
from dynamite.operators import sigmax
print('OK dim =', sigmax(0).dim)
" 2>&1 | tail -6
echo "  -> exit ${PIPESTATUS[0]}"

# C-E: the actual failing command, under each candidate fix. 124 == got past init == good.
try_real() {
    echo "================ $1"
    shift
    "$@" 2>&1 | grep -E 'OPAL ERROR|MPI_Init|Job index|GPU mode|Traceback|Error' | head -4
    local rc=${PIPESTATUS[0]}
    if [ "$rc" = "124" ]; then
        echo "  -> exit 124 (timed out while running == PASSED MPI init)"
    else
        echo "  -> exit $rc"
    fi
}

try_real "C. real runner, plain (control)" \
    timeout 90 singularity exec "$SIF" python "$RUNNER" "$CFG" 0

try_real "D. real runner, singularity --cleanenv" \
    timeout 90 singularity exec --cleanenv "$SIF" python "$RUNNER" "$CFG" 0

try_real "E. real runner, SLURM job/step vars stripped" \
    timeout 90 env -u SLURM_JOB_ID -u SLURM_JOBID -u SLURM_STEP_ID -u SLURM_STEPID \
    -u SLURM_STEPMGR singularity exec "$SIF" python "$RUNNER" "$CFG" 0

echo "================ done"
