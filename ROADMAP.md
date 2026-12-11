# Roadmap

This roadmap states order and scope. It is not a promise of dates, and it is not
a specification — behaviour lives in [`docs/spec/`](docs/spec/index.md) and
[`docs/decisions/`](docs/decisions/index.md).

Legend: `[x]` done, `[~]` in progress, `[ ]` planned, `[-]` deliberately
deferred.

## Guiding constraints

- The bytecode VM must always be able to run a program without LLVM installed.
- Every milestone ships prebuilt `aarch64-linux-android` binaries, so Termux
  users never build the toolchain themselves.
- A feature is not "done" until the specification, the decision record, the
  conformance case and the documentation exist.

## M0 — Foundation

- [x] Language and toolchain repositories, licences, community files
- [x] Specification skeleton and decision records 0001-0007
- [x] Documentation site with CI and Pages deployment
- [x] Conformance suite layout and runner
- [x] Commit, signing and branch conventions

## M1 — Lexer and parser (target: first runnable subset)

- [~] Token set, comments, literals, error recovery
- [ ] Indentation desugaring in the lexer (decision 0001)
- [ ] Expression parser with the documented precedence table
- [ ] Statement and block parsing, optional semicolons (decision 0002)
- [ ] AST with spans; every diagnostic carries a source range
- [ ] `nexil check` reports parse errors, nothing else
- [ ] Conformance cases for lexical and syntax rules

## M2 — Types and semantics

- [ ] Name resolution and module paths
- [ ] Type inference with the documented defaults (decision 0003)
- [ ] Structs, enums, `impl`, traits, generics with bounds
- [ ] Exhaustiveness checking for `match`
- [ ] `Result`/`Option` and `?` (decision 0004)
- [ ] Typed IR shared by every backend

## M3 — Bytecode VM

- [ ] Bytecode format, versioned, with a validator
- [ ] VM executing the M1/M2 subset
- [ ] Panic and exception propagation with unwinding (decision 0004)
- [ ] Deterministic drop order
- [ ] `nexil run` end to end

## M4 — Ownership

- [ ] Move semantics and use-after-move detection
- [ ] Borrow checking, non-lexical
- [ ] No explicit lifetime syntax in v1 (decision 0005)
- [ ] `Box`, `Shared`, `Weak` in the standard library
- [ ] Allocation and custom allocator interfaces

## M5 — Standard library core

- [ ] `std.core`: primitives, `Option`, `Result`, operators, conversions
- [ ] `std.io`: `println`, `read_line`, file handles
- [ ] `std.collections`: `Vector`, `Map`, `Set`, `Deque`
- [ ] `std.string`, `std.fs`, `std.process`, `std.env`
- [ ] `std.test` and the test workflow

## M6 — Developer tooling

- [ ] `nexil fmt` with brace and indentation output (decision 0001)
- [ ] `nexil lint`
- [ ] `nexil test`
- [ ] Language server: diagnostics, hover, completion, definition, references
- [ ] Tree-sitter grammar and syntax highlighting
- [ ] `nexil doctor`

## M7 — Packages

- [ ] `kryth.toml` manifest schema, frozen and versioned
- [ ] `kryth.lock` with integrity hashes
- [ ] `nexil add`, `remove`, `update`, `audit`
- [ ] Offline cache, required for Termux
- [ ] Registry and trust model

## M8 — Native code

- [ ] LLVM backend behind the `llvm` cargo feature (decision 0006)
- [ ] AOT executables for desktop targets
- [ ] `aarch64-linux-android` AOT output for Android and Termux
- [ ] Cross-backend conformance: VM and AOT produce the same observable result

## M9 — JIT and hybrid

- [ ] ORC JIT, optional, capability-detected
- [ ] Runtime dispatch between VM and JIT code
- [ ] Execution annotations honoured with documented precedence
- [ ] Explicit failure when a hard constraint cannot be met; no silent fallback

## M10 — Beyond

- [-] Async and structured concurrency: designed early, shipped late
- [-] Reflection and metaprogramming
- [-] Self-hosting the compiler
- [-] Registry federation and signing

## Non-goals

- Termux-specific syntax or a Termux edition of the language.
- A mandatory tracing garbage collector.
- Class inheritance as the primary abstraction.
- Requiring LLVM for ordinary use.
- Promising performance numbers without published benchmarks.
