# The toolchain

Kryth is the language. **Nexil** is everything that makes it usable, and it
lives in [its own repository](https://github.com/indpriyanshuraj/Nexil).

## Why the split

A language specification is a stable, long-lived document set that a second
implementation could target. A compiler is a fast-moving codebase with its own
dependencies and release cadence. Keeping them apart means toolchain churn does
not create noise in the language's history, and the conformance suite becomes
the actual contract between them.
See [decision 0007](../decisions/0007-repo-split.md).

## What Nexil owns

| Area            | Commands                                     |
| --------------- | -------------------------------------------- |
| Project         | `nexil new`, `nexil init`                    |
| Execution       | `nexil run`, `nexil check`, `nexil test`     |
| Build           | `nexil build`, `nexil clean`                 |
| Packages        | `nexil add`, `nexil remove`, `nexil update`, `nexil audit` |
| Tooling         | `nexil fmt`, `nexil lint`, `nexil lsp`       |
| Inspection      | `nexil inspect --ast`, `--ir`, `--llvm-ir`, `--asm`, `--jit` |
| Profiling       | `nexil profile run`                          |
| Environment     | `nexil doctor`, `nexil version`              |

## Capability profiles

Nexil is distributed in profiles, not editions. The language is identical in
all of them.

- **Core** — CLI, frontend, type checker, bytecode compiler, VM, formatter,
  diagnostics. Pure Rust, no LLVM.
- **LLVM** — Core plus native ahead-of-time compilation.
- **Full** — LLVM plus optional JIT, profiling and advanced inspection.

You can add capabilities later without reinstalling a different product.

## Execution modes

| Mode     | Needs LLVM | Use it for                                  |
| -------- | ---------- | ------------------------------------------- |
| `vm`     | no         | development, portability, Termux, CI        |
| `aot`    | yes        | shipping a native executable                |
| `jit`    | yes        | long-running workloads, when the OS allows  |
| `hybrid` | yes        | mixed programs, per function or module      |

The VM is never a second-class path. It is the reference implementation of the
language's observable behaviour.
