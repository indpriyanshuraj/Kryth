# Kryth

Kryth is a general-purpose, statically typed, multi-paradigm programming
language with type inference, ownership-oriented memory safety and native
performance ambitions.

This repository is the **language**: the specification, the decision records,
the conformance suite, the standard library and the examples. The compiler,
runtime, package manager and editor tooling live in a separate repository,
[Nexil](https://github.com/indpriyanshuraj/Nexil).

> **Status: pre-alpha, specification first.** No released compiler exists yet.
> The specification and the decision records in this repository are normative;
> code in `examples/` and `stdlib/` is illustrative until a compiler can check
> it. Do not assume a feature works because it is described here.

## What Kryth is

- **Statically typed, inferred.** Types are checked before execution; annotations
  are required at API boundaries and optional locally.
- **Ownership-based.** Values have owners, moves transfer ownership, borrows are
  checked. No mandatory tracing garbage collector.
- **Multi-paradigm.** Procedural, functional and composition-based styles are
  all first class. Class inheritance is not the abstraction model.
- **Portable.** One language model across the bytecode VM, ahead-of-time native
  compilation, optional JIT and hybrid execution.
- **Termux and Android are real targets**, not an afterthought. Prebuilt
  toolchain binaries ship for `aarch64-linux-android` from the first release.

## A taste

```kryth
import std::io::{println}

struct Player {
    name: String,
    health: Int,
}

impl Player {
    fn take_damage(&mut self, amount: Int) {
        self.health = self.health - amount
    }
}

fn label(score: Int) -> String {
    match score {
        90..=100 => "A",
        75..90   => "B",
        _        => "keep going",
    }
}

fn main() {
    var player = Player { name: "Ada", health: 100 }
    player.take_damage(30)
    println(label(player.health))
}
```

Blocks may be brace-delimited or indentation-delimited; both describe the same
language. See [the specification](docs/spec/index.md).

## Repository map

| Path                | Contents                                                     |
| ------------------- | ------------------------------------------------------------ |
| `docs/spec/`        | Normative language specification                              |
| `docs/decisions/`   | Decision records: every settled question, with trade-offs     |
| `docs/guide/`       | Tutorial and orientation material                             |
| `docs/platform/`    | Per-platform notes, including Termux and Android              |
| `docs/contributing/`| Workflow, commit, signing and style rules                     |
| `tests/conformance/`| Language conformance suite, one directory per case            |
| `stdlib/`           | Standard library sources, written in Kryth                    |
| `examples/`         | Small programs used in documentation                          |
| `tools/`            | Repository scripts: conformance runner, changelog check       |

Start with [`AGENT.md`](AGENT.md) if you are an automated agent, and
[`CONTRIBUTING.md`](CONTRIBUTING.md) if you are a person.

## Documentation

The documentation site is built with VitePress from `docs/`:

```bash
cd docs
npm install
npm run docs:dev      # local preview
npm run docs:build    # static build
```

## Building and testing

This repository has no compiler. What can be checked here:

```bash
python tools/conformance.py --list      # validate the conformance suite layout
python tools/check_changelog.py --self  # sanity-check the changelog format
cd docs && npm ci && npm run docs:build # documentation builds
```

Language conformance runs in [Nexil](https://github.com/indpriyanshuraj/Nexil)
CI, which checks out this repository and runs every case in
`tests/conformance/` against the compiler.

## Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md). Short version: branch from
`develop`, use Conventional Commits, sign off every commit, update the
changelog and the documentation in the same pull request.

## Licence

Apache License 2.0. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

## Code of Conduct

Contributor Covenant 3.0. See [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
