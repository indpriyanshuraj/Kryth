# What is Kryth?

Kryth is a general-purpose programming language. It is statically typed with
inference, it manages memory with ownership rather than a garbage collector, and
it supports procedural, functional and composition-based styles without
insisting on any of them.

It is not a finished language. This page describes the direction and is explicit
about what does not exist yet.

## The shape of it

```kryth
import std::io::{println}

struct Account {
    owner: String,
    balance: Int,
}

impl Account {
    fn deposit(&mut self, amount: Int) {
        self.balance = self.balance + amount
    }
}

fn main() {
    var account = Account { owner: "Ada", balance: 0 }
    account.deposit(500)
    println(account.owner)
}
```

If that looks unsurprising, that is the point. Kryth aims to be readable first;
the interesting decisions are in the semantics, not the punctuation.

## Four decisions that define the language

### Blocks are blocks

Braces and indentation are two ways to write the same thing. The lexer
normalises them, so the two forms cannot drift apart.
See [decision 0001](../decisions/0001-hybrid-block-syntax.md).

### Semicolons do not mean anything

A semicolon is accepted and ignored. The last expression in a block is its
value, and you discard a value by binding it to `_`.
See [decision 0002](../decisions/0002-semicolons-and-tail-values.md).

### `Int` is 64-bit everywhere

Not pointer-sized. `IntPtr` exists when you actually want the pointer width.
This removes a category of cross-platform bug rather than documenting it.
See [decision 0003](../decisions/0003-integer-widths.md).

### Two kinds of failure, with different jobs

`Result` for what a caller can handle, exceptions for structural failure that
should not appear in every signature, panics for bugs. No implicit conversion
between them.
See [decision 0004](../decisions/0004-error-model.md).

## What does not exist yet

- A compiler. Nexil is being built; see its roadmap.
- The standard library, beyond the prelude.
- Async, reflection and metaprogramming — designed for, deferred.
- Any performance claim. There are no benchmarks because there is nothing to
  benchmark.

## Where Kryth sits

| Language | What Kryth takes                                    |
| -------- | --------------------------------------------------- |
| Rust     | ownership and borrows, traits, exhaustive matching  |
| Swift    | readable call sites, progressive disclosure         |
| Kotlin   | pragmatic expression orientation                    |
| Python   | indentation as a legitimate block style             |
| Go       | small surface area, fast tooling as a feature       |

It takes ideas, not syntax. No code from those projects is included here.
