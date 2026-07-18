"""Visualize a surface-code syndrome as a 2D heatmap.

Saves a PNG to figures/syndrome_heatmap.png showing the detector
flips across a single noisy round, which is what a decoder sees as
input.  Useful for understanding what a MWPM/GNN decoder is
actually trying to interpret.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import stim


def render_syndrome(d: int, p: float, shots: int, out_path: Path) -> None:
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        distance=d,
        rounds=d,
        after_clifford_depolarization=p,
        before_round_data_depolarization=p,
    )
    sampler = circuit.compile_detector_sampler()
    syndromes, _ = sampler.sample(shots=shots, separate_observables=True)

    # Average over shots to show expected detector-flip density per detector index
    avg = syndromes.mean(axis=0)
    n_dets = len(avg)
    rounds = n_dets // (d * d - 1)
    avg_per_round = avg.reshape(rounds, -1).mean(axis=0)
    # The (d^2 - 1) detectors per round split as d(d-1)/2 X-type + d(d-1)/2 Z-type
    # in stim's rotated surface code layout.
    half = d * (d - 1) // 2

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    # X-stabilizers (first half) and Z-stabilizers (second half)
    axes[0].bar(range(half), avg_per_round[:half], color="firebrick")
    axes[0].set_title(f"X-stabilizer average flip rate (d={d})")
    axes[0].set_xlabel("Detector index")
    axes[0].set_ylabel("Flip rate")
    axes[0].set_ylim(0, max(avg.max() * 1.1, 1e-9))
    axes[0].grid(True, alpha=0.3)
    axes[1].bar(range(half), avg_per_round[half:half * 2], color="steelblue")
    axes[1].set_title(f"Z-stabilizer average flip rate (d={d})")
    axes[1].set_xlabel("Detector index")
    axes[1].set_ylabel("Flip rate")
    axes[1].set_ylim(0, max(avg.max() * 1.1, 1e-9))
    axes[1].grid(True, alpha=0.3)
    fig.suptitle(f"d={d}, p={p}, {shots:,} shots — average detector flip rate")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Wrote {out_path}")


def render_single_shot(d: int, p: float, shot_idx: int, out_path: Path) -> None:
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        distance=d,
        rounds=d,
        after_clifford_depolarization=p,
        before_round_data_depolarization=p,
    )
    sampler = circuit.compile_detector_sampler()
    syndromes, obs = sampler.sample(shots=shot_idx + 1, separate_observables=True)
    s = syndromes[shot_idx]
    n_per_round = d * d - 1
    rounds = len(s) // n_per_round
    s_grid = s.reshape(rounds, -1)

    fig, ax = plt.subplots(figsize=(10, 6))
    im = ax.imshow(s_grid, cmap="binary", aspect="auto")
    ax.set_xlabel("Detector index (mod rounds)")
    ax.set_ylabel("Round")
    ax.set_title(
        f"d={d}, p={p}, shot {shot_idx}, observable flip = {obs[shot_idx]}\n"
        "Detector syndrome across rounds (1 = stabilizer flipped)"
    )
    plt.colorbar(im, ax=ax, label="Detector value")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Wrote {out_path}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--d", type=int, default=5)
    ap.add_argument("--p", type=float, default=0.005)
    ap.add_argument("--shots", type=int, default=5_000)
    ap.add_argument("--out", type=Path, default=Path("figures"))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    render_syndrome(args.d, args.p, args.shots, args.out / "syndrome_heatmap_avg.png")
    render_single_shot(args.d, args.p, 0, args.out / "syndrome_heatmap_single.png")


if __name__ == "__main__":
    main()
