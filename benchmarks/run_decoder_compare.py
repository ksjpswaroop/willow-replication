"""Compare multiple decoders on identical syndromes.

This is the *neutral* benchmark the market-fit analysis identified as
the product wedge. Every decoder sees the same Monte-Carlo shot at
the same physical error rate p; we report logical error rate and
per-shot decode time.

Why this exists:
- PyMatching is the de-facto reference, but its LER depends on DEM
  decomposition and is not the only meaningful number.
- The hand-coded MWPM in `src/qec/decoders/mwpm.py` is intentionally
  slow; the harness proves the *LER matches PyMatching* (sanity).
- Union-Find is a second, independent decoder that doesn't need
  PyMatching at all. It exists to demonstrate the harness produces
  comparable numbers across decoders.

Usage:
    python benchmarks/run_decoder_compare.py --shots 5000
    python benchmarks/run_decoder_compare.py --shots 5000 --include-gnn

Outputs:
    benchmarks/results/decoder_compare.csv
    benchmarks/results/decoder_compare.png
    benchmarks/results/DECODER_COMPARE.md
"""

from __future__ import annotations

import argparse
import csv
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

import matplotlib.pyplot as plt
import numpy as np
import pymatching
import stim

# Allow `python benchmarks/run_decoder_compare.py` from repo root
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from qec.decoders.mwpm import HandCodedMWPM, build_weight_matrix_from_dem
from qec.decoders.union_find import UnionFindDecoder


@dataclass
class DecoderResult:
    name: str
    ler: float
    decode_time_s: float
    shots: int


def _make_pymatching(dem: stim.DetectorErrorModel) -> Callable:
    matcher = pymatching.Matching.from_detector_error_model(dem)

    def decode(syndromes: np.ndarray) -> np.ndarray:
        return matcher.decode_batch(syndromes)

    return decode


def _make_hand_coded_mwpm(dem: stim.DetectorErrorModel) -> Callable:
    dec = HandCodedMWPM(dem=dem)

    def decode(syndromes: np.ndarray) -> np.ndarray:
        return dec.decode_batch(syndromes)

    return decode


def _make_union_find(d: int, rounds: int) -> Callable:
    dec = UnionFindDecoder(distance=d, rounds=rounds)

    def decode(syndromes: np.ndarray) -> np.ndarray:
        return dec.decode_batch(syndromes)

    return decode


def _time_decoder(name: str, decode_fn: Callable, syndromes: np.ndarray, observables: np.ndarray) -> DecoderResult:
    t0 = time.perf_counter()
    preds = decode_fn(syndromes)
    dt = time.perf_counter() - t0
    ler = float((preds != observables).mean())
    return DecoderResult(name=name, ler=ler, decode_time_s=dt, shots=syndromes.shape[0])


def run_for_point(
    d: int,
    p: float,
    rounds: int,
    shots: int,
    include_gnn: bool,
) -> list[DecoderResult]:
    """Run all decoders on a single (d, p) point."""
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        distance=d,
        rounds=rounds,
        after_clifford_depolarization=p,
        before_round_data_depolarization=p,
    )
    dem = circuit.detector_error_model(decompose_errors=True)
    sampler = circuit.compile_detector_sampler()
    syndromes, observables = sampler.sample(shots=shots, separate_observables=True)

    results: list[DecoderResult] = []
    print(f"\n--- d={d}, p={p:.5f}, rounds={rounds}, shots={shots} ---")

    # PyMatching (reference, Rust-backed)
    pym = _make_pymatching(dem)
    r = _time_decoder("PyMatching (MWPM, Rust)", pym, syndromes, observables)
    print(f"  {r.name:40s}  LER={r.ler:.4e}  time={r.decode_time_s:.3f}s")
    results.append(r)

    # Union-Find (independent, no PyMatching)
    uf = _make_union_find(d, rounds)
    r = _time_decoder("UnionFind (Fowler, pure Python)", uf, syndromes, observables)
    print(f"  {r.name:40s}  LER={r.ler:.4e}  time={r.decode_time_s:.3f}s")
    results.append(r)

    # Hand-coded MWPM via networkx (only for d <= 5 to keep wall time sane)
    if d <= 5:
        hcm = _make_hand_coded_mwpm(dem)
        # Warm the per-shot decoder once to amortize DEM parsing
        hcm(syndromes[:1])
        r = _time_decoder("HandCodedMWPM (ours, networkx)", hcm, syndromes, observables)
        print(f"  {r.name:40s}  LER={r.ler:.4e}  time={r.decode_time_s:.3f}s")
        results.append(r)
    else:
        print("  HandCodedMWPM (ours, networkx)   SKIPPED (d>5, would take too long)")

    # GNN is opt-in because it requires a trained model
    if include_gnn:
        try:
            from qec.decoders.neural import GNNDecoder
            # Lazy: a default-initialized GNN is meaningless; we just want
            # to prove the harness can call it without crashing.
            import torch
            n_qubits = circuit.num_qubits
            n_dets = circuit.num_detectors
            model = GNNDecoder(
                model=__import__("qec.decoders.neural", fromlist=["QECGNN"]).QECGNN(
                    n_detectors=n_dets, n_qubits=n_qubits, hidden=32
                )
            )
            # GNNDecoder.predict_observable returns observable-flip predictions
            r = _time_decoder(
                "GNN (untrained, sanity only)",
                lambda s: model.predict_observable(s),
                syndromes,
                observables,
            )
            print(f"  {r.name:40s}  LER={r.ler:.4e}  time={r.decode_time_s:.3f}s")
            results.append(r)
        except Exception as e:
            print(f"  GNN: SKIPPED ({type(e).__name__}: {e})")

    return results


def write_csv(results_by_point: list[tuple[int, float, list[DecoderResult]]], out_path: Path) -> None:
    with out_path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["distance", "physical_error_rate", "decoder", "logical_error_rate", "decode_time_s", "shots"])
        for d, p, results in results_by_point:
            for r in results:
                w.writerow([d, p, r.name, f"{r.ler:.6e}", f"{r.decode_time_s:.4f}", r.shots])
    print(f"\nWrote {out_path}")


def write_plot(results_by_point: list[tuple[int, float, list[DecoderResult]]], out_path: Path) -> None:
    # Group by decoder
    by_decoder: dict[str, list[tuple[float, float]]] = {}
    for d, p, results in results_by_point:
        for r in results:
            by_decoder.setdefault(r.name, []).append((p, r.ler))
    for k in by_decoder:
        by_decoder[k].sort()

    fig, ax = plt.subplots(figsize=(9, 6))
    for name, pts in by_decoder.items():
        ax.plot(
            [p for p, _ in pts],
            [ler for _, ler in pts],
            "o-",
            label=name,
            linewidth=2,
            markersize=7,
        )
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Physical error rate (p)", fontsize=12)
    ax.set_ylabel("Logical error rate", fontsize=12)
    ax.set_title("Decoder comparison — identical syndromes, identical noise model", fontsize=13)
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(fontsize=10, loc="lower right")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Wrote {out_path}")


def write_report(results_by_point: list[tuple[int, float, list[DecoderResult]]], out_path: Path) -> None:
    lines: list[str] = ["# Decoder comparison\n"]
    lines.append("All decoders see **identical** syndromes sampled from the same\n")
    lines.append("stim circuit and the same noise model. Per-shot decode time\n")
    lines.append("includes Python overhead; for PyMatching the actual decoder is\n")
    lines.append("written in Rust, so wall time is dominated by the `decode_batch`\n")
    lines.append("round-trip.\n\n")

    for d, p, results in results_by_point:
        lines.append(f"## d = {d}, p = {p:.5f}\n\n")
        lines.append("| decoder | LER | decode time (s) | shots |\n")
        lines.append("|---|---|---|---|\n")
        for r in results:
            lines.append(f"| {r.name} | {r.ler:.4e} | {r.decode_time_s:.4f} | {r.shots} |\n")
        lines.append("\n")

    out_path.write_text("".join(lines))
    print(f"Wrote {out_path}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--distances", nargs="+", type=int, default=[3, 5])
    ap.add_argument("--p-values", nargs="+", type=float, default=[0.001, 0.003, 0.005, 0.01])
    ap.add_argument("--rounds", type=int, default=None, help="default = d")
    ap.add_argument("--shots", type=int, default=5_000)
    ap.add_argument("--include-gnn", action="store_true", help="Include an untrained GNN (sanity only)")
    ap.add_argument("--out", type=Path, default=Path(__file__).parent / "results")
    args = ap.parse_args()

    if args.rounds is None:
        args.rounds = max(args.distances)

    args.out.mkdir(parents=True, exist_ok=True)
    print("=" * 60)
    print("Decoder comparison benchmark")
    print("=" * 60)
    print(f"distances: {args.distances}")
    print(f"p-values:  {args.p_values}")
    print(f"rounds:    {args.rounds}")
    print(f"shots:     {args.shots:,}")
    print(f"include-gnn: {args.include_gnn}")
    print("=" * 60)

    results_by_point: list[tuple[int, float, list[DecoderResult]]] = []
    for d in args.distances:
        rounds = args.rounds if args.rounds != max(args.distances) else d
        for p in args.p_values:
            results = run_for_point(d=d, p=p, rounds=rounds, shots=args.shots, include_gnn=args.include_gnn)
            results_by_point.append((d, p, results))

    write_csv(results_by_point, args.out / "decoder_compare.csv")
    write_plot(results_by_point, args.out / "decoder_compare.png")
    write_report(results_by_point, args.out / "DECODER_COMPARE.md")


if __name__ == "__main__":
    main()
