# Kryth specification

This directory is the normative description of the Kryth language. Where a
decision record and a page here disagree, the decision record wins and this page
is the bug.

## Reading order

| Page                        | Covers                                              |
| --------------------------- | --------------------------------------------------- |
| [Lexical](lexical.md)       | Encoding, identifiers, tokens, comments, literals   |
| [Grammar](grammar.md)       | EBNF, blocks, statements, expressions, precedence   |
| [Types](types.md)           | Primitive and composite types, inference, numerics  |
| [Memory](memory.md)         | Ownership, borrows, drop, allocators, concurrency   |
| [Errors](errors.md)         | `Result`, `Option`, `?`, exceptions, panics         |
| [Modules](modules.md)       | Packages, module paths, visibility, imports         |
| [Execution](execution.md)   | VM, AOT, JIT, hybrid, execution annotations         |

## Status

Every page states its own status. The vocabulary is fixed:

- **Settled** — decided in a decision record and unlikely to change without a
  new record.
- **Provisional** — written down so implementations can agree, expected to
  change.
- **Open** — the question is named, the answer is not chosen. Implementations
  must not assume an answer.

A page marked Settled is still not a released feature. Implementation status
lives in [`ROADMAP.md`](https://github.com/indpriyanshuraj/Kryth/blob/main/ROADMAP.md).

## What this specification does not cover

- The toolchain CLI, manifest format, package manager and editor integration.
  Those belong to [Nexil](https://github.com/indpriyanshuraj/Nexil).
- Standard library APIs beyond the prelude. The standard library is specified
  alongside its sources in `stdlib/`.
- Performance characteristics. Only observable behaviour is specified.
