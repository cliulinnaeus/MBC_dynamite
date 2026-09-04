#!/bin/bash
#SBATCH --job-name=cycle_chain_ctl
#SBATCH --partition=shared
#SBATCH --account=yao_lab
#SBATCH --time=3-00:00:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH -D /n/netscratch/yao_lab/Lab/cheliu/MBC_dynamite_gpu
#SBATCH --output=log/chain/cycle_ctl_%j.out
#SBATCH --open-mode=append
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=cheliu@g.harvard.edu
#
# Controller for scripts/cycle_chain.sh. Sits on `shared`: non-preemptible, and
# unlike `yao` it actually has idle capacity (2026-09-04: yao 0 idle of 1344, so
# the controller itself would have queued behind other users). A preempted
# controller would abandon its chain mid-cycle, which is why serial_requeue is
# not used here. Pass the ordered config list via CONFIGS:
#
#   sbatch --export=ALL,CONFIGS="cfg_c2.yaml cfg_c3.yaml ..." \
#       [-J my_chain_name] scripts/cycle_chain_controller.sbatch
#
# One controller per independent chain (e.g. one per epsilon-pilot arm). All
# chain state is re-derived from disk; near walltime the sweep resubmits a
# fresh controller with the same CONFIGS and exits, so chains survive the
# 3-day cap.

echo "=========================================="
echo "Chain controller: $SLURM_JOB_ID on $SLURM_NODELIST"
echo "Start: $(date)"
echo "CONFIGS: $CONFIGS"
echo "=========================================="

mkdir -p log/chain
bash scripts/cycle_chain.sh
rc=$?

echo "=========================================="
echo "End: $(date)  (exit $rc)"
echo "=========================================="
exit $rc
