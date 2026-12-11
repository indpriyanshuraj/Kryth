# Linux, macOS and Windows

These are the primary development targets.

## Support level

| Target                        | VM  | AOT | JIT |
| ----------------------------- | --- | --- | --- |
| `x86_64-unknown-linux-gnu`    | yes | yes | yes |
| `aarch64-unknown-linux-gnu`   | yes | yes | yes |
| `x86_64-unknown-linux-musl`   | yes | yes | yes |
| `aarch64-unknown-linux-musl`  | yes | yes | yes |
| `x86_64-apple-darwin`         | yes | yes | yes |
| `aarch64-apple-darwin`        | yes | yes | yes |
| `x86_64-pc-windows-msvc`      | yes | yes | yes |

"yes" means a release artifact is produced and a smoke test runs in CI. It does
not yet mean a support commitment: the project is pre-alpha.

## Native compilation needs a linker

AOT compilation produces object files and links them. On Linux and macOS a system
C toolchain is expected. On Windows, the MSVC build tools are expected.

The VM path needs none of this, which is why `nexil run` defaults to it when no
linker is found, and says so once rather than failing.

## glibc versus musl

A binary built against glibc will not run on a musl system, and the reverse.
Nexil publishes both. If you build your own, name the target explicitly rather
than relying on the host default.

## See also

- [Android](android.md)
- [Termux](termux.md)
