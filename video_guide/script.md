# Video Guide: Surface Code Decoders from Scratch

Production script for a 25-30 minute YouTube walkthrough of this
repository.  Target audience: quantum-curious software engineers who
already know Python and want to understand what QEC actually *is*.

## Hook (the line that decides whether they stay)

> "For 30 years, the central question in quantum error correction was
> whether adding more qubits to a logical qubit would make errors go
> down or up.  In December 2024, Google's Willow chip was the first
> device to answer that question on real hardware.  In this video
> we're going to reproduce the result from first principles in plain
> Python."

## Outline

| Time      | Section                                          | Asset                    |
|-----------|--------------------------------------------------|--------------------------|
| 0:00–0:45 | Cold open: show the threshold curve              | `threshold_curve.png`    |
| 0:45–2:30 | Who I am, what you'll learn                       | face-cam                 |
| 2:30–5:00 | Why QEC: the error problem and no-cloning         | animated diagram         |
| 5:00–9:00 | Stabilizer formalism: Paulis, commutation        | `stabilizers.py` live    |
| 9:00–13:00| The rotated surface code, drawn and explained     | `surface_code.py` live   |
| 13:00–17:00| MWPM decoder from scratch                        | `decoders/mwpm.py` live  |
| 17:00–22:00| Run the threshold benchmark live                 | terminal + curve emerges |
| 22:00–25:00| Neural decoder teaser                            | `decoders/neural.py`     |
| 25:00–27:00| Closing, repo link, NVIDIA QEC roles              | end card                 |

## Full script

### [0:00–0:45] Cold open

*Show the threshold curve filling the screen.*

> "This single graph is why Google's Willow chip matters.  These three
> lines are the surface code at distance 3, 5, and 7.  For physical
> error rates below the crossover — about 1% — increasing the distance
> *reduces* the logical error rate.  Above the crossover, increasing
> the distance makes things worse.  The crossover is the *threshold*.
> Willow was the first device to operate clearly below it."

### [0:45–2:30] Intro

> "Hi, I'm [name].  I've been doing AI for [N] years, and I'm pivoting
> into quantum error correction.  This repo is my study artifact: it
> reproduces the Willow result from scratch in plain Python and PyTorch.
> By the end of this video you'll understand every line of code, and
> you'll know how to compute the threshold curve yourself."

### [2:30–5:00] Why QEC

> "A physical qubit has noise.  Gates have ~0.1–1% error rates.  After
> 1000 gates, your quantum state is garbage.  Classical error correction
> doesn't apply because of the no-cloning theorem: you can't just copy
> a qubit three times and majority-vote, because measuring disturbs
> the state.  We need a different approach: encode the logical qubit
> across many physical qubits in such a way that errors become
> *detectable* without disturbing the encoded information."

### [5:00–9:00] Stabilizer formalism

*Live-code `src/qec/stabilizers.py`.*

> "The trick is the stabilizer formalism.  Instead of storing the
> state directly, we store it as the simultaneous +1 eigenspace of a
> set of commuting operators — the *stabilizers*.  When an error
> happens, it anticommutes with one of the stabilizers and flips its
> measurement outcome.  We see the error without seeing the state."

### [9:00–13:00] The surface code

*Live-code `src/qec/surface_code.py`, draw the d=3 lattice on screen.*

> "The rotated surface code tiles a 2D grid with alternating X and Z
> 4-body stabilizer plaquettes, with data qubits on the vertices.
> For distance d, we use d² + (d-1)² physical qubits to encode one
> logical qubit, and we can correct any floor((d-1)/2) errors per
> round.  This is the code Google uses on Willow."

### [13:00–17:00] MWPM decoder

*Live-code `src/qec/decoders/mwpm.py`.*

> "Given a syndrome — a set of flipped stabilizers — we want to
> figure out which data qubits flipped.  In the surface code this
> becomes a graph problem: violated detectors are nodes, edge
> weights are the negative log probability of an error chain
> connecting them.  Find the minimum-weight perfect matching and
> you have the most-likely error.  This is the MWPM decoder."

### [17:00–22:00] Live threshold run

*Run `python benchmarks/run_threshold.py` on screen.*

> "Let's see it work.  We're going to sweep physical error rates from
> 0.05% to 3%, at distances 3, 5, and 7, with 8000 shots per point.
> Watch the curves emerge.  See the fan-in below 1%?  That's the
> below-threshold regime.  See the fan-out above 1.5%?  That's
> above-threshold.  The crossover sits at about 1.2% for this noise
> model — close to the textbook ~1%."

### [22:00–25:00] Neural decoder teaser

*Show `src/qec/decoders/neural.py`, run a forward pass.*

> "MWPM is the standard decoder, but it ignores hardware-specific
> noise correlations.  Google's recent work uses graph neural
> networks — a few rounds of message passing on the detector
> graph — to learn a better decoder.  This repo has a starter GNN
> implementation; the architecture is in `QECGNN`.  Training it on
> your device's noise model is the path to beating MWPM in practice."

### [25:00–27:00] Closing

> "If you made it this far, you understand QEC better than most
> 'quantum software' candidates.  The repo is open source at
> github.com/ksjpswaroop/willow-replication — clone it, run the
> benchmark, beat my numbers, send PRs.  If you're applying to
> NVIDIA's QEC team or similar roles, this kind of artifact is
> worth more than any credential.  Thanks for watching."

## Production checklist

- [ ] Screen recording: OBS Studio, 1920x1080, 30 fps
- [ ] Audio: lavalier mic or quiet room + post-processing
- [ ] Edit: DaVinci Resolve (free), trim dead air, add chapters
- [ ] Diagrams: draw.io or Excalidraw exported as PNG
- [ ] Thumbnail: threshold curve + your face + "I REPRODUCED WILLOW"
- [ ] Title (one of):
    - "I Built a Quantum Error Correction Decoder from Scratch"
    - "Surface Code Threshold — The Willow Replication in 30 Minutes"
    - "The Math Behind Google's Willow Quantum Chip"
- [ ] Tags: quantum computing, error correction, surface code, willow,
        qiskit, stim, python, pytorch, decoder
- [ ] Chapters: at every section break above

## Distribution

- [ ] YouTube (primary)
- [ ] LinkedIn (post + 60-second highlight clip)
- [ ] X/Twitter thread (key plots)
- [ ] Reddit r/QuantumComputing, r/programming, r/MachineLearning
- [ ] Hacker News (Show HN) on launch day
