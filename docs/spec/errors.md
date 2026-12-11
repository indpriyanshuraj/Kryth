# Errors, exceptions and panics

**Status: Provisional.** The two-channel split is settled by decision record
[0004](../decisions/0004-error-model.md); the unwinding details are not.

Kryth has two ways to report failure. They have different jobs. Using the wrong
one for a condition is a design bug, and reviewers are expected to say so.

## `Result` — expected failure

```kryth
fn read_config(path: String) -> Result<String, IoError>
```

Use `Result` when the caller can reasonably do something about the failure:
a file that may not exist, a parse that may reject input, a network call that
may time out. This is the default for anything in the standard library.

```kryth
fn start() -> Result<Unit, IoError> {
    let config = read_config("config.txt")?
    println(config)
    Ok(())
}
```

`?` returns early with the error when the value is `Err`, and unwraps to the
success value otherwise. It desugars to a `match` plus `return` — never to a
throw. It works on `Result` and on `Option` (where the function must return
`Option`).

## Exceptions — unexpected, structural failure

```kryth
try {
    perform_operation()
} catch error {
    println(error)
}
```

Use exceptions for failures that a local caller cannot reasonably handle and
that should not appear in every signature: a broken runtime invariant, an
out-of-memory condition from a library that cannot return a `Result`, a
violated precondition detected deep in a call stack.

Rules:

1. A function that throws does not declare it. This is the cost of the second
   channel, and it is why it is restricted to structural failure.
2. An exception crossing an FFI boundary is a hard error at compile time. Wrap
   the call in `try`/`catch` before crossing.
3. Destructors run during unwinding. A destructor that throws during an unwind
   aborts the process.
4. `?` never throws. A `Result` and an exception are not interchangeable, and
   there is no implicit conversion between them.

## Panics

A panic is a bug in the program, not a recoverable condition: index out of
bounds, integer overflow, unwrapping `None`, division by zero.

- Panics are not catchable. `try`/`catch` does not catch a panic.
- A panic unwinds and runs destructors, then terminates the current task or
  process.
- `abort()` terminates immediately without unwinding, for cases where running
  destructors would be unsafe.

## What this costs

Two channels mean every API must pick one, and a reader must know which. The
rule of thumb, which belongs in review checklists:

> If the caller can fix it, it is a `Result`. If the caller cannot, and it must
> cross layers, it is an exception. If it means the program is wrong, it is a
> panic.

## Cross-backend requirement

Exception propagation, unwinding, destructor execution and the resulting stack
trace must behave identically in the VM, AOT, JIT and hybrid modes. This is a
runtime and ABI requirement, not a backend detail, and it is tested by
conformance cases that assert on drop order during an unwind.
