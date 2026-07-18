"""Reproduce the below-threshold curve from Google Willow (Dec 2024).

For a rotated surface code at physical error rate p, compute the logical
error rate (LER) per round for distances d = 3, 5, 7.  The crossover
where increasing d stops helping and starts hurting is the *threshold*.

Above threshold:    d=3 < d=5 < d=7  (curves fan OUT, more qubits worse)
Below threshold:    d=3 > d=5 > d=7  (curves fan IN,  more qubits better)

The "below threshold" regime is the one the field chased for 30 years.
Willow was the first convincing demonstration on a real device.

Outputs:
    benchmarks/results/threshold_data.csv
    benchmarks/results/threshold_curve.png
    benchmarks/results/RESULTS.md
"""

from __future__ import annotations

import argparse
import csv
import time
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pymatching
import stim


def ler_for(d: int, p: float, rounds: int, shots: int) -> float:
    """Logical error rate at (d, p) using PyMatching reference decoder."""
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        distance=d,
        rounds=rounds,
        after_clifford_depolarization=p,
        before_round_data_depolarization=p,
    )
    dem = circuit.detector_error_model(decompose_errors=True)
    matcher = pymatching.Matching.from_detector_error_model(dem)
    sampler = circuit.compile_detector_sampler()
    syndromes, obs = sampler.sample(shots=shots, separate_observables=True)
    preds = matcher.decode_batch(syndromes)
    return float((preds != obs).mean())


def ler_per_round(ler: float, rounds: int) -> float:
    """Convert total LER over `rounds` rounds into per-round LER.

    Assuming rounds are independent (valid for low p),  LER_total = 1 - (1-LER_round)^rounds
    """
    if ler <= 0:
        return 0.0
    return 1.0 - (1.0 - ler) ** (1.0 / rounds)


def run(
    p_values: list[float],
    distances: list[int],
    rounds: int,
    shots: int,
    out_dir: Path,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict] = []

    for d in distances:
        for p in p_values:
            t0 = time.perf_counter()
            ler = ler_for(d, p, rounds, shots)
            ler_round = ler_per_round(ler, rounds)
            dt = time.perf_counter() - t0
            print(f"  d={d:2d}  p={p:.5f}  LER={ler:.4e}  LER/round={ler_round:.4e}  ({dt:.1f}s)")
            rows.append(
                {
                    "distance": d,
                    "physical_error_rate": p,
                    "ler_total": ler,
                    "ler_per_round": ler_round,
                    "shots": shots,
                    "rounds": rounds,
                }
            )

    # Write CSV
    csv_path = out_dir / "threshold_data.csv"
    with csv_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"\nWrote {csv_path}")

    # Plot LER/round vs p (log-log)
    fig, ax = plt.subplots(figsize=(9, 6))
    for d in distances:
        pts = sorted(
            (r["physical_error_rate"], r["ler_per_round"]) for r in rows if r["distance"] == d
        )
        ax.plot(
            [p for p, _ in pts],
            [ler for _, ler in pts],
            "o-",
            label=f"d = {d}",
            linewidth=2,
            markersize=8,
        )
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Physical error rate (p)", fontsize=12)
    ax.set_ylabel("Logical error rate per round", fontsize=12)
    ax.set_title(
        "Surface Code Threshold — Replication of\n"
        "Google Willow result (Acharya et al., Nature, Dec 2024)",
        fontsize=13,
    )
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(fontsize=11)
    # Shade the "below threshold" region
    ax.axvspan(1e-4, 7e-3, alpha=0.08, color="green", label="below threshold region")
    fig.tight_layout()
    png_path = out_dir / "threshold_curve.png"
    fig.savefig(png_path, dpi=150)
    plt.close(fig)
    print(f"Wrote {png_path}")

    # Estimate threshold from crossing of d=3 and d=5 curves
    if 3 in distances and 5 in distances:
        ler3 = {r["physical_error_rate"]: r["ler_per_round"] for r in rows if r["distance"] == 3}
        ler5 = {r["physical_error_rate"]: r["ler_per_round"] for r in rows if r["distance"] == 5}
        common = sorted(set(ler3) & set(ler5))
        diffs = [ler3[p] - ler5[p] for p in common]
        if diffs and (max(diffs) > 0 > min(diffs)):
            # Linear interpolation between the two p-values where the sign changes
            for i in range(len(diffs) - 1):
                if diffs[i] > 0 > diffs[i + 1]:
                    p_lo, p_hi = common[i], common[i + 1]
                    frac = diffs[i] / (diffs[i] - diffs[i + 1])
                    p_thresh = p_lo + frac * (p_hi - p_lo)
                    threshold_pct = p_thresh * 100
                    break
            else:
                p_thresh = None
                threshold_pct = None
        else:
            p_thresh = None
            threshold_pct = None
    else:
        p_thresh = None
        threshold_pct = None

    # Write RESULTS.md
    results_md = out_dir / "RESULTS.md"
    with results_md.open("w") as f:
        f.write("# Threshold benchmark results\n\n")
        f.write(f"- Distances: {distances}\n")
        f.write(f"- Rounds per shot: {rounds}\n")
        f.write(f"- Shots per (d, p) point: {shots:,}\n")
        f.write(f"- Decoder: PyMatching (MWPM, reference)\n")
        f.write(
            f"- Estimated threshold (d=3 vs d=5 crossover): "
            f"{threshold_pct:.2f}%\n" if threshold_pct else
            "- Estimated threshold: could not be located in the sampled p range.\n"
        )
        f.write("- See `threshold_curve.png` for the plot.\n\n")
        f.write("## Raw data\n\n")
        f.write("| d | p | LER total | LER / round |\n")
        f.write("|---|---|-----------|-------------|\n")
        for r in rows:
            f.write(
                f"| {r['distance']} | {r['physical_error_rate']:.5f} | "
                f"{r['ler_total']:.4e} | {r['ler_per_round']:.4e} |\n"
            )
    print(f"Wrote {results_md}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--p-values",
        nargs="+",
        type=float,
        default=[0.0005, 0.001, 0.002, 0.003, 0.005, 0.007, 0.01, 0.015, 0.02],
    )
    ap.add_argument("--distances", nargs="+", type=int, default=[3, 5, 7])
    ap.add_argument("--rounds", type=int, default=None, help="default = d")
    ap.add_argument("--shots", type=int, default=10_000)
    ap.add_argument("--out", type=Path, default=Path(__file__).parent / "results")
    args = ap.parse_args()

    if args.rounds is None:
        # Default: rounds = max distance (Google Willow used rounds = d for d in {3,5,7})
        args.rounds = max(args.distances)

    print("=" * 60)
    print("Willow Replication — Surface Code Threshold Benchmark")
    print("=" * 60)
    print(f"p values:    {args.p_values}")
    print(f"distances:   {args.distances}")
    print(f"rounds:      {args.rounds}")
    print(f"shots:       {args.shots:,}")
    print(f"out dir:     {args.out}")
    print("=" * 60)
    run(args.p_values, args.distances, args.rounds, args.shots, args.out)


if __name__ == "__main__":
    main()
