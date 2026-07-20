# Contributing

Thanks for your interest. This is a small, opinionated research codebase,
not a framework. Keep contributions small and on-topic.

## What we accept

- **Bug fixes** in the decoders, surface code construction, or Pauli algebra.
- **New decoders** (Union-Find, Belief Propagation + Ordered Statistics
  Decoding, improved GNN) that match the existing `decode_batch(syndromes)
  -> predictions` interface.
- **Benchmark additions** that use the same noise model and reporting format
  as `benchmarks/run_threshold.py`.
- **Documentation fixes** — typos, math errors, unclear explanations.

## What we don't accept

- New build systems, packaging rewrites, or framework migrations.
- Pre-commit hooks, formatter wars, linter config debates.
- Refactors that touch more than 2 files for stylistic reasons.
- Anything that adds a dependency without a concrete, demonstrated need.

## Process

1. **Open an issue first** for anything beyond a typo or trivial fix.
   Describe the motivation, the change, and the verification (a test, a
   benchmark delta, or a worked example).
2. Keep PRs small. One logical change per PR. If you find yourself touching
   more than ~300 lines, split it.
3. All PRs must pass `pytest tests/ -v` on Python 3.10, 3.11, 3.12 (see
   `.github/workflows/tests.yml`).
4. Don't add dependencies to `pyproject.toml` without justification in the
   PR description.

## Code style

- We use `ruff` for formatting (see `[project.optional-dependencies] dev`
  in `pyproject.toml`).
- Type hints on public functions.
- Module-level docstrings describing the *why*, not the *what*.
- No over-abstraction. If a helper is used once, leave it inline.

## License

By contributing, you agree your contributions are licensed under the MIT
License (see `LICENSE`).
