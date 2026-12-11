---
layout: home

hero:
  name: Kryth
  text: A language that says what it means
  tagline: Statically typed, ownership-based, multi-paradigm, and honest about what is not finished.
  actions:
    - theme: brand
      text: What is Kryth?
      link: /guide/what-is-kryth
    - theme: alt
      text: Read the specification
      link: /spec/
    - theme: alt
      text: Design decisions
      link: /decisions/

features:
  - title: Specified before implemented
    details: Every settled question has a decision record that states the trade-off and what was rejected. If it is not written down, it is not a rule.
  - title: Ownership without the ceremony
    details: Moves, borrows and non-lexical lifetimes are inferred. Version 1 has no lifetime annotations at all.
  - title: One language, several engines
    details: A bytecode VM that needs no LLVM, optional native compilation, optional JIT, and a hybrid mode designed for from the start.
  - title: Termux is a first-class target
    details: Prebuilt aarch64 Android binaries ship with every release. No building LLVM on your phone.
---

## Status

Kryth is **pre-alpha and specification-first**. There is no released compiler.
The specification and the decision records are real; the code in the examples is
illustrative.

## Where to start

| If you want to...            | Read                                              |
| ---------------------------- | ------------------------------------------------- |
| understand the language      | [What is Kryth?](/guide/what-is-kryth)            |
| see the exact rules          | [Specification](/spec/)                           |
| know why something is so     | [Decision records](/decisions/)                   |
| contribute                   | [Workflow](/contributing/workflow)                |
| run it on a phone            | [Termux](/platform/termux)                        |
