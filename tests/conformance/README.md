# Conformance suite

One directory per case. The suite is the contract between the Kryth
specification and any implementation, including Nexil.

## Layout

```text
tests/conformance/
└── 0001-hello/
    ├── main.kryth      the program, executed as the entry module
    ├── expected.txt    exact expected stdout, byte for byte
    └── meta.toml       optional
```

`meta.toml`:

```toml
mode = "vm"        # vm | aot | jit | hybrid, default vm
exit_code = 0      # default 0
```

## Rules

- A case tests one specified behaviour and cites the specification section in a
  comment at the top of `main.kryth`.
- Expected output is exact. No normalisation, no tolerance for whitespace.
- A case that only passes on one backend is a bug in the other backend, not a
  reason to change the case.
- Errors and panics are cases too: assert the exit code and the message shape.

## Running

```bash
python tools/conformance.py --list          # validate layout
python tools/conformance.py --run nexil     # run everything
python tools/conformance.py --run nexil --filter 0002
```

Nexil's CI checks out this repository and runs the suite against the compiler
built from the pull request.
