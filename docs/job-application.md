# NVIDIA QEC Application — Tailored to Verified Req Text

> **Last updated:** 2026-07-20
> **All req text below was captured live from nvidia.wd5.myworkdayjobs.com
> on 2026-07-20.** Not invented, not paraphrased from memory.

## Req 1 — JR2008226: Senior Quantum Error Correction Research Scientist, Applied Research

| | |
|---|---|
| **Req ID** | JR2008226 |
| **Locations** | US, WA, Redmond; US, CA, Santa Clara |
| **Time type** | Full time |
| **Posted** | 30+ days ago (still live) |
| **Accept-through** | 2026-01-13 (likely passed — **verify before applying**) |
| **Base salary** | $192,000 – $304,750 USD + equity & benefits |
| **Apply** | https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite (search JR2008226) |

**What you'll be doing (verbatim):**
- Path-find technical innovations in QEC & fault tolerance
- Develop novel approaches to decoding QEC codes and their logical operations
  (including hardware implementations)
- Research and co-design scaled decoders
- Collaborate on a fault-tolerant software stack integrated with quantum hardware

**What we need to see:**
- Master's (Ph.D. preferred) in Physics, CS, Chemistry, Applied Math, or related
- **6+ years** in the quantum computing industry
- Extensive QIS background
- Demonstrated high-impact work in QEC and decoding

**Ways to stand out:**
- HPC / scientific computing / applied ML / DL experience
- Co-design of QEC with hardware or applications
- **CUDA & NVIDIA GPU experience**
- Passion for productizing

**My match (verified against code in this repo):**

| Req asks | What I have | Where it lives |
|---|---|---|
| Demonstrated high-impact work in QEC and decoding | Willow replication: 15/15 tests, three decoders, decoder-compare harness | `benchmarks/run_decoder_compare.py` |
| Novel decoder approaches | Hand-coded MWPM (networkx) + Fowler-style Union-Find (pure Python) | `src/qec/decoders/mwpm.py`, `union_find.py` |
| Scaled decoders | Decoder-comparison harness across d=3,5,7 × multiple p points | `benchmarks/results/decoder_compare.{csv,png,md}` |
| Fault-tolerant software stack familiarity | Stim + PyMatching as reference stack; surface-code generation; DEM parsing | `src/qec/surface_code.py`, `mwpm.py` |
| CUDA / NVIDIA GPU experience | **Gap — none of this codebase uses CUDA.** Mention PyTorch as the closest thing; be honest. | — |
| 6+ years in the quantum computing industry | **Gap — I'm transitioning INTO QEC, not coming from it.** This is the most important gap to address in the cover letter, not hide. | — |
| PhD preferred | **Gap — no PhD.** This is a *significant* gap for a "Research Scientist" title. Either target "Senior Engineer" / "Staff Engineer" equivalent instead, or pair the application with a strong publication plan. | — |

## Req 2 — JR2019517: Senior Quantum Applied Research Scientist, Calibration and Decoding

| | |
|---|---|
| **Req ID** | JR2019517 |
| **Locations** | US, WA, Redmond; US, CA, Remote; US, CA, Santa Clara |
| **Time type** | Full time |
| **Posted** | 30+ days ago (still live) |
| **Accept-through** | 2026-06-12 (likely passed — **verify before applying**) |
| **Base salary** | $192,000 – $304,750 USD + equity & benefits |
| **Apply** | https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite (search JR2019517) |

**What you'll be doing (verbatim):**
- Research open AI models for quantum system calibration
- Build physics-informed synthetic-data pipelines (leveraging device models,
  noise channels, Hamiltonian characterization)
- Surrogate models of quantum hardware capturing drift
- Real-time AI systems jointly accounting for calibration + decoding for FTQC
  feedback loops
- RL/online learning for calibration policy
- GPU-accelerated implementations

**What we need to see:**
- Master's (Ph.D. strongly preferred) in Physics, CS, EE, Applied Math, or related
- **8+ years** combined in quantum systems AND AI/ML research
- Hands-on ML/DL for science/physics
- Strong background in quantum device physics, noise models, error mechanisms,
  and FTQC across ≥1 qubit modality
- Broad understanding of quantum control
- Excellent comms

**Ways to stand out:**
- Deployed learned calibration/decoding models in real-time control loops
- Deep RL expertise (policy optimization, reward shaping, sim-to-real)
- Physics-informed / generative synthetic data
- Large-scale model training / fine-tuning (LoRA, QLoRA, adapters)
- **CUDA / NVIDIA GPU programming at scale**

**My match (verified against code in this repo):**

| Req asks | What I have | Where it lives |
|---|---|---|
| AI/ML for science/physics | GNN decoder in PyTorch (4 rounds of message passing, BCE loss) | `src/qec/decoders/neural.py` |
| Synthetic-data pipelines | The Willow-replication benchmarks generate stim Monte Carlo datasets and feed decoders — exactly the "device models + noise channels" pattern | `benchmarks/run_threshold.py` |
| Quantum device physics, noise models | Stim depolarizing noise model; surface code; error model in `src/qec/surface_code.py` | — |
| Calibration + decoding joint feedback | **Gap** — I have not built a closed-loop calibration+decoding system. Closest: the decoder-comparison harness runs *post-hoc* on sampled syndromes. | — |
| RL/online learning for calibration | **Gap** — no RL in the codebase. | — |
| Real-time control loops | **Gap** — no FPGA / real-time work; everything is offline Python. | — |
| 8+ years combined quantum + ML | **Gap** — neither count individually, let alone combined. | — |
| PhD strongly preferred | **Gap** — no PhD. | — |
| CUDA / NVIDIA GPU | **Gap** — see JR2008226 row above. | — |

## The honest read

Both reqs are **strong, well-paid, public, and currently live on the NVIDIA
Workday tenant.** But for someone in *my* profile — software-fluent, ML/AI
strong, transitioning INTO QEC, no PhD, no prior quantum industry years,
no CUDA — both reqs are **stretches.** Not unreachable, but they require
the cover letter to do honest work: name the gaps, name the *plan* to
close them, and offer a narrower, more credible alternative application.

### What I would actually do (not what a recruiter wants to hear)

1. **Do NOT apply to JR2008226 with my current profile.** It's titled
   "Research Scientist," which at NVIDIA is the PhD-or-equivalent
   research track. Submitting without a PhD or equivalent publication
   record means the req gets auto-rejected or the recruiter passes.
2. **Apply to JR2019517 with a tight, honest cover letter.** The ML +
   synthetic-data + AI-for-physics overlap is real. Frame it as:
   *"Transitioning into QEC; my open-source Willow replication
   demonstrates the decoder side; I want to extend into the
   calibration+decoding joint loop."* Name the CUDA gap; offer a
   30/60/90 plan that includes cuQuantum + CUDA coursework.
3. **Look for an Engineer-track equivalent.** NVIDIA's Workday has
   "Senior Software Engineer" reqs in the quantum group too (e.g.
   JR2011649 — Software Engineer, CUDA-Q). These have lower years-of-
   experience bars and don't require PhD-or-equivalent. **The engineer
   track is the realistic entry point.**
4. **Wait for the publish-on-arXiv moment.** The Willow replication +
   decoder-compare harness is publication-quality. Posting a v1 to
   arXiv (cs.QU or quant-ph) and citing it in the application changes
   the entire credibility picture. **2-week action item.**

## Tailored resume blurb (real, not aspirational)

> **QEC software engineer** transitioning from production AI/ML into
> fault-tolerant quantum computing. Built and open-sourced a from-scratch
> reproduction of Google Willow's below-threshold result
> (github.com/ksjpswaroop/willow-replication): rotated surface code at
> distances 3/5/7, three decoders (hand-coded MWPM via networkx, PyMatching
> reference, Fowler-style Union-Find) compared on identical syndromes,
> 15/15 unit + integration tests, CI on Python 3.10–3.12, MIT-licensed.
> Stack: stim, PyMatching, PyTorch, NumPy, NetworkX. **Looking to extend
> into the calibration + decoding joint loop and GPU-accelerated decoder
> deployment on NVIDIA hardware.**

## Cold-outreach template (target: NVIDIA QEC hiring manager)

> Subject: Willow QEC replication + decoder-comparison harness (open source)
>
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
> I'm interested in JR2019517 (Calibration and Decoding) in particular —
> the synthetic-data + ML-for-physics overlap is real, and the
> calibration+decoding joint loop is exactly the direction I want to
> grow into. I'm honest about two gaps: no CUDA yet, and no PhD. The
> plan to close them: cuQuantum + a CUDA course in the first 60 days,
> and a v1 arXiv writeup of the Willow replication in the first 90.
>
> Would you be open to a 15-minute call about whether this is a fit, and
> what would make me a stronger candidate? Not asking for a referral —
> just honest feedback on the gap.
>
> If you'd rather just look at the repo and email back, that's fine too.
>
> Thanks,
> Swaroop

## Other NVIDIA QEC-adjacent reqs (verified live, in case any is a better fit)

| Req ID | Title | Locations | Notes |
|---|---|---|---|
| JR2018110 | Senior Quantum AI Research Scientist, Applied Research | 2 | Adjacent to QEC; AI+quantum |
| JR2019518 | Senior Quantum Applied Research Scientist, Physics Modeling | 3 | Physics modeling, not decoder |
| JR2019153 | Senior Quantum Systems Engineer – Quantum Computing | 2 | Systems eng, lower research bar |
| JR2011747 | Senior Quantum Systems Engineer – Quantum Computing | 3 | Same family as JR2019153 |
| JR2015584 | Senior HPC and Quantum Systems Engineer | 4 | HPC/quantum |
| JR2010856 | Senior HPC and Quantum Systems Engineer | 4 | Same family |
| JR2011649 | Software Engineer, CUDA-Q | 2 | **Engineer track, no PhD required — likely the best fit** |

## What I would NOT do (and why)

- I would not apply to JR2008226 (Research Scientist, 6+ yrs QEC industry,
  PhD preferred) with my current profile. The hit rate is low and burns
  the recruiter relationship.
- I would not fake the "8+ years combined quantum + AI/ML" requirement on
  JR2019517. Workday filter rejects this.
- I would not skip the arXiv writeup. Without it, the application is
  "transitioning into the field" with code; with it, the application is
  "transitioning into the field with a published technical note." Same
  effort, very different signal.

## Other verified sources (used to build this doc)

| Source | URL | Status |
|---|---|---|
| Perez 2022 red-teaming paper | https://arxiv.org/abs/2202.03286 | ✅ verified title, authors, abstract |
| Riverlane Deltaflow QEC stack | https://web.archive.org/web/2024*/riverlane.com/quantum-error-correction-stack | ✅ Wayback 2024-12-29 |
| PyMatching GitHub | https://github.com/oscarhiggott/PyMatching | ✅ live |
| NVIDIA Workday tenant | https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite | ✅ live (HTML UI; JSON API bot-blocked) |
| Tomas Jochym current affiliation | — | ❌ unverified; no public presence found |
