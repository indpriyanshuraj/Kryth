# 0007. Separate repositories for language and toolchain

- **Status:** Accepted
- **Date:** 2026-12-11
- **Deciders:** project owner
- **Supersedes:** —

## Context

The language and the toolchain change at different speeds.
The specification, decision records and conformance suite are stable, long-lived
artefacts that other implementations could target. The compiler is a Rust
codebase with its own release cadence, dependencies and CI.

## Decision

Two repositories.

- **Kryth** — specification, decision records, conformance suite, standard
  library sources, examples, documentation site.
- **Nexil** — compiler, runtime, CLI, package manager, formatter, linter,
  language server, release engineering.

The boundary is enforced by the conformance suite: Nexil's CI checks out Kryth
and runs `tests/conformance/` against the compiler. A behaviour that is not in
the suite is not part of the contract.

## Consequences

Positive: the language repository stays readable and
implementable by anyone, including a future second implementation. Toolchain
churn does not create noise in the specification history.

Negative: two repositories to keep in sync, and cross-repository CI needs a
token.

Neutral: the standard library lives in Kryth because it is written in Kryth and
is part of the language's contract, not part of the compiler.

## Alternatives considered

- **One monorepo.** Simpler CI, but mixes a normative document set with a
  fast-moving Rust codebase and makes the specification harder to read.
- **Three repositories** (adding a separate stdlib repository). Rejected: the
  standard library is part of the language contract and would drift.
