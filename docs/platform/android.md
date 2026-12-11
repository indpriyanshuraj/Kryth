# Android

Android is a supported **build target**, not a development environment. You
develop on a desktop or in Termux and produce an `aarch64-linux-android` binary
or library.

## What Android is not

Android is not the same target as Termux, even though both are `aarch64` on the
same kernel:

| | Android app | Termux |
| --- | --- | --- |
| libc | Bionic | Bionic |
| Filesystem | app sandbox | `$PREFIX` (`/data/data/com.termux/files/usr`) |
| Linker conventions | platform linker | Termux `$PREFIX` toolchain |
| Executables | packaged in APK | run from `$PREFIX/bin` |

A binary that runs in one will not necessarily run in the other. Nexil validates
the target rather than assuming.

## Producing a binary

```bash
nexil build --mode=aot --target=aarch64-linux-android
```

The toolchain needs the Android NDK when it links. `nexil doctor` reports
whether an NDK is present and which one it found.

## JIT on Android

Android restricts executable memory in ways that frequently make JIT
unavailable. The runtime detects this and reports the specific reason. It does
not suggest disabling platform security, and VM execution remains fully
supported.

## Native libraries

Calling into platform APIs uses the same FFI as any other C ABI target. Struct
layout at the boundary must be declared with `@repr(c)`; the default layout is
not stable and is not FFI-safe.
