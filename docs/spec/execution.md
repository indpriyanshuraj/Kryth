# Execution modes

**Status: Provisional.** The architecture is settled; the ABI details are open.

Kryth has one frontend and one typed IR. Everything after the IR is a backend
choice.

```text
Kryth source
    -> lexer, parser          (one implementation)
    -> AST, name resolution   (one implementation)
    -> type checker           (one implementation)
    -> typed IR               (one implementation)
         |-> bytecode -> VM
         |-> LLVM IR  -> AOT executable
         |              -> ORC JIT, at runtime
         `-> hybrid dispatcher over VM and native code
```

No backend may have its own parser or its own type rules. If a feature cannot be
expressed in the shared IR, the IR is wrong.

## VM

- The baseline. Always available, requires no LLVM.
- Runs versioned bytecode (`.kbc`); the format is validated before execution.
- Semantics are the reference: a conformance case that passes on the VM and
  fails on AOT is an AOT bug.

## AOT

- LLVM backend, behind the `llvm` cargo feature of the toolchain.
- Produces native executables and libraries for desktop targets and for
  `aarch64-linux-android` (Android and Termux).
- A Linux glibc binary is not a Termux binary. Different libc, different linker,
  different packaging.

## JIT

- Optional, capability-detected, never required.
- Built on LLVM ORC.
- On Android, executable memory may be restricted by platform policy. The
  runtime detects this and reports why JIT is unavailable; it does not suggest
  weakening device security.

## Hybrid

- VM and native code coexist in one program.
- Requires a stable internal calling convention, stable function identities,
  dispatch trampolines, and defined rules for exceptions and drop across the
  boundary.
- Deferred to a late milestone, but the IR is designed for it from the start.

## Execution annotations

```kryth
@execution(.auto)
fn compiler_selects() { }

@execution(.vm)
fn must_run_in_vm() { }

@execution(.jit, fallback = .vm)
fn jit_if_possible() { }
```

Precedence, highest first:

1. An explicit source annotation.
2. Project configuration in `kryth.toml`.
3. User configuration.
4. Toolchain default.

A hard constraint is never silently overridden. If a requested mode is
unavailable and no fallback is declared, compilation fails with a diagnostic
naming the constraint and the reason. Silent substitution is a bug.

## Cross-backend guarantees

For the same program and the same inputs, every mode produces the same
observable behaviour: output, exit code, panic message, drop order, exception
payload. Platform differences are documented explicitly in
`docs/platform/`.
