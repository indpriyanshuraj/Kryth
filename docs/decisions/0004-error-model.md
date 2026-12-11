# 0004. Two-channel error model

- **Status:** Accepted
- **Date:** 2026-12-11
- **Deciders:** project owner
- **Supersedes:** —

## Context

`Result`/`Option` with `?` and exception-style `try`/`catch`
are both required by the design brief. Two ways to report failure in one
language is a documented footgun: without a rule, every API grows both, and a
caller cannot tell which to expect.

## Decision

Both channels exist, with disjoint jobs.

- **`Result<T, E>`** — expected failure the caller can act on. Default for
  library and standard-library APIs. `?` propagates it and desugars to a match
  plus return, never to a throw.
- **Exceptions** — structural failure a local caller cannot reasonably handle.
  Not declared in signatures. Never cross an FFI boundary; wrapping a foreign
  call in `try`/`catch` is mandatory.
- **Panics** — a bug in the program (overflow, out-of-bounds, unwrapping `None`).
  Not catchable. Unwinds and runs destructors, then terminates the task.

There is no implicit conversion between the channels.

## Consequences

Positive: the common case (`Result`) stays explicit and cheap;
the rare case has an escape hatch that does not pollute every signature.

Negative: reviewers must police the boundary, because the compiler cannot tell
an expected failure from a structural one. The rule is therefore written into
the review checklist and the specification.

Neutral: unwinding must be implemented identically in VM, AOT and JIT. This is
a real cost, accepted deliberately.

## Alternatives considered

- **`Result` only** (Rust). Cleanest, but rules out the exception
  ergonomics the brief asks for in deep call stacks.
- **Exceptions only** (Java, C#, Python). Rejected: hides failure from
  signatures and makes exhaustive handling impossible.
- **`Result` plus typed throws declared in signatures.** Considered; rejected
  because it makes every signature transitive over the whole call graph.
