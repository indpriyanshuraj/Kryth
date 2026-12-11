# Project layout

A Kryth project is a directory with a manifest and a source root. Module paths
come from the file layout; there is no second declaration to keep in sync.

```text
my_app/
├── kryth.toml
├── kryth.lock
├── src/
│   ├── main.kryth
│   ├── math/
│   │   ├── mod.kryth
│   │   └── arithmetic.kryth
│   └── network/
│       ├── mod.kryth
│       └── client.kryth
├── tests/
├── examples/
└── build/
```

| Path                  | Meaning                                        |
| --------------------- | ---------------------------------------------- |
| `kryth.toml`          | manifest, edited by hand                        |
| `kryth.lock`          | resolved dependency graph, generated            |
| `src/main.kryth`      | entry module of a binary package                |
| `src/lib.kryth`       | public root of a library package                |
| `src/<dir>/mod.kryth` | declares a directory as a module                |
| `tests/`              | integration tests                               |
| `examples/`           | example programs, built by `nexil test`         |
| `build/`              | build output, never committed                   |

`my_app/src/math/arithmetic.kryth` is the module `my_app::math::arithmetic`,
where `my_app` is the package name from the manifest.

See [Modules and packages](../spec/modules.md) for the full rules.
