#!/bin/bash
# Run scripts/gpu_arch_probe.py under every candidate dynamite CUDA image on
# whatever GPU this allocation received. Used to establish which compute
# capabilities the lab's shared .sif files actually support.
#
# Submit with the GPU selected by constraint, e.g.
#   sbatch --partition=gpu_requeue --constraint=h100 --gres=gpu:1 --time=15 \
#          --mem=4G -c 1 --account=yao_lab -D $PWD \
#          --output=log/chain/archprobe_%j.out scripts/gpu_arch_probe.sh
#
# Reference points measured so far: V100 (cc7.0), A100 (cc8.0) and A40 (cc8.6)
# all run production jobs fine; H200 (cc9.0) fails with cuda error 209.

SIFS=/n/holystore01/LABS/yao_lab/Lab/dynamite/sifs

echo "NODE=${SLURMD_NODENAME:-unknown}"
nvidia-smi --query-gpu=name,compute_cap,driver_version --format=csv,noheader

for s in dynamite_latest-cuda.sif dynamite_latest-cuda-updated.sif dynamite_latest-cuda-new.sif; do
    echo "================ $s"
    singularity exec --nv "$SIFS/$s" python scripts/gpu_arch_probe.py 2>&1 | tail -8
    echo "  -> exit $?"
done
