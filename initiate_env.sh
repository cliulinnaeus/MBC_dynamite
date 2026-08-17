#!/bin/bash
# =============================================================================
# Initialize Singularity Environment for NV-P1 Simulations
# =============================================================================
# Run this script ONCE when you start working on the cluster.
# It will:
#   1. Pull and cache the dynamite Docker image via Singularity
#   2. Install required Python packages to a local directory
#
# Usage:
#   bash initiate_env.sh
#
# ALSO run it after a netscratch retention purge. netscratch reaps by access time, so an
# environment that sits untouched while only the data directories are read will be deleted out
# from under a project that is otherwise in daily use. On 2026-08-11 it took dynamite.sif, every
# file under python_libs/ and python_libs_cuda/ (leaving the directory skeletons, so `ls` looked
# fine), and enough of .git to make it not a repository. results/ and final_state/ were untouched.
#
# Two things that recovery is not obvious about:
#   - Tracked source files go too. EDevolution_selectedcluster.py is imported by
#     dynamite_simulation.py at module level, so its loss breaks every job at import, with an
#     error that looks nothing like a missing-file problem. Restore with
#     `git init -b branch-b && git remote add origin <url> && git fetch origin branch-b &&
#      git checkout -f -B branch-b origin/branch-b`, which writes only tracked files and leaves
#     untracked data alone.
#   - The two python_libs trees are NOT interchangeable: CPU container is Python 3.11
#     (cpython-311 ABI tags), CUDA container is 3.10. Each must be installed from its own image.
#
# After running this script, you can submit batch jobs with:
#   python submit_jobs.py sim_configs/batch_config_template.yaml
# =============================================================================

set -e  # Exit on error

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_LIBS="${SCRIPT_DIR}/python_libs"

echo "=========================================="
echo "Initializing Singularity Environment"
echo "=========================================="
echo "Script directory: ${SCRIPT_DIR}"
echo "Python libs directory: ${PYTHON_LIBS}"
echo ""

# Create python_libs directory
echo "Creating python_libs directory..."
mkdir -p "${PYTHON_LIBS}"

# Pull the dynamite Docker image and save as .sif file
SIF_FILE="${SCRIPT_DIR}/dynamite.sif"
echo ""
echo "Pulling dynamite CPU Docker image (this may take a few minutes)..."
singularity pull "${SIF_FILE}" docker://gdmeyer/dynamite

# GPU runs use the shared lab sifs on holystore01 (no local pull needed); submit_jobs.py
# references them directly when hpc.gpu=true, via hpc.cuda_sif.
#
# Build python_libs_cuda against the image production actually runs, which is the -updated one:
# the default dynamite_latest-cuda.sif has no device code for cc9.0 and dies on H100/H200. In
# practice both are Python 3.10.12 so the wheels are interchangeable, but matching the runtime
# image is the property that has to hold, not a coincidence worth relying on.
SIF_FILE_CUDA="/n/holystore01/LABS/yao_lab/Lab/dynamite/sifs/dynamite_latest-cuda-updated.sif"

# Install pyyaml on login node (needed by submit_jobs.py outside container)
echo ""
echo "Installing pyyaml on login node..."
pip install --user pyyaml

# Install Python packages to local directory using the CPU container
echo ""
echo "Installing Python packages (CPU) to ${PYTHON_LIBS}..."
singularity exec --bind /etc/pki:/etc/pki --bind /etc/pki/tls/certs/ca-bundle.crt:/etc/ssl/certs/ca-bundle.crt "${SIF_FILE}" pip install --target="${PYTHON_LIBS}" "numpy<2" pyyaml h5py tqdm

# Install Python packages for CUDA container (Python 3.10, vs CPU's 3.11).
# Built against the shared lab sif so wheels match the runtime image.
PYTHON_LIBS_CUDA="${SCRIPT_DIR}/python_libs_cuda"
echo ""
echo "Installing Python packages (CUDA) to ${PYTHON_LIBS_CUDA}..."
mkdir -p "${PYTHON_LIBS_CUDA}"
singularity exec --bind /etc/pki:/etc/pki --bind /etc/pki/tls/certs/ca-bundle.crt:/etc/ssl/certs/ca-bundle.crt "${SIF_FILE_CUDA}" pip install --target="${PYTHON_LIBS_CUDA}" "numpy<2" pyyaml h5py tqdm

echo ""
echo "=========================================="
echo "Environment initialization complete!"
echo "=========================================="
echo ""
echo ""
echo "You can now submit batch jobs with:"
echo "  python submit_jobs.py sim_configs/batch_config_template.yaml"
echo ""
