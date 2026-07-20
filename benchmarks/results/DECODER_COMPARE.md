# Decoder comparison
All decoders see **identical** syndromes sampled from the same
stim circuit and the same noise model. Per-shot decode time
includes Python overhead; for PyMatching the actual decoder is
written in Rust, so wall time is dominated by the `decode_batch`
round-trip.

## d = 3, p = 0.00100

| decoder | LER | decode time (s) | shots |
|---|---|---|---|
| PyMatching (MWPM, Rust) | 1.0000e-03 | 0.0003 | 2000 |
| UnionFind (Fowler, pure Python) | 2.5500e-02 | 0.0081 | 2000 |
| HandCodedMWPM (ours, networkx) | 1.1233e-01 | 0.0452 | 2000 |

## d = 3, p = 0.00500

| decoder | LER | decode time (s) | shots |
|---|---|---|---|
| PyMatching (MWPM, Rust) | 1.1000e-02 | 0.0005 | 2000 |
| UnionFind (Fowler, pure Python) | 7.0000e-02 | 0.0149 | 2000 |
| HandCodedMWPM (ours, networkx) | 3.1725e-01 | 0.1463 | 2000 |

## d = 5, p = 0.00100

| decoder | LER | decode time (s) | shots |
|---|---|---|---|
| PyMatching (MWPM, Rust) | 0.0000e+00 | 0.0009 | 2000 |
| UnionFind (Fowler, pure Python) | 4.3000e-02 | 0.0169 | 2000 |
| HandCodedMWPM (ours, networkx) | 2.8384e-01 | 0.2074 | 2000 |

## d = 5, p = 0.00500

| decoder | LER | decode time (s) | shots |
|---|---|---|---|
| PyMatching (MWPM, Rust) | 7.5000e-03 | 0.0039 | 2000 |
| UnionFind (Fowler, pure Python) | 1.9900e-01 | 0.0512 | 2000 |
| HandCodedMWPM (ours, networkx) | 4.7622e-01 | 1.2536 | 2000 |

