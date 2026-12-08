#!/bin/bash
#SBATCH --job-name=multisweep_ctl
#SBATCH --partition=shared
#SBATCH --account=yao_lab
#SBATCH --time=3-00:00:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH -D /n/netscratch/yao_lab/Lab/cheliu/MBC_dynamite
#SBATCH --output=log/chain/multisweepctl_%j.out
#SBATCH --open-mode=append
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=cheliu@g.harvard.edu
#
# Controller for scripts/multi_chunk_sweep.sh. Sits on `shared` (non-preemptible, 3-day limit).
#
# Launch from the CPU clone:
#   sbatch --export=ALL,LIST=sim_configs/probe_scan/probes.txt,K=13 scripts/multi_chunk_sweep_controller.sbatch
LIST=${LIST:?set LIST=<config-list.txt> when submitting this controller}
echo "=========================================="
echo "Controller job: $SLURM_JOB_ID on $SLURM_NODELIST"
echo "List: $LIST  K=${K:-13}"
echo "Start: $(date)"
echo "=========================================="
bash scripts/multi_chunk_sweep.sh "$LIST"
rc=$?
echo "=========================================="
echo "End: $(date)  (exit $rc)"
echo "=========================================="
exit $rc
