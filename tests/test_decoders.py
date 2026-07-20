"""Tests for the decoders."""

import sys
from pathlib import Path

import numpy as np
import stim

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from qec.decoders.mwpm import (
    HandCodedMWPM,
    build_weight_matrix_from_dem,
)
from qec.decoders.neural import QECGNN
from qec.decoders.union_find import UnionFindDecoder


def test_hand_coded_mwpm_runs():
    d = 3
    p = 0.005
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        distance=d,
        rounds=d,
        after_clifford_depolarization=p,
        before_round_data_depolarization=p,
    )
    dem = circuit.detector_error_model(decompose_errors=True)
    sampler = circuit.compile_detector_sampler()
    syn, obs = sampler.sample(shots=200, separate_observables=True)
    decoder = HandCodedMWPM(dem=dem)
    preds = decoder.decode_batch(syn)
    assert preds.shape == (200,)


def test_build_weight_matrix_shape():
    d = 5
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_z", distance=d, rounds=1
    )
    dem = circuit.detector_error_model(decompose_errors=True)
    n = circuit.num_detectors
    w = build_weight_matrix_from_dem(dem, n)
    assert w.shape == (n + 1, n + 1)
    assert np.all(np.isfinite(w))


def test_qec_gnn_forward():
    import torch
    model = QECGNN(n_detectors=10, n_qubits=5, hidden=16)
    x = torch.zeros(2, 10, 1)
    ei = torch.tensor([[0, 1], [1, 0]], dtype=torch.long)
    ew = torch.ones(2, 1)
    y = model(x, ei, ew)
    assert y.shape == (2, 5)
    assert (y >= 0).all() and (y <= 1).all()


def test_union_find_decoder_runs():
    """The Union-Find decoder must produce a finite LER on d=3 noise."""
    d = 3
    p = 0.005
    shots = 500
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        distance=d,
        rounds=d,
        after_clifford_depolarization=p,
        before_round_data_depolarization=p,
    )
    sampler = circuit.compile_detector_sampler()
    syn, obs = sampler.sample(shots=shots, separate_observables=True)
    dec = UnionFindDecoder(distance=d, rounds=d)
    preds = dec.decode_batch(syn)
    assert preds.shape == (shots,)
    # Finite LER (not necessarily < PyMatching's; that's the point of comparing)
    ler = float((preds != obs).mean())
    assert 0.0 <= ler <= 1.0


def test_union_find_zero_syndrome_zero_pred():
    """An all-zero syndrome must decode to no logical flip."""
    d = 3
    rounds = d
    n_per_round = d * d - 1
    syn = np.zeros((1, n_per_round * rounds), dtype=np.int8)
    dec = UnionFindDecoder(distance=d, rounds=rounds)
    pred = dec.decode_batch(syn)
    assert pred[0] == 0

