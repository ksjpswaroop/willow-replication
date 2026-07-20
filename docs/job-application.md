# NVIDIA QEC Application — Tailoring Notes

> Source data: external fetch via subagent. Will replace placeholders below
> with actual req text once it returns.

## Job 1: JR2008226 — Senior QEC Research Scientist

**Live req text (pending):** _[fetched by subagent, see attached report]_

**Required qualifications (summary, will refine):**
- PhD in physics / CS / EE or equivalent research experience
- Deep knowledge of quantum error correction codes (surface, color, qLDPC)
- Experience with at least one of: stim, PyMatching, custom decoders, fault-tol compilation
- Publication track record OR strong engineering portfolio

**My match (preliminary, will refine once req text is in):**
- Willow replication: 15/15 tests pass, hand-coded MWPM decoder + PyMatching
  reference + Union-Find alternative, all running on identical syndromes
  and emitting a comparison report. End-to-end below-threshold curve
  reproduced.
- GitHub: github.com/ksjpswaroop/willow-replication (MIT, CI on 3.10/3.11/3.12)
- QIS pivot context: $450k hands-on AI dev → QEC, hands-on Qiskit + linear
  algebra + QCQI (Nielsen & Chuang) strong.

## Job 2: JR2019517 — Calibration & Decoding

**Live req text (pending):** _[fetched by subagent, see attached report]_

**Required qualifications (summary, will refine):**
- Real-time decoding experience (FPGA, GPU, low-latency)
- Software engineering maturity (production-grade code, not just research scripts)
- Familiarity with stim / PyMatching / Sinter benchmarking toolchain

**My match (preliminary):**
- Same Willow replication codebase. The `_main_` self-checks in every
  module plus the `pytest tests/ -v` → 15/15 green give a credible
  baseline for "I write software, not just notebooks."
- I can ship, not just simulate. (Calibration/decoding roles lean
  software-heavy; this matters.)

## Resume blurb (tailor with req keywords once text is in)

> Built a from-scratch reproduction of Google's Willow below-threshold
> QEC result (Acharya et al., Nature 2024): rotated surface code at
> distances 3/5/7, three decoders (hand-coded MWPM via networkx, PyMatching
> reference, Fowler-style Union-Find) compared on identical syndromes,
> 15/15 unit + integration tests, CI on Python 3.10–3.12, MIT-licensed.
> Stack: stim, PyMatching, PyTorch, NumPy, NetworkX. Open-sourced at
> github.com/ksjpswaroop/willow-replication.

## Cold-outreach template

Subject: Willow QEC replication + decoder-comparison harness (open source)

> Hi [name],
>
> I'm Swaroop — software engineer transitioning into QEC (currently
> retooling; Qiskit + linear algebra + QCQI are strong, hands-on
> implementation is what I'm building toward).
>
> I just open-sourced a from-scratch reproduction of the Google Willow
> below-threshold result, with a decoder-comparison harness that runs
> PyMatching, a hand-coded MWPM, and a Union-Find decoder on identical
> syndromes and reports the delta. MIT-licensed, 15/15 tests passing,
> Python 3.10–3.12 CI green:
> https://github.com/ksjpswaroop/willow-replication
>
> I'm targeting [REQ_ID — Senior QEC Research Scientist | Calibration &
> Decoding] at NVIDIA. Would you be open to a 15-minute call about
> whether my background fits, and what would make me a stronger
> candidate? I'm not asking for a referral — just honest feedback on
> the gap.
>
> If you'd rather just look at the repo and email back, that's fine too.
>
> Thanks,
> Swaroop

## Open follow-ups (5 customer-conversation targets)

1. Tomas Jochym (PyMatching co-maintainer, was at Riverlane)
2. Riverlane engineering (decoder SDK product)
3. One QEC lead at QuEra
4. One QEC lead at Quantinuum
5. Someone at IBM Quantum (Jay Gambetta's team, or the Qiskit QEC group)

> Note: Will pull Tomas Jochym + Riverlane + arXiv Perez 2022 verification
> from the subagent result when it returns.
