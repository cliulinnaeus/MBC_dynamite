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

# GPU runs use the shared lab sif (no local pull needed):
#   /n/holystore01/LABS/yao_lab/Lab/dynamite/sifs/dynamite_latest-cuda.sif
# This is referenced directly by submit_jobs.py when hpc.gpu=true.
SIF_FILE_CUDA="/n/holystore01/LABS/yao_lab/Lab/dynamite/sifs/dynamite_latest-cuda.sif"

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
