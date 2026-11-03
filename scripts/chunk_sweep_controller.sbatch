#!/bin/bash
#SBATCH --job-name=chunk_sweep_ctl
#SBATCH --partition=shared
#SBATCH --account=yao_lab
#SBATCH --time=3-00:00:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH -D /n/netscratch/yao_lab/Lab/cheliu/MBC_dynamite_gpu
#SBATCH --output=log/chain/chunkctl_%j.out
#SBATCH --open-mode=append
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=cheliu@g.harvard.edu
#
# Controller for a chunked sweep. Sits on `shared` (non-preemptible, 3-day
# limit -- serial_requeue would get preempted) and drives
# scripts/chunk_sweep.sh, which re-derives all state from disk and
# self-resubmits this job when it nears its walltime.
#
# Launch with the config passed through the environment:
#   sbatch --export=ALL,CFG=sim_configs/chunk_cpu_L17_150r_500i_W10.yaml \
#       scripts/chunk_sweep_controller.sbatch
# From the CPU clone, override the -D below on the command line:
#   sbatch -D /n/netscratch/yao_lab/Lab/cheliu/MBC_dynamite --export=ALL,CFG=<cfg> \
#       scripts/chunk_sweep_controller.sbatch

CFG=${CFG:?set CFG=<config.yaml> when submitting this controller}

echo "=========================================="
echo "Controller job: $SLURM_JOB_ID on $SLURM_NODELIST"
echo "Config: $CFG"
echo "Start: $(date)"
echo "=========================================="

bash scripts/chunk_sweep.sh "$CFG"
rc=$?

echo "=========================================="
echo "End: $(date)  (exit $rc)"
echo "=========================================="
exit $rc
