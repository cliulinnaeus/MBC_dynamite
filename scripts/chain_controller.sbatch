#!/bin/bash
#SBATCH --job-name=cool_chain_ctl
#SBATCH --partition=shared
#SBATCH --account=yao_lab
#SBATCH --time=3-00:00:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH -D /n/netscratch/yao_lab/Lab/cheliu/MBC_dynamite_gpu
#SBATCH --output=log/chain/ctl_%j.out
#SBATCH --open-mode=append
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=cheliu@g.harvard.edu
#
# Controller for the W=10 cooling chain. Sits on `shared` (non-preemptible,
# 3-day limit) and drives the cycles listed in cool_chain.sh's CYCLES default
# (currently 11-15) via scripts/cool_chain.sh, which
# re-derives all state from disk and self-resubmits this job if it nears its
# walltime.

echo "=========================================="
echo "Controller job: $SLURM_JOB_ID on $SLURM_NODELIST"
echo "Start: $(date)"
echo "=========================================="

bash scripts/cool_chain.sh
rc=$?

echo "=========================================="
echo "End: $(date)  (exit $rc)"
echo "=========================================="
exit $rc
