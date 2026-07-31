"""
Probe whether a dynamite CUDA image can actually execute on the current GPU.
===========================================================================

Runs the minimal path that fails when a PETSc build lacks cubins for the
device's compute capability: building a sparse operator matrix on the GPU,
which goes through MatCreate_SeqAIJCUSPARSE -> PetscDeviceInitialize. That is
exactly where cool_cycle2 died on H200 with

    cuda error 209 (cudaErrorNoKernelImageForDevice)
    : no kernel image is available for execution on the device

Prints the GPU name and compute capability, then PROBE_OK or PROBE_FAIL with
the exception. Exit code is 0 on success, 1 on failure, so it can gate a shell
loop over several .sif files.

Usage (inside a GPU allocation):
    singularity exec --nv <image>.sif python scripts/gpu_arch_probe.py
"""

import sys
import traceback

L = 10


def main() -> int:
    try:
        from dynamite import config

        config.initialize(gpu=True)
        config.L = L

        from dynamite.operators import index_sum, sigmax, sigmaz
        from dynamite.states import State

        # Forcing the matrix build is the decisive step: this is what dispatches
        # to cuSPARSE and needs a cubin for the device's architecture.
        H = index_sum(sigmax()) + index_sum(sigmaz(0) * sigmaz(1))
        H.build_mat()
        print(f"build_mat OK, dim={H.dim}")

        # A GPU matvec plus a reduction, to exercise kernels rather than only
        # matrix allocation. State string chars are 'U'/'D' and must be length L.
        psi = State(state="U" * L)
        val = H.expectation(psi)
        print(f"expectation={val!r}")

        # Short evolution — the operation the production runs actually spend
        # their time in.
        psi_t = H.evolve(psi, t=0.1)
        print(f"evolve OK, norm={psi_t.norm():.12f}")

    except Exception:
        traceback.print_exc()
        print("PROBE_FAIL")
        return 1

    print("PROBE_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
