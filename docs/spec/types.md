# Types

**Status: Provisional.** Widths are settled by decision record
[0003](../decisions/0003-integer-widths.md); inference details are provisional.

## Primitive types

| Type              | Meaning                          | Width    |
| ----------------- | -------------------------------- | -------- |
| `Int8` `Int16` `Int32` `Int64` | signed integer       | 8-64 bit |
| `UInt8` `UInt16` `UInt32` `UInt64` | unsigned integer  | 8-64 bit |
| `Int`             | signed integer, **always 64-bit** | 64 bit  |
| `UInt`            | unsigned integer, **always 64-bit** | 64 bit |
| `IntPtr` `UIntPtr`| pointer-sized integer            | target   |
| `Float32` `Float64` | IEEE-754 binary32 / binary64   | 32/64    |
| `Bool`            | `true` or `false`                | 1 byte   |
| `Char`            | one Unicode scalar value         | 32 bit   |
| `String`          | owned, growable UTF-8 string     | library  |
| `Unit`            | the type of `()`                 | zero     |

`Int` and `UInt` are fixed 64-bit on every target. They are not pointer-sized;
use `IntPtr`/`UIntPtr` when the width must follow the pointer, and a fixed width
when it must not. This is the single most important portability decision in the
type system and it is deliberate.

## Integer width families (planned, not settled)

`Int8` to `Int64` and `UInt8` to `UInt64` are the canonical spellings. A future
alias family, `Int<N>` and `UInt<N>`, is planned once the language has
compile-time integer generics; it is recorded in the roadmap and is **not** part
of the language yet.

When it arrives it must be a pure alias: `Int<32>` and `Int32` name the same
type, with the same layout, the same overflow behaviour and the same ABI. An
alias family that acquired its own semantics would be a second integer system,
which is exactly what decision 0003 avoids.

`IntPtr` and `UIntPtr` are unrelated to the family: they follow the pointer
width, and are the only types that do.

## Composite types

Language-level: `Option<T>`, `Result<T, E>`, tuples `(A, B)`, arrays
`Array<T, N>`, function types `fn(A) -> B`, references `&T` and `&mut T`.

Library-level: `Vector<T>`, `Map<K, V>`, `Set<T>`, `Deque<T>`, `Slice<T>`,
`Box<T>`, `Shared<T>`, `Weak<T>`.

`Option` and `Result` are in the prelude because `?` and pattern matching are
language features. Everything else is imported.

## Inference

- Local bindings infer their type from the initialiser.
- Function parameters and return types are always explicit. There is no
  inference across an API boundary.
- A literal without context takes its default: `Int` for integers, `Float64`
  for floats, `String` for strings.
- Inference is deterministic and local: the same expression infers the same type
  regardless of what is inferred later in the file.

## Numerics

- **No implicit lossy conversions.** `Int` to `Float64` is lossy above 2^53 and
  is therefore explicit: `value as Float64`.
- Widening that cannot lose information (`Int32` to `Int64`) is still written
  explicitly. The rule is uniform, which makes review mechanical.
- Overflow is **checked by default**: `+`, `-`, `*` panic on overflow in every
  execution mode. Wrapping and saturating behaviour is available only through
  named operations: `a.wrapping_add(b)`, `a.saturating_add(b)`.
- Integer division by zero panics. `checked_div` returns `Option`.
- Shift amounts at or beyond the bit width panic; `wrapping_shl` exists for the
  other case.

## Casts

`as` is the only cast syntax and it is always explicit:

```kryth
let small: UInt8 = 200
let wide = small as Int32          // widening
let narrow = wide as UInt8         // truncating, allowed, explicit
```

A cast between unrelated types (a struct to an integer, a pointer to a `String`)
does not exist. Use a conversion function.

## Generics

```kryth
fn first<T>(items: Vector<T>) -> Option<T>

fn render<T: Display>(value: T) -> String
```

Bounds name traits. Generic code is checked at the definition site against the
bounds, and at the call site against the arguments. Monomorphisation is the
implementation strategy; compile-time resource limits are a diagnostic, not a
crash.
