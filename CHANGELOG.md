# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
While the project is pre-1.0, the minor version may break compatibility.

## [Unreleased]

### Added

- Roadmap: `Int<N>` and `UInt<N>` as a planned alias family over the fixed
  widths, and four named standard-library modules (`std.string`, `std.format`,
  `std.regex`, `std.random`) with the constraints each must meet.
- A standing-constraints section: small prelude, no `Char`/`String` duplication,
  Unicode correctness including Indian scripts and emoji, backend agreement,
  Android and Termux support, no silent platform differences, and error and
  allocation behaviour as part of every API.
- `AGENT.md` documents how a pull request is merged: green CI, every review
  comment answered, threads resolved, and CI re-run on the final commit.

### Changed

- The grammar allows a method receiver: `self`, `&self` or `&mut self`, written
  without a type because the `impl` target supplies it.
- `AGENT.md` presents the commit trailer block as an example of this
  repository's identity rather than a rule, so a fork substitutes its own.
- `stdlib/README.md` states the prelude policy and where text operations live.

- Nothing yet.

## [0.1.0] - 2026-12-11

### Added

- Repository foundation: Apache-2.0 licence, notice with third-party credits,
  Contributor Covenant 3.0, security policy with private reporting, and an
  accessibility policy.
- Specification skeleton covering lexical structure, grammar, types, memory,
  errors, modules and execution modes.
- Decision records 0001-0007: hybrid block syntax, optional semicolons and tail
  values, integer widths, the two-channel error model, no lifetime syntax in v1,
  LLVM as an optional backend, and the language/toolchain repository split.
- Conformance suite layout, runner, and three seed cases.
- Documentation site built with VitePress, with CI and GitHub Pages deployment.
- Contribution workflow: branch naming, Conventional Commits, the mandatory
  trailer block, and two documented signing paths.

[Unreleased]: https://github.com/indpriyanshuraj/Kryth/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/indpriyanshuraj/Kryth/releases/tag/v0.1.0
