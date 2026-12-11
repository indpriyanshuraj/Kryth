# Standard library

The Kryth standard library is written in Kryth. It lives here, in the language
repository, because it is part of the language's contract rather than part of
the compiler.

## Status

Nothing here is implemented. The compiler does not exist yet. This file records
the intended shape so that the specification and the toolchain agree on names.

## Layout (provisional)

```text
stdlib/
├── core/         primitives, Option, Result, operators, conversions (prelude)
├── io/           println, read_line, file handles
├── collections/  Vector, Map, Set, Deque
├── string/       grapheme iteration, normalisation, case folding, collation
├── format/       template formatting, and parsing text into typed values
├── regex/        regular expressions
├── random/       seeded pseudo-random generation
├── fs/           filesystem
├── process/      process and environment
├── time/         time and date
├── net/          networking
├── sync/         concurrency primitives
└── test/         test declarations and assertions
```

## Prelude policy

Only `core` is automatic, and only the part of it the language itself needs:
primitive types, `Option`, `Result`, `Unit`, and the operator traits. Everything
else is imported, including `std.io`. A program that prints imports `std.io`; a
program that formats imports `std.format`.

The test for whether a name belongs in the prelude: does the parser or the type
checker need it to describe an ordinary program? If not, it is imported.

## Where text lives

`Char` is a language primitive and carries its own classification
(`is_alphabetic`, `is_digit`). There is no `std.char` module of free functions
repeating those methods.

`std.string` holds what a single scalar cannot answer: grapheme-cluster
iteration, normalisation, case folding, collation, search, split and trim. A
function that already exists as a method on `String` is not added again as a free
function in the module.

## Rules

- A standard-library type that cannot be implemented on a target must report a
  capability diagnostic, not a link error.
- Standard-library sources are specified in `docs/spec/` and tested by the
  conformance suite like any other Kryth code.
- No standard-library API is added to support a single platform. Platform
  behaviour goes behind a capability check.
- **Unicode is a requirement.** Devanagari conjuncts, ZWJ emoji sequences and
  regional-indicator flags are conformance cases, not follow-up work.
- **Errors are typed.** A function that can fail returns `Result` or `Option`;
  parsing never panics on user input.
- **Allocation is documented.** A function that allocates says so, and takes an
  allocator where a caller could reasonably want a different one.
- **Backends agree.** VM, AOT and JIT produce the same result for the same input.
- **Platforms are honest.** No module assumes a desktop filesystem, a writable
  home directory or a full timezone database. Where targets differ, the
  difference is documented and reported by `nexil doctor`.
- A change to the layout, the prelude policy or these rules updates
  `ROADMAP.md`, `docs/spec/` and the conformance suite in the same pull request.
