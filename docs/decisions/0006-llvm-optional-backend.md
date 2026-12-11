# 0006. LLVM is an optional backend

- **Status:** Accepted
- **Date:** 2026-12-11
- **Deciders:** project owner
- **Supersedes:** —

## Context

LLVM is the intended native backend. It is also a very large
C++ dependency that is difficult to build on Android and Termux, and impossible
to build quickly on a phone.

If the toolchain requires LLVM to run a program, the Termux experience collapses
to "compile LLVM first", which is the outcome the design brief explicitly rules
out.

## Decision

The toolchain is split by cargo feature.

- **Core** — lexer, parser, type checker, IR, bytecode compiler, VM, formatter,
  diagnostics. Pure Rust, no C dependencies, builds on a phone.
- **LLVM** — `--features llvm`, adds AOT compilation and LLVM optimisation.
- **Full** — LLVM plus ORC JIT, profiling and advanced inspection.

The VM is a first-class execution mode, not a stopgap. A program that runs on
the VM must never require LLVM to be installed.

## Consequences

Positive: `cargo build` on Termux works and stays fast;
release artifacts can be produced per capability profile; a broken LLVM build
does not block language work.

Negative: two build configurations to test, and a feature that is present in one
and absent in the other must fail with a clear diagnostic rather than a linker
error.

Neutral: the IR must not assume LLVM types. It is defined independently, which
is required anyway for VM and JIT parity.

## Alternatives considered

- **LLVM always required.** Rejected: kills the Termux goal.
- **A second native backend** (Cranelift, QBE) to avoid LLVM. Considered for
  speed of iteration; not chosen for v1, but the IR keeps the door open.
