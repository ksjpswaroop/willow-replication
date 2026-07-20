# Security Policy

## Supported versions

| Version | Supported |
|---|---|
| 0.1.x (current) | ✅ |
| < 0.1.0 | ❌ |

## Reporting a vulnerability

This repository is **research code**, not production infrastructure. It
generates synthetic data, runs decoders on a local machine, and emits plots.
There is no network service, no user input from untrusted sources, and no
credential handling in this codebase.

That said, if you find a security issue (e.g. a dependency vulnerability in
`stim`, `pymatching`, `torch`, or `networkx`), please open a public GitHub
issue or email **ksjpswaroop@gmail.com**. We will respond within 7 days.

Please do **not** file a private security advisory — there is no on-call
rotation behind this repo and a public issue is the most reliable way to
reach the maintainer.
