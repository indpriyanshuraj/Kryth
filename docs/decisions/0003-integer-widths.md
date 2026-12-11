# 0003. Integer widths: `Int` is always 64-bit

- **Status:** Accepted
- **Date:** 2026-12-11
- **Deciders:** project owner
- **Supersedes:** —

## Context

The primitive set includes `Int` and `UInt` alongside fixed
width types. The brief left open whether those are pointer-sized (as in C, Go
and Rust's `isize`) or fixed.

Pointer-sized defaults are how C acquired its worst portability bugs: a value
that fits on one machine silently truncates on another, and the language cannot
warn because the width was never written down.

## Decision

`Int` is 64-bit signed and `UInt` is 64-bit unsigned on every
target. Neither follows the pointer width.

Pointer-sized arithmetic is available as `IntPtr` and `UIntPtr`, and must be
chosen deliberately. Fixed widths are always available and are the recommended
type for anything that is serialised, hashed, sent over a network, or stored on
disk.

Conversions are explicit: no implicit widening or narrowing, even when it cannot
lose information.

## Consequences

Positive: identical behaviour on 32-bit and 64-bit
targets; serialised formats are stable; a whole class of "works on my machine"
bugs cannot happen.

Negative: `Int` is 8 bytes on 32-bit targets, so a struct full of `Int` is larger
than the same struct in C on those targets. Use fixed-width or pointer-sized
types where layout matters.

Neutral: the formatter does not rewrite widths; the linter may suggest a fixed
width in an FFI context.

## Alternatives considered

- **Pointer-sized `Int`** (Rust, Go, Swift). Rejected for the portability
  reason above.
- **`Int` as `Int32`** (Java, C#). Rejected: 64-bit is the useful default today.
- **No `Int` at all**, only fixed widths. Considered seriously; rejected because
  it makes ordinary code noisy and pushes beginners to pick a width at random.
