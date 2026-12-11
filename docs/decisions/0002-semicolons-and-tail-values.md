# 0002. Optional semicolons and tail values

- **Status:** Accepted
- **Date:** 2026-12-11
- **Deciders:** project owner
- **Supersedes:** —

## Context

Blocks are expression-oriented: the last expression in a
block is its value. Semicolons were proposed as optional. Those two decisions
interact badly if semicolons are given a meaning.

In Rust, `;` is what turns an expression into a statement that discards its
value. If semicolons are optional, that meaning cannot exist: the same program
would mean different things depending on a character nobody is required to
write.

## Decision

Semicolons are accepted and are **semantically inert**. They
exist for people who like typing them and for tools that emit them; they change
nothing.

Tail value rules:

- The tail expression of a block is the block's value.
- A declaration, an assignment, or a statement whose expression is `Unit` in
  tail position makes the block `Unit`.
- To discard a value, bind it to `_`. There is no other discard syntax.
- A statement ends at a newline, subject to the continuation rules in the
  specification.

## Consequences

Positive: no invisible semantic difference between
`{ f() }` and `{ f(); }`, which is a persistent source of confusion in
semicolon-significant languages. Formatting cannot change behaviour.

Negative: you cannot suppress a value by appending a character; `let _ = expr`
is the idiom. Slightly more verbose in a rare case.

Neutral: the formatter omits semicolons by default and preserves them only if a
file already uses them consistently.

## Alternatives considered

- **Rust semantics** (`;` discards the value). Rejected: incompatible with
  optional semicolons, which is the stated preference.
- **Required semicolons.** Rejected: contradicts the readability goal.
- **Forbidden semicolons.** Tempting, but it makes pasted code and generated
  code fail for no benefit.
