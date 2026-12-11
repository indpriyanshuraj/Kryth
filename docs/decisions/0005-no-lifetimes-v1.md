# 0005. No lifetime syntax in v1

- **Status:** Accepted
- **Date:** 2026-12-11
- **Deciders:** project owner
- **Supersedes:** —

## Context

The memory model is ownership and borrowing with inferred
lifetimes. Rust's explicit lifetime annotations (`<'a>`, `&'a T`) are the most
complained-about part of that language, and they directly contradict the goal of
being readable without ceremony.

## Decision

Version 1 has no lifetime syntax at all. Lifetimes are
inferred, non-lexically. When inference fails, the compiler reports what it
could not prove and offers a concrete fix: restructure the code, return an owned
value instead of a reference, or use `Shared<T>`.

A user cannot write a lifetime annotation, and therefore cannot silence a borrow
error with one.

## Consequences

Positive: a large reduction in surface syntax and in the
steepest part of the learning curve. Errors become actionable instead of
declarative.

Negative: some programs that Rust accepts with an annotation will be rejected
here. The workaround is `Shared<T>` or a restructure, which may cost an
allocation.

Risk: this may prove wrong. The mitigation is that adding syntax later is
cheap, while removing it is not. The decision is revisited when real programs
exist to test it against.

## Alternatives considered

- **Full Rust-style lifetimes.** Rejected for v1 as above.
- **Lifetimes in signatures only**, inferred in bodies. Considered; deferred,
  because it still puts a new kind of parameter in every API.
- **Garbage collection instead of borrows.** Rejected by the design brief.
