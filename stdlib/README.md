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
├── string/       text and Unicode helpers
├── fs/           filesystem
├── process/      process and environment
├── time/         time and date
├── net/          networking
├── sync/         concurrency primitives
└── test/         test declarations and assertions
```

## Rules

- Only `core` is in the automatic prelude. Everything else is imported.
- A standard-library type that cannot be implemented on a target must report a
  capability diagnostic, not a link error.
- Standard-library sources are specified in `docs/spec/` and tested by the
  conformance suite like any other Kryth code.
- No standard-library API is added to support a single platform. Platform
  behaviour goes behind a capability check.
