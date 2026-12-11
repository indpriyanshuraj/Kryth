# Termux

Termux is a first-class development environment for Kryth. The goal is that
`pkg install nexil` on a phone gives you a working compiler in under a minute,
without building LLVM.

## How that is possible

Nexil is split by capability ([decision 0006](../decisions/0006-llvm-optional-backend.md)):

- **Core** is pure Rust with no C dependencies. It builds on a phone, and
  prebuilt binaries are published for `aarch64-linux-android`.
- **LLVM** is a separate, optional feature. On Termux it is usually not
  installed, and nothing in the Core profile needs it.

Every release publishes:

| Artifact                          | Contents                       |
| --------------------------------- | ------------------------------ |
| `nexil-<version>-aarch64-linux-android.tar.gz` | `nexil` binary, Core profile |

The same binary is what an Android build machine would use for cross-compilation
tooling; it is not a special build.

## Install

```bash
pkg install rust        # only if you want to build from source
# prebuilt binary, when releases exist:
curl -LO https://github.com/indpriyanshuraj/Nexil/releases/latest/download/nexil-aarch64-linux-android.tar.gz
tar xzf nexil-aarch64-linux-android.tar.gz
install -Dm755 nexil "$PREFIX/bin/nexil"
```

## What works

- `nexil run`, `nexil check`, `nexil fmt`, `nexil lint`, `nexil test` on the VM.
- Offline dependency cache, so a build does not need the network.
- `nexil doctor` reports the Termux environment, the linker it found, and
  whether JIT is available.

## What does not

- **JIT.** Android's executable-memory policy usually blocks it. The runtime
  detects this and reports why; it will not ask you to disable security
  features. Use the VM.
- **AOT without an NDK.** Native compilation needs a linker and a sysroot.
  `pkg install binutils` helps, but a full NDK is a large install on a phone.
  The VM needs neither.

## Language rules do not change

There are no Termux keywords, no Termux-only modules, and no `#[cfg(termux)]` in
Kryth source. Platform differences live in the toolchain and the standard
library, behind capability checks.

## Terminal output

Diagnostics are designed for narrow terminals: no line exceeds the terminal
width where avoidable, severity is marked with a word as well as a colour, and
colour is disabled when output is piped or `NO_COLOR` is set.
