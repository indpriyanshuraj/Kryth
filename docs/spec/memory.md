# Memory model

**Status: Provisional.** The direction is settled; the exact rules are not.

## Ownership

- Every value has exactly one owner.
- Assigning, passing or returning a non-copyable value moves it. The previous
  binding becomes invalid, and using it is a compile-time error, not a runtime
  one.
- Copyable types (`Bool`, the integer and float types, `Char`, and any struct
  declared `@copy`) are copied instead of moved.
- A value is dropped when its owner goes out of scope, in reverse declaration
  order. Drop order is specified, not incidental.

## Borrowing

```kryth
fn total(items: &Vector<Int>) -> Int
fn push(items: &mut Vector<Int>, value: Int)
```

- Any number of `&T` borrows may coexist.
- A `&mut T` borrow is exclusive: no other borrow, shared or mutable, may exist
  while it lives.
- A borrow may not outlive the value it borrows.
- Borrow checking is non-lexical: a borrow ends at its last use, not at the end
  of the enclosing block.

## Lifetimes

There is **no lifetime syntax in v1**. See decision record
[0005](../decisions/0005-no-lifetimes-v1.md).

When the compiler cannot infer a relationship, it reports what it could not
prove and suggests a concrete fix: restructure, take a `&T` instead of returning
a reference, or use `Shared<T>`. A user cannot write `<'a>` and cannot silence
the error with an annotation.

This is a deliberate limitation. If real programs show it is wrong, a later
record adds the syntax; it is much harder to remove syntax than to add it.

## Shared ownership

- `Box<T>` — unique heap allocation.
- `Shared<T>` — reference counted, non-atomic, not `Send`.
- `Arc<T>` — reference counted, atomic, `Send` and `Sync` when `T` allows.
- `Weak<T>` — non-owning handle to a `Shared`/`Arc` allocation.

Reference cycles leak. This is documented behaviour, not a bug. Break cycles
with `Weak`.

## Manual management and allocators

Safe code never frees memory by hand. Low-level control is available through
explicit interfaces:

```kryth
@allocator(arena)
struct Parser { .. }
```

- `Allocator` is a trait: `alloc`, `dealloc`, `realloc`.
- Arena and region allocation are library types built on `Allocator`.
- Raw allocation requires `unsafe` and is never exposed by a safe wrapper that
  hides its invariants.
- Every allocating API documents the matching deallocation rule.

## Unsafe

`unsafe` blocks permit: raw pointer dereference, calling `extern` functions,
implementing `unsafe trait`s, and accessing `union` fields.

`unsafe` does not disable the borrow checker, does not allow use-after-free in
safe code, and does not silence type errors. Every `unsafe` block in the
toolchain source carries a `// SAFETY:` comment stating why it is sound.

## Concurrency

- `Send` — safe to transfer to another thread.
- `Sync` — safe to share between threads by reference.
- `Shared<T>` is not `Send`. `Arc<T>` is `Send` when `T: Send + Sync`.
- A mutex guard carries a borrow, so the lock is released with the guard.
- Async tasks follow the same rules; a task is a thread for ownership purposes.

The exact async model is open. Nothing here should be taken as settling it.
