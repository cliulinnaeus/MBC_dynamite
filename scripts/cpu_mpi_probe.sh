#!/bin/bash
# Find a way to run the CPU dynamite image inside a SLURM allocation again.
#
# As of 2026-08-06 every task of a plain `singularity exec dynamite.sif python ...` on the shared
# partition dies at startup with:
#
#   OPAL ERROR: Unreachable in file ext3x_client.c at line 112
#   The application appears to have been direct launched using "srun", but OMPI was not built
#   with SLURM's PMI support and therefore cannot execute.
#   *** An error occurred in MPI_Init_thread
#
# Nothing on our side changed: dynamite.sif is the same Apr 29 image, and the May 15 probe
# (job 13138048) ran clean on holy7c24601, one of the very nodes that now fails. The cluster's
# SLURM/PMIx was evidently upgraded past what the image's Open MPI can talk to. Open MPI sees the
# SLURM_* variables in the environment, concludes it was launched by srun, and tries to attach to a
# PMI server it cannot speak to — instead of initialising as a singleton, which is all a
# single-rank job needs.
#
# Each variant below tries to stop that detection. The job is a no-op physics-wise: build a tiny
# L=4 operator and print its dimension. Whichever variant prints OK is the fix to wire into
# submit_jobs.py.
#
# Submit with:
#   sbatch --partition=shared --account=yao_lab --time=15 --mem=2G -c 1 -D $PWD \
#          --output=log/chain/cpumpi_%j.out scripts/cpu_mpi_probe.sh

SIF="$PWD/dynamite.sif"
LIBS="$PWD/python_libs"
SNIP='from dynamite import config; config.L = 4
from dynamite.operators import sigmax
print("OK dim =", sigmax(0).dim)'

echo "NODE=${SLURMD_NODENAME:-unknown}"
echo "SLURM_JOB_ID=${SLURM_JOB_ID:-unset}  SLURM_STEP_ID=${SLURM_STEP_ID:-unset}"
echo "PMI/PMIX vars present:"
env | grep -E '^(PMI|PMIX|SLURM_STEP|SLURM_JOB_ID)' | cut -c1-70 | sed 's/^/    /'

run() {
    echo "================ $1"
    shift
    "$@" 2>&1 | tail -4
    echo "  -> exit ${PIPESTATUS[0]}"
}

export SINGULARITYENV_PYTHONPATH="$LIBS"

# 0. Control: reproduce the failure so the comparison is honest.
run "plain (control, expected to fail)" \
    singularity exec "$SIF" python -c "$SNIP"

# 1. --cleanenv: singularity does not forward the host environment, so OMPI never sees SLURM_*.
#    SINGULARITYENV_* injections still apply, so PYTHONPATH survives.
run "singularity --cleanenv" \
    singularity exec --cleanenv "$SIF" python -c "$SNIP"

# 2. Strip only the variables OMPI keys off, keeping the rest of the environment intact.
run "env -u SLURM_JOB_ID -u SLURM_JOBID -u SLURM_STEP_ID -u SLURM_STEPID" \
    env -u SLURM_JOB_ID -u SLURM_JOBID -u SLURM_STEP_ID -u SLURM_STEPID \
    singularity exec "$SIF" python -c "$SNIP"

# 3. Tell OMPI explicitly to use the singleton startup path.
run "OMPI_MCA_ess=singleton" \
    env SINGULARITYENV_OMPI_MCA_ess=singleton \
    singularity exec "$SIF" python -c "$SNIP"

# 4. Disable OMPI's PMI(x) components outright.
run "OMPI_MCA_pmix=^s1,s2,cray,isolated" \
    env SINGULARITYENV_OMPI_MCA_pmix='^s1,s2,cray,isolated' \
    singularity exec "$SIF" python -c "$SNIP"

echo "================ done"
