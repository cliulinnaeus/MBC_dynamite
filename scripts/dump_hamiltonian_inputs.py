"""Dump the Hamiltonian inputs of a config's realizations to disk.

This repo writes no couplings into its result ``.h5`` files, so nothing in the
output identifies *which* Hamiltonian produced a trajectory. When a second,
independently written code is asked to reproduce the same realizations, that
gap makes a genuine physics disagreement indistinguishable from the two codes
having built different Hamiltonians. This script closes it.

For each realization seed it runs the **real** build path
(``BatchSimulation.build_single``) and reads the arrays back out through the
public accessors, so what is dumped is exactly what ``build_H`` received —
positions in metres, ``Jzz``/``Jpm`` **after** the SI -> MHz scaling, the
onsite-disorder array, and the box size. It also records the numpy / Python /
BLAS provenance of the dumping process, because ``MakeInteractionMatrices``
computes distances with a BLAS-backed ``npl.norm`` whose last ULPs move between
builds: "same seed" is only "same Hamiltonian" within one numpy build.

Two formats are written per realization, both full precision:
``r{seed}.npz`` (binary, for diffing) and ``r{seed}.txt`` (``%.17g``, for
reading and for codes that would rather not parse npz).

Must run inside the dynamite container (it imports dynamite via
``dynamite_simulation``), and therefore under SLURM, never on a login node:

    sbatch -p test -t 10 --mem 4G -o log/<dir>/dump_%j.out --wrap \\
      "singularity exec dynamite.sif python scripts/dump_hamiltonian_inputs.py \\
       sim_configs/<config>.yaml --out-dir hamiltonian_dumps/<name>"
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import sys

import numpy as np
import yaml

# Import from the repo root regardless of where this is invoked from.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments.

    Returns
    -------
    argparse.Namespace
        Parsed arguments with ``config``, ``out_dir``, ``seeds`` and
        ``init_state_seed`` attributes.
    """
    parser = argparse.ArgumentParser(
        description="Dump positions / Jzz / Jpm / omegas / box_size for a config"
    )
    parser.add_argument("config", type=str, help="Path to the YAML config")
    parser.add_argument(
        "--out-dir",
        type=str,
        required=True,
        help="Directory to write the dump into (created if absent)",
    )
    parser.add_argument(
        "--seeds",
        type=int,
        nargs="*",
        default=None,
        help=(
            "Realization seeds to dump. Default: all of them, i.e. "
            "point_seed .. point_seed + n_realizations - 1."
        ),
    )
    parser.add_argument(
        "--init-state-seed",
        type=int,
        default=None,
        help=(
            "Init-state seed handed to build_single. Irrelevant to the dumped "
            "arrays (they depend on the realization seed only) but build_single "
            "needs one. Default: sampling.init_state_seed."
        ),
    )
    return parser.parse_args()


def environment_provenance() -> dict:
    """Collect the numpy / Python / BLAS identity of this process.

    Returns
    -------
    dict
        Version strings plus, when numpy exposes it, the BLAS and LAPACK build
        dependencies. Two codes agreeing on the seed but not on these can still
        disagree in the last ULPs of ``Jzz``.
    """
    build: dict = {}
    try:
        cfg = np.__config__.show(mode="dicts")
        deps = cfg.get("Build Dependencies", {})
        build = {"blas": deps.get("blas", {}), "lapack": deps.get("lapack", {})}
    except Exception as exc:  # numpy < 1.25 has no dict mode
        build = {"unavailable": repr(exc)}

    return {
        "numpy": np.__version__,
        "python": sys.version,
        "python_version": list(sys.version_info[:3]),
        "platform": platform.platform(),
        "build_dependencies": build,
    }


def _write_text(path: str, arrays: dict[str, np.ndarray], header: dict) -> None:
    """Write the arrays as ``%.17g`` plain text with a provenance header.

    Parameters
    ----------
    path : str
        Destination file.
    arrays : dict[str, np.ndarray]
        Name -> array. Scalars, 1-D and 2-D arrays are all handled.
    header : dict
        Provenance dict, emitted as ``#``-prefixed JSON lines at the top.
    """
    with open(path, "w") as fh:
        for line in json.dumps(header, indent=1, default=str).splitlines():
            fh.write(f"# {line}\n")
        for name, arr in arrays.items():
            arr = np.asarray(arr)
            fh.write(f"\n# --- {name} shape={arr.shape} dtype={arr.dtype} ---\n")
            flat = np.atleast_1d(arr).reshape(arr.shape if arr.ndim else (1,))
            if flat.ndim <= 1:
                for v in flat:
                    fh.write(f"{v!r}\n")
            else:
                for row in flat.reshape(-1, flat.shape[-1]):
                    fh.write(" ".join(f"{v!r}" for v in row) + "\n")


def main() -> int:
    """Dump every requested realization's Hamiltonian inputs.

    Returns
    -------
    int
        Process exit code (always 0; failures raise).
    """
    args = parse_args()

    with open(args.config) as fh:
        config = yaml.safe_load(fh)

    sampling = config.get("sampling", {})
    point_seed = sampling["point_seed"]
    n_realizations = sampling["n_realizations"]
    seeds = args.seeds or list(range(point_seed, point_seed + n_realizations))
    init_state_seed = args.init_state_seed or sampling["init_state_seed"]

    # Imported here, not at module import time: this pulls in dynamite, which
    # only exists inside the container.
    from dynamite_simulation import BatchSimulation

    provenance = environment_provenance()
    print(json.dumps(provenance, indent=1, default=str))

    os.makedirs(args.out_dir, exist_ok=True)

    for seed in seeds:
        sim = BatchSimulation()
        # NV_state / use_saved_state deliberately forced to the fresh-build path:
        # the dumped arrays are a function of the realization seed alone, and a
        # fresh build needs no saved state to exist on disk.
        sim.build_single(
            config,
            realization_seed=seed,
            init_state_seed=init_state_seed,
            use_shell=config.get("hpc", {}).get("use_shell", False),
            NV_state=config.get("simulation", {}).get("NV_state", "-X"),
            use_saved_state=False,
        )

        Jpm, Jzz = sim.get_interaction_matrices()
        arrays = {
            "points": sim.get_points(),
            "Jzz": Jzz,
            "Jpm": Jpm,
            "box_size": np.asarray(sim._box_size),
        }
        omegas = sim.get_onsite_disorders()
        if omegas is not None:
            arrays["omegas"] = omegas

        header = dict(provenance)
        header.update(
            {
                "config": os.path.abspath(args.config),
                "realization_seed": seed,
                "L": int(arrays["points"].shape[0]),
                "units": {
                    "points": "metres",
                    "box_size": "metres",
                    "Jzz": "MHz (after the SI -> MHz 1e-6 scaling, as build_H received it)",
                    "Jpm": "MHz (after the SI -> MHz 1e-6 scaling, as build_H received it)",
                    "omegas": "MHz",
                },
                "index_convention": "index 0 is the NV; 1..L-1 are the P1s. omegas is length L-1, aligned to sites 1..L-1.",
            }
        )

        npz_path = os.path.join(args.out_dir, f"r{seed}.npz")
        txt_path = os.path.join(args.out_dir, f"r{seed}.txt")
        np.savez(npz_path, **arrays)
        _write_text(txt_path, arrays, header)
        with open(os.path.join(args.out_dir, f"r{seed}.json"), "w") as fh:
            json.dump(header, fh, indent=1, default=str)

        print(f"dumped r{seed}: {npz_path}, {txt_path}")

    print(f"done: {len(seeds)} realization(s) -> {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
