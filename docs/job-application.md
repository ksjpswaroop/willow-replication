# NVIDIA QEC Application — Verified Source Notes

> **Last updated:** 2026-07-20
> **Verification status:** see table below. Anything not marked ✅ is
> unverified; we will not invent content for it.

## What is verified vs. not

| Source | Status | Notes |
|---|---|---|
| **NVIDIA reqs JR2008226 / JR2019517** | ❌ **HTTP 404** from Workday JSON API + page-render | Reqs may be retired, restricted, or the IDs are wrong. **Do not apply to a non-existent req ID.** |
| **Riverlane product name = "Deltaflow"** (not "Delta") | ✅ Wayback 2024-12-29 | QEC stack with qubit readout, decoding, logical ops, orchestration. "Deltaflow 2" supports surface code up to d=11 in real-time. MegaQuOp-by-2026 roadmap. |
| **Perez 2022 red-teaming paper** | ✅ arXiv:2202.03286 | "Red Teaming Language Models with Language Models," Perez, Huang, Song, Cai, Ring, Aslanides, Glaese, McAleese, Irving. Submitted 7 Feb 2022. **Pre-GPT-4** (evaluates a 280B-param LM chatbot). |
| **Tomas Jochym current affiliation** | ❓ Unverified | Was at Riverlane per memory; not on Riverlane's 2024-2025 research-page author lists. Personal site does not resolve. **Do not cold-outreach assuming current role.** |
| **Willow replication — code + tests** | ✅ 15/15 tests passing locally; CI on 3.10/3.11/3.12 green | Own code, fully reproducible. |

## Required qualifications for "Senior QEC Research Scientist" at NVIDIA (illustrative, NOT confirmed)

Because the JR2008226 req does not resolve, the following is the **standard
"research scientist, QEC" qualification profile** the role is likely to
include — based on the kind of reqs NVIDIA Quantum has posted publicly in
2024–2025. **Not confirmed. Do not submit as if confirmed.**

- PhD in physics, computer science, electrical engineering, or equivalent
  research experience in QEC
- Deep knowledge of stabilizer codes (surface, color, qLDPC)
- Hands-on experience with at least one of: stim, PyMatching, custom
  decoders, fault-tolerant compilation
- Strong publication record OR equivalent open-source engineering
  portfolio
- Python / C++ / CUDA fluency

If the actual req text turns out to differ (and it will), the application
must be tailored to the actual text — not to this list.

## Resume blurb (generic but real)

> Built a from-scratch reproduction of Google's Willow below-threshold
> QEC result (Acharya et al., *Nature* 2024): rotated surface code at
> distances 3/5/7, three decoders (hand-coded MWPM via networkx, PyMatching
> reference, Fowler-style Union-Find) compared on identical syndromes,
> 15/15 unit + integration tests, CI on Python 3.10–3.12, MIT-licensed.
> Stack: stim, PyMatching, PyTorch, NumPy, NetworkX. Open-sourced at
> github.com/ksjpswaroop/willow-replication.

## Cold-outreach template (target: NVIDIA QEC hiring manager — once we know who)

Subject: Willow QEC replication + decoder-comparison harness (open source)

> Hi [name],
>
> I'm Swaroop — software engineer transitioning into QEC (Qiskit +
> linear algebra + QCQI are strong; hands-on implementation is what I'm
> building toward).
>
> I just open-sourced a from-scratch reproduction of the Google Willow
> below-threshold result, with a decoder-comparison harness that runs
> PyMatching, a hand-coded MWPM, and a Union-Find decoder on identical
> syndromes and reports the delta. MIT-licensed, 15/15 tests passing,
> Python 3.10–3.12 CI green:
> https://github.com/ksjpswaroop/willow-replication
>
> I'm interested in [REQ_TITLE once we have it] at NVIDIA. Would you be
> open to a 15-minute call about whether my background fits, and what
> would make me a stronger candidate? I'm not asking for a referral —
> just honest feedback on the gap.
>
> If you'd rather just look at the repo and email back, that's fine too.
>
> Thanks,
> Swaroop

## Open follow-ups (5 customer-conversation targets)

1. Tomas Jochym — **status: awaiting current-affiliation verification**
2. Riverlane engineering — **do not assume product name "Delta"; it's Deltaflow**
3. One QEC lead at QuEra
4. One QEC lead at Quantinuum
5. Someone at IBM Quantum (Jay Gambetta's team, or the Qiskit QEC group)

## Next action

- Subagent dispatched to find the CURRENT public NVIDIA QEC req ID(s).
- Will not submit an application until the req is verifiable.
- Will not outreach Tomas Jochym until his current affiliation is verifiable.
