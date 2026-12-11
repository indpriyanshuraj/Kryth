# Modules, packages and visibility

**Status: Provisional.**

## Packages

A package is a directory with a `kryth.toml` manifest. The manifest declares the
package name, which becomes the root of every module path in that package.

```toml
[package]
name = "app"
version = "0.1.0"
edition = "2026"
kind = "binary"          # binary | library
```

## Module paths

Module paths are derived from the source layout. There is no `mod` declaration
duplicating the directory name.

```text
app/
├── kryth.toml
├── src/
│   ├── main.kryth            entry module of a binary package
│   ├── lib.kryth             root of a library package
│   ├── math/
│   │   ├── mod.kryth         app::math
│   │   ├── arithmetic.kryth  app::math::arithmetic
│   │   └── geometry.kryth    app::math::geometry
│   └── network/
│       ├── mod.kryth         app::network
│       └── client.kryth      app::network::client
```

- `src/main.kryth` is the executable entry module and is not importable.
- `src/lib.kryth` is the public root of a library package.
- `mod.kryth` marks a directory as a module and may re-export.
- Any other file is a module named after the file.

## Imports

`::` is the only separator in the language: it joins module segments, selects an
associated item, and introduces an import list. There is no dotted form — an
earlier draft of the examples used `std.io`, which the grammar never allowed.

```kryth
import std::io::{println, read_line}
import std::collections::Vector
import app::math as math
```

- Imports are explicit. The prelude contains only primitive types, `Option`,
  `Result`, `Unit`, and the core operator traits.
- `println` is **not** in the prelude. I/O is imported.
- A wildcard import is allowed and the linter may warn when it creates
  ambiguity.
- An unused import is a warning.

## Visibility

- Private by default.
- `pub` — visible to any package.
- `pub(pkg)` — visible inside the declaring package only.
- Re-export with `pub import`.

A public item may not expose a private type in its signature. That is an error,
not a warning.

## Cycles

- Runtime initialisation cycles between modules are **prohibited**.
- Type-only cycles are permitted: a struct may refer to a type declared in a
  module that refers back, as long as no initialisation depends on the cycle.
- Global initialisers must be constant expressions. There is no arbitrary code
  at module load, so initialisation order cannot affect behaviour.

## Entry point

`fn main()` is recognised automatically in a binary package. Accepted forms:

```kryth
fn main() { }
fn main() -> Int { 0 }          // exit code
fn main() -> Result<Unit, E> { Ok(()) }
```

Command-line arguments come from `std.env::args()`, not from the signature.
Async entry points are not supported in v1.
