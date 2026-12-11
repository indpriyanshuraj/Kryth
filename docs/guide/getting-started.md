# Getting started

There is no released compiler yet, so this page describes what will happen once
`nexil` is installable, and what you can do today.

## Today

You can read, review and contribute to the specification:

```bash
git clone https://github.com/indpriyanshuraj/Kryth
cd Kryth
python tools/conformance.py --list
cd docs && npm install && npm run docs:dev
```

You can run the conformance suite against any Kryth implementation:

```bash
python tools/conformance.py --run /path/to/nexil
```

## Once Nexil is installable

```bash
nexil new hello
cd hello
nexil run
```

`nexil new` creates a project with a manifest, a source root and a `main`:

```text
hello/
├── kryth.toml
└── src/
    └── main.kryth
```

```kryth
import std::io::{println}

fn main() {
    println("hello")
}
```

## Running without a native toolchain

```bash
nexil run --mode=vm main.kryth
```

The VM needs no LLVM. On Termux and on machines without a C toolchain this is
the default path, and it is not a degraded mode: it is a supported execution
engine.

## Next

- [Project layout](project-layout.md)
- [The toolchain](toolchain.md)
- [Termux](../platform/termux.md)
